"""Icon references are local, verified and independent of display order."""
import copy
import unittest

from scripts import catalog, icons, portal


class IconTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = portal.dataset()["records"]
        cls.registry = catalog.read_yaml("data/icons.yaml")

    def test_russian_browser_precautions(self):
        rows = {r["id"]: r["details"] for r in self.rows if r["group"] == "browsers"}
        for key in ("yandex-browser", "yandex-browser-lite", "aurora-browser", "loona-browser",
                    "orbitum", "rambler-nichrome", "sputnik-browser", "amigo", "atom-browser",
                    "uran", "chromium-gost"):
            with self.subTest(key=key):
                d = rows[key]
                self.assertEqual(d["countryCode"], "ru")
                self.assertEqual(d["advisoryType"], "Sensitive use warning")
                self.assertIn("unsafe for sensitive research", d["advisory"].lower())
                self.assertTrue(d["countrySource"].startswith("https://"))
        self.assertEqual(rows["chromium-gost"]["countryBasis"], "Contributor address")
        self.assertNotEqual(rows["lunascape"].get("countryCode"), "ru")

    def test_country_evidence_and_assets(self):
        from xml.etree import ElementTree as ET
        from pathlib import Path
        directory = Path("web/assets/flags")
        self.assertEqual({p.stem for p in directory.glob("*.svg")}, set(catalog.COUNTRIES))
        for path in directory.glob("*.svg"):
            root = ET.parse(path)
            for node in root.iter():
                self.assertNotIn(node.tag.split("}")[-1], ("script", "foreignObject", "image"))
                self.assertFalse(any(key.startswith("on") or key.endswith("href") and not value.startswith("#")
                                     for key, value in node.attrib.items()))
        records = {r["id"]: r["details"] for r in self.rows}
        self.assertNotIn("country", records["chromium"])
        self.assertEqual(records["vivaldi"]["countryCode"], "no")
        self.assertEqual(records["kameleo"]["countryBasis"], "Project origin")
        for patch in ({"countrySource": "http://example.org"}, {"country": "Sweden"}, {"countryCode": "../us"}):
            with self.assertRaises(ValueError):
                catalog.check_details(dict(records["vivaldi"], **patch), "bad country")

    def test_attribution_preserves_scope(self):
        records = {r["id"]: r["details"] for r in self.rows}
        for key in ("angelfish", "mullvad-browser", "maxthon", "chromium"):
            self.assertNotIn("country", records[key])
        for key in ("arc", "dia"):
            self.assertEqual(records[key]["countryBasis"], "Publisher address")
            self.assertIn("Browser Company", records[key]["countryEntity"])
        self.assertNotEqual(records["arc"]["countrySource"], records["dia"]["countrySource"])
        self.assertIn("2007", records["netscape-navigator-9"]["countryEntity"])
        self.assertEqual(records["floorp"]["countryBasis"], "Developer base")
        self.assertEqual(records["the-hound"]["countryCode"], "ua")

    def test_host_and_os_are_independent(self):
        import json
        records = {r["id"]: r["details"] for r in self.rows}
        evidence = json.loads((catalog.ROOT / "reports/extension-comparison.json").read_text())
        for key in evidence["packages"]:
            self.assertEqual(records[key]["extensionHosts"], ["Chrome", "Firefox"])
        self.assertEqual(records["hunchly"]["extensionHosts"], ["Chrome"])
        self.assertNotIn("variants", records["chameleon"])
        self.assertEqual(records["browserling"]["variants"][0]["platforms"], ["Web"])
        for key in ("google-chrome", "mozilla-firefox", "brave", "opera", "microsoft-edge"):
            editions = records[key]["variants"]
            self.assertTrue(any("iOS" in v["platforms"] for v in editions))
            self.assertTrue(all(v["engine"] is None for v in editions if "iOS" in v["platforms"]))
        for hosts in (["Windows"], ["Chrome", "Chrome"], []):
            with self.assertRaises(ValueError):
                catalog.check_details(dict(records["hunchly"], extensionHosts=hosts), "bad host")

    def test_local_platform_symbols(self):
        from xml.etree import ElementTree as ET
        root = ET.parse(catalog.ROOT / "web/assets/platforms.svg")
        ids = [s.get("id") for s in root.findall("{*}symbol") if len(s)]
        self.assertCountEqual(ids, [s.replace(" ", "-") for s in catalog.PLATFORMS])
        for row in self.rows:
            if row["group"] == "browsers":
                self.assertTrue(row["details"].get("variants"), row["id"])

    def test_android_release_identity(self):
        records = {r["id"]: r for r in self.rows}
        self.assertIn("forkRelease/", self.registry["logos"]["iceraven"]["source"])
        self.assertIn("v5.1.0/", records["lightning-browser"]["fieldSources"]["engine"])
        edges = portal.ecosystem(self.rows)["dna"]
        self.assertTrue(any(e["parent"] == "mozilla-firefox" and e["child"] == "iceraven"
                            and e["kind"] == "fork" and "Fenix 162.0" in e["scope"] for e in edges))

    def test_android_branches(self):
        records = {r["id"]: r for r in self.rows}
        for key in ("lightning-browser", "fulguris", "smartcookieweb", "smartcookieweb-preview"):
            row = records[key]
            self.assertEqual(row["icon"]["src"], f"assets/marks/browsers/{key}.png")
            self.assertEqual(row["details"]["variants"][0]["engine"],
                             "Gecko" if key == "smartcookieweb-preview" else "Android WebView")
        children = {e["child"] for e in portal.ecosystem(self.rows)["dna"]
                    if e["parent"] == "lightning-browser" and e["kind"] == "fork"}
        self.assertEqual(children, {"fulguris", "smartcookieweb"})

    def test_consistent_paths_and_symbols(self):
        for row in self.rows:
            icon = row["icon"]
            self.assertTrue(icon["symbol"])
            if row["id"] in self.registry["logos"]:
                asset = self.registry["logos"][row["id"]].get("asset", row["id"])
                self.assertTrue(icon["src"].startswith(f'assets/marks/{row["group"]}/{asset}.'))
            else:
                self.assertNotIn("src", icon)

    def test_additional_browser_artwork_and_scope(self):
        rows = {r["id"]: r for r in self.rows}
        for key in ("angelfish", "konqueror", "otter-browser", "kiwi-browser"):
            self.assertIn("src", rows[key]["icon"])
            self.assertIn("engine", rows[key]["fieldSources"])
        self.assertEqual(rows["kiwi-browser"]["status"], "retired")
        self.assertEqual(rows["otter-browser"]["details"]["variants"],
                         [{"platforms": ["Linux", "Windows"], "engine": None, "javascript": None}])

    def test_small_icon_upgrades(self):
        logos = self.registry["logos"]
        self.assertEqual((logos["arc"]["format"], logos["arc"]["plate"]), ("svg", "dark"))
        for key in ("bing", "mojeek", "morelogin", "lxml", "google-search", "chrome-versionhistory-api"):
            with self.subTest(key=key):
                self.assertEqual(logos[key]["format"], "png")
                path, = icons.MARKS.glob(f"*/{key}.png")
                header = path.read_bytes()
                width = int.from_bytes(header[16:20], "big")
                height = int.from_bytes(header[20:24], "big")
                self.assertGreaterEqual(max(width, height), 88)
                self.assertGreaterEqual(min(width, height), 44)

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

    def test_browser_mark_provenance(self):
        sources = {
            "aurora-browser": "static.tildacdn.com/", "atom-browser": "static.rustore.ru/",
            "chromium-gost": "raw.githubusercontent.com/deemru/chromium-gost/",
            "loona-browser": "is1-ssl.mzstatic.com/", "orbitum": "www.orbitum.com/icons/",
            "rambler-nichrome": "freevi.net/wp-content/uploads/2011/02/",
            "sputnik-browser": "static.rustore.ru/apk/2063596032/", "uran": "browsers.ucoz.ru/uran/",
        }
        for key, prefix in sources.items():
            mark = self.registry["logos"][key]
            self.assertTrue(mark["source"].startswith("https://" + prefix), key)
            self.assertNotIn(key, self.registry["topics"])
        self.assertEqual(len({self.registry["logos"][key]["sha256"] for key in sources}), 8)

    def test_hound_uses_the_publisher_mockup(self):
        mark = self.registry["logos"]["the-hound"]
        self.assertEqual(mark["source"], "https://truth-hounds.org/wp-content/uploads/2026/04/mockup-768x453.webp")
        self.assertEqual(mark["usage"], "identification")
        self.assertNotIn("the-hound", self.registry["topics"])

    def test_reviewed_tool_marks_keep_distinct_sources(self):
        rows = {row["id"]: row for row in self.rows}
        for key, source in (("hyperagent", "hyperagent-banner.png"),
                            ("rom", "rom-header.svg"),
                            ("public-api-lists", "avatars.githubusercontent.com/u/59540994")):
            with self.subTest(key=key):
                self.assertIn(source, self.registry["logos"][key]["source"])
                self.assertTrue(self.registry["logos"][key]["note"])
                self.assertIn("src", rows[key]["icon"])
                self.assertNotIn(key, self.registry["topics"])

    def test_toolkit_artwork(self):
        rows = {r["id"]: r for r in self.rows}
        for key in ("tsurugi-linux brave-search bing yandex-search google-search marginalia "
                    "startpage mojeek tampermonkey dnslytics noscript localcdn clearurls chameleon").split():
            self.assertIn("src", rows[key]["icon"], key)
        self.assertEqual(rows["the-hound"]["group"], "browsers")
        self.assertIn("2024 demo only", rows["the-hound"]["engine"])

    def test_no_active_content_in_sourced_vectors(self):
        for fragment in ['<linearGradient href="https://example.org/x"/>', '<radialGradient href="#missing"/>',
                         '<script/>', '<path onclick="bad"/>', '<image href="x"/>',
                         '<style>@import "bad"</style>', '<path fill="url(https://example.org/a)"/>']:
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{fragment}</svg>'
            with self.subTest(fragment=fragment), self.assertRaises(ValueError):
                icons.check_svg(svg.encode(), "test")

    def test_readme_thumbnails_retain_provenance(self):
        keys = {"browser-harness", "browser-harness-js", "browserbase-mcp-example", "paperweb",
                "microbrowser", "tab5-web-display"}
        rows = [r for r in self.rows if r["icon"].get("artwork") == "readme"]
        self.assertEqual({r["id"] for r in rows}, keys)
        self.assertEqual(len({self.registry["logos"][k]["sha256"] for k in keys}), len(keys))
        for key in keys:
            meta = self.registry["logos"][key]
            path = icons.MARKS / next(r["group"] for r in rows if r["id"] == key) / (key + ".png")
            self.assertLess(path.stat().st_size, 100_000)
            for invalid in [{"artwork": "logo"}, {"note": ""}]:
                with self.assertRaisesRegex(ValueError, "invalid artwork evidence"):
                    icons.check_logo(key, meta | invalid, path)

    def test_historical_marks_are_product_specific(self):
        rows = {r["id"]: r for r in self.rows}
        for key, suffix in (("gecko", "250px-Mozillagecko-logo.svg.png"),
                            ("adobe-flash-player", "Adobe_Flash_Player_32.svg")):
            self.assertTrue(self.registry["logos"][key]["source"].endswith(suffix))
            self.assertIn("Historical", self.registry["logos"][key]["note"])
            self.assertNotIn(key, self.registry["topics"])
            self.assertIn("src", rows[key]["icon"])
        self.assertNotEqual(rows["gecko"]["icon"]["src"], rows["mozilla-firefox"]["icon"]["src"])
        self.assertEqual(rows["adobe-flash-player"]["status"], "retired")

    def test_reference_topics_are_stable_across_builds(self):
        icons_by_id = {row["id"]: row["icon"] for row in self.rows}
        for key in ("linked-helper", "chromium-dash", "firefox-release-calendar",
                    "chrome-for-testing-data", "chrome-releases", "chrome-versionhistory-api",
                    "firefox-release-archive", "microsoft-edge-stable-channel-notes", "safari-release-notes"):
            with self.subTest(key=key):
                self.assertIn("src", icons_by_id[key])
                self.assertTrue(self.registry["logos"][key]["note"])
        self.assertNotEqual(icons_by_id["firefox-release-calendar"]["src"],
                            icons_by_id["firefox-release-archive"]["src"])
        self.assertEqual(icons_by_id["webdriver-bidi"], {"symbol": "arrow-left-right"})
        papers = [r for r in self.rows if r["group"] == "publications"]
        self.assertTrue(all(r["icon"].get("artwork") == "venue" for r in papers if "src" in r["icon"]))
        self.assertEqual({r["icon"]["src"] for r in papers if r["id"].startswith("popets-")},
                         {"assets/marks/publications/pets.jpg"})
        self.assertNotEqual(icons_by_id["arc"]["src"], icons_by_id["dia"]["src"])

    def test_unassigned_and_overlapping_icons_are_rejected(self):
        registry = copy.deepcopy(self.registry)
        del registry["topics"]["webdriver-bidi"]
        with self.assertRaisesRegex(ValueError, "Choose a reviewed"):
            icons.assign(self.rows, registry)
        registry["topics"]["brave"] = "globe"
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            icons.assign(self.rows, registry)

    def test_reject_truncated_or_mislabeled_images(self):
        for kind in ["png", "webp", "ico", "jpg"]:
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                icons.validate_image(b"not a picture", kind, "bad")
        with self.assertRaisesRegex(ValueError, "missing local file"):
            icons.check_logo("missing", self.registry["logos"]["brave"], icons.MARKS / "absent.png")

    def test_family_project_marks(self):
        self.assertEqual(self.registry["logos"]["falkon"]["format"], "svg")
        self.assertTrue(self.registry["logos"]["chromium"]["source"].endswith("/product_logo_256.png"))

    def test_vivaldi_site_mark(self):
        self.assertEqual(self.registry["logos"]["vivaldi"]["source"],
                         "https://vivaldi.com/wp-content/uploads/cropped-favicon-192x192.png")

    def test_min_site_mark(self):
        self.assertEqual(self.registry["logos"]["min"]["source"], "https://minbrowser.org/splash/logo.png")

    def test_profile_vector_marks(self):
        for key in ("onion-browser", "vieb", "brave", "waterfox", "qutebrowser"):
            self.assertEqual(self.registry["logos"][key]["format"], "svg")
        for size in ("100%", "-10px", "0px", "1em", "10000px"):
            with self.assertRaises(ValueError):
                icons.check_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="4px"/>'.encode(), size)

    def test_topic_decisions_are_exhaustive(self):
        decisions = catalog.read_yaml("reports/artwork-review.yaml")
        self.assertEqual(icons.topic_review(self.rows, decisions),
                         sum(v.startswith("Pending") for v in decisions.values()))
        self.assertTrue(decisions["webdriver-bidi"].startswith("Reference"))
        for change in ({"arc": "Pending — invalid"}, {"ja3": "Pending — "}):
            with self.assertRaises(ValueError):
                icons.topic_review(self.rows, decisions | change)
        del decisions["ja3"]
        with self.assertRaises(ValueError):
            icons.topic_review(self.rows, decisions)

    def test_coverage_accounts_for_every_record(self):
        stats = icons.coverage({"version": "test", "records": self.rows})
        self.assertEqual(stats["logos"], len(self.registry["logos"]))
        self.assertDictEqual(stats["topics"], self.registry["topics"])
        self.assertEqual(sum(sum(counts.values()) for counts in stats["groups"].values()), len(self.rows))

    def test_badge_counts_and_scoped_editions(self):
        badges = icons.coverage({"version": "test", "records": self.rows})["badges"]
        for group, counts in badges.items():
            details = [r["details"] for r in self.rows if r["group"] == group]
            for field, label in (("countryCode","flags"), ("variants","platforms"), ("extensionHosts","hosts")):
                self.assertEqual(counts[label], len([d for d in details if d.get(field)]))
        rows = {r["id"]: r["details"] for r in self.rows}
        self.assertEqual(rows["wii-u-browser"]["countryCode"], "jp")
        self.assertEqual(rows["gmail-in-app-browser"]["countryBasis"], "Registration")
        for key, names in (("steel", ["Docker"]), ("crawl4ai", ["Docker"]), ("browse-ai", ["Web"]),
                           ("jq", ["Windows", "macOS", "Linux"]), ("curl", ["Windows", "macOS", "Linux"]),
                           ("octoparse", ["Windows", "macOS"])):
            self.assertEqual(rows[key]["variants"], [{"platforms": names, "engine": None, "javascript": None}])
