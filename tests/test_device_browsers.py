import csv
import io
import unittest

from scripts import catalog, portal


class DeviceBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in portal.dataset()["records"] if r["group"] == "device-browsers"}

    def test_device_evidence_and_export(self):
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertEqual(rows["odin-vidaa"]["firmware"], "VIDAA U8.5")
        self.assertEqual(rows["lg-web-browser"]["inputMethods"], "TV remote")
        for key, row in self.rows.items():
            self.assertTrue(row["icon"]["src"])
            self.assertEqual(rows[key]["deviceFamily"], row["details"]["deviceFamily"])
            self.assertIn(row["website"], row["details"]["sources"])

    def test_incomplete_device_profiles_fail(self):
        d = self.rows["odin-vidaa"]["details"]
        for field in ("deviceFamily", "integration", "variants", "sources"):
            with self.assertRaises(ValueError):
                catalog.check_details({k: v for k, v in d.items() if k != field}, "TV")
        with self.assertRaises(ValueError):
            catalog.check_details(dict(d, integration="Assumed"), "TV")

    def test_engine_evidence_is_platform_specific(self):
        rows = portal.tv_engines(self.rows.values())
        versions = {(r["platform"], r["version"]): r for r in rows}
        self.assertEqual(len(versions), 23)
        self.assertEqual(versions["Tizen", "10.0"]["webEngine"], "Chromium 130")
        self.assertEqual(versions["webOS TV", "26"]["webEngine"], "Chromium 132")
        self.assertEqual(versions["webOS TV", "1.x"]["browserException"], "Chromium 26")
        self.assertEqual(versions["webOS TV", "2.x"]["browserException"], "Chromium 34")
        self.assertIsNone(self.rows["samsung-tv-browser"]["engine"])
        with self.assertRaises(ValueError):
            portal.tv_engines([self.rows["odin-vidaa"]])

    def test_hisense_models_have_separate_evidence(self):
        hi = self.rows["hibrowser-tv"]
        self.assertEqual(hi["details"]["integration"], "Installable")
        self.assertNotEqual(hi["icon"]["src"], self.rows["odin-vidaa"]["icon"]["src"])
        self.assertNotIn("firmware", hi["details"])

    def test_vehicle_scope_and_export(self):
        cars = [r for r in self.rows.values() if r["category"] == "Automotive"]
        stream = io.StringIO()
        portal.write_csv(cars, stream)
        exported = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        for key in ("chrome-automotive", "vivaldi-automotive"):
            self.assertIn("parked", exported[key]["vehicleUse"])
            self.assertEqual(exported[key]["deviceFamily"], "Polestar 2")
            self.assertEqual(self.rows[key]["details"]["variants"][0]["platforms"], ["Android Automotive OS"])
        self.assertNotIn("vehicleUse", self.rows["odin-vidaa"]["details"])

    def test_manufacturer_profiles_are_model_scoped(self):
        bmw = self.rows["bmw-connecteddrive-internet"]["details"]
        self.assertEqual(bmw["lifecycle"], ["Historical"])
        self.assertIn("2008", bmw["supportNote"])
        self.assertIn("JavaScript", self.rows["mbux-eqb-browser"]["details"]["scriptSupport"])
        self.assertIn("Clear Web Cache Data", self.rows["tesla-model-3-browser"]["details"]["storage"][0])
        for key in ("bmw-connecteddrive-internet", "mbux-eqb-browser", "tesla-model-3-browser"):
            row = self.rows[key]
            self.assertEqual(row["icon"]["artwork"], "provider")
            self.assertEqual(row["details"]["integration"], "Built-in")
            self.assertIsNone(row["engine"])

    def test_console_editions_and_export(self):
        consoles = [r for r in self.rows.values() if r["category"] == "Gaming Consoles"]
        stream = io.StringIO()
        portal.write_csv(consoles, stream)
        result = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertEqual(result["vita-browser"]["consoleType"], "Handheld")
        self.assertEqual(result["edge-xbox"]["consoleType"], "Home console")
        self.assertIn("PSP-E1000", result["psp-browser"]["hardwareRequirements"])
        self.assertIn("Historical", result["ie-xbox-360"]["lifecycle"])
        self.assertIsNone(self.rows["ie-xbox-360"]["engine"])
        with self.assertRaises(ValueError):
            catalog.check_details(dict(self.rows["ps4-browser"]["details"], consoleType="TV"), "PS4")

    def test_nintendo_hardware_boundaries(self):
        def engine(key):
            return self.rows[key]["details"]["variants"][0]["engine"]

        self.assertEqual(engine("nintendo-3ds-browser"), "NetFront Browser")
        self.assertEqual(engine("new-nintendo-3ds-browser"), "NetFront Browser NX")
        self.assertEqual(engine("wii-u-browser"), "NetFront Browser NX")
        self.assertIn("8.5", self.rows["nintendo-ds-browser"]["engine"])
        self.assertIn("9.5", self.rows["nintendo-dsi-browser"]["engine"])
        self.assertIn("9.3", self.rows["wii-internet-channel"]["engine"])
        self.assertIn("Expansion Pak", self.rows["nintendo-ds-browser"]["details"]["hardwareRequirements"])
        self.assertNotIn("hardwareRequirements", self.rows["nintendo-dsi-browser"]["details"])

    def test_xr_packages_and_history(self):
        wolvic = self.rows["wolvic"]["details"]
        variants = {v["engine"]: v["platforms"] for v in wolvic["variants"]}
        self.assertIn("Magic Leap 2", variants["Chromium"])
        self.assertNotIn("Magic Leap 2", variants["Gecko"])
        self.assertIn("Historical", self.rows["firefox-reality"]["details"]["lifecycle"])
        with self.assertRaises(ValueError):
            catalog.check_details(dict(wolvic, xrSupport=""), "XR")

    def test_headset_evidence_survives_csv(self):
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertIn("immersive-vr", rows["safari-visionos"]["xrSupport"])
        self.assertIn("discontinued", rows["edge-hololens"]["xrSupport"])
        self.assertIn("OculusBrowser", rows["meta-quest-browser"]["deviceUserAgent"])
        self.assertEqual(rows["ps4-browser"]["xrSupport"], "")

    def test_reader_features_and_model_scope(self):
        kindle = self.rows["kindle-paperwhite-browser"]["details"]
        self.assertIn("Article Mode", kindle["readerFeatures"])
        self.assertIn("Historical", kindle["lifecycle"])
        self.assertIn("Clara BW", self.rows["kobo-web-browser"]["details"]["deviceFamily"])
        with self.assertRaises(ValueError):
            catalog.check_details(dict(kindle, readerFeatures=""), "Reader")

    def test_reader_export_keeps_controls_and_unknown_engines_separate(self):
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertIn("hardware buttons", rows["pocketbook-browser"]["readerFeatures"])
        self.assertIn("Dictionary", rows["boox-neobrowser"]["readerFeatures"])
        self.assertIn("enabled by default", rows["sony-reader-browser"]["scriptSupport"])
        self.assertIn("hotspot", rows["kobo-web-browser"]["readerFeatures"])
        self.assertEqual(rows["edge-hololens"]["readerFeatures"], "")
        self.assertIsNone(self.rows["boox-neobrowser"]["details"]["variants"][0]["engine"])

    def test_echo_show_browser_transition(self):
        silk = self.rows["amazon-silk-echo-show"]
        firefox = self.rows["firefox-echo-show"]
        self.assertEqual(firefox["status"], "retired")
        self.assertEqual(firefox["details"]["deviceMaker"], "Amazon")
        self.assertEqual(firefox["details"]["publisher"], "Mozilla")
        self.assertIsNone(firefox["details"]["variants"][0]["engine"])
        self.assertIn("Silk", firefox["details"]["displayAccess"])
        self.assertEqual(silk["details"]["variants"][0]["platforms"], ["Echo Show"])
        with self.assertRaises(ValueError):
            catalog.check_details(dict(silk["details"], displayAccess=""), "Display")

    def test_display_access_export_and_attribution(self):
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertIn("China", rows["stanbyme-browser"]["displayAccess"])
        self.assertIn("Samsung account", rows["family-hub-internet"]["displayAccess"])
        self.assertEqual(rows["kobo-web-browser"]["displayAccess"], "")
        self.assertIsNone(self.rows["assistant-display-web"]["engine"])
        self.assertEqual(self.rows["assistant-display-web"]["icon"]["artwork"], "provider")
        duo = rows["yandex-station-duo-max"]
        self.assertEqual(duo["countryCode"], "ru")
        self.assertEqual(duo["advisoryType"], "Sensitive use warning")
        self.assertNotIn("Android", duo["advisory"])

    def test_pi_installation_scope(self):
        chromium = self.rows["chromium-raspberry-pi"]["details"]
        self.assertEqual(chromium["integration"], "Installable")
        self.assertEqual(chromium["variants"][0]["platforms"], ["Raspberry Pi OS"])
        self.assertEqual(self.rows["firefox-raspberry-pi"]["engine"], "Gecko")
        old = self.rows["epiphany-raspbian"]["details"]
        self.assertIn("Historical", old["lifecycle"])
        self.assertEqual(old["variants"][0]["platforms"], ["Raspbian"])
        with self.assertRaises(ValueError):
            catalog.check_details(dict(chromium, boardSetup=""), "Board")

    def test_board_package_rules_and_csv(self):
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        for key, package in (("chromium-armbian", "chromium"), ("firefox-esr-armbian", "firefox-esr"),
                             ("epiphany-armbian", "epiphany-browser")):
            self.assertIn(package, rows[key]["boardSetup"])
            self.assertEqual(rows[key]["integration"], "Installable")
        self.assertIn("riscv64", rows["firefox-esr-armbian"]["hardwareRequirements"])
        self.assertIn("no browser", rows["chromium-dietpi"]["boardSetup"])
        self.assertEqual(rows["amazon-silk-echo-show"]["boardSetup"], "")

    def test_deck_distribution_and_publisher(self):
        edge = self.rows["edge-steam-deck"]["details"]
        self.assertEqual(edge["deviceMaker"], "Valve")
        self.assertEqual(edge["publisher"], "Microsoft")
        self.assertIn("Flatpak packaging", edge["repositoryScope"])
        self.assertEqual(self.rows["firefox-steam-deck"]["engine"], "Gecko")
        self.assertNotIn("consoleType", edge)
        with self.assertRaises(ValueError):
            catalog.check_details(dict(edge, handheldUse=""), "Handheld")

    def test_handheld_application_types_and_export(self):
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertEqual(rows["ivanti-velocity-web"]["handheldType"], "Web client")
        self.assertEqual(rows["ivanti-velocity-web"]["deviceMaker"], "")
        self.assertIn("portal", rows["honeywell-enterprise-browser"]["handheldUse"])
        self.assertEqual(rows["chrome-steam-deck"]["handheldType"], "Desktop browser")
        self.assertEqual(rows["psp-browser"]["handheldType"], "")
        self.assertIsNone(self.rows["datalogic-enterprise-browser"]["engine"])
        with self.assertRaises(ValueError):
            catalog.check_details(dict(self.rows["ivanti-velocity-web"]["details"], handheldType="Console"), "Client")

    def test_local_reader_editions(self):
        standalone = self.rows["paperweb"]["details"]
        integrated = self.rows["paperos-browser"]["details"]
        self.assertEqual(standalone["renderingMode"], "On device")
        self.assertEqual(integrated["integration"], "Built-in")
        self.assertNotEqual(standalone["variants"], integrated["variants"])
        self.assertEqual(self.rows["pip-arduino"]["icon"]["artwork"], "provider")
        for field in ("pageProcessing", "renderingMode"):
            with self.assertRaises(ValueError):
                catalog.check_details({k: v for k, v in standalone.items() if k != field}, "Reader")

    def test_page_processing_export_and_modes(self):
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        for key, mode in (("babe32", "On device"), ("microbrowser", "Gateway reader"),
                          ("tab5-web-display", "Remote display")):
            self.assertEqual(rows[key]["renderingMode"], mode)
            self.assertEqual(rows[key]["pageProcessing"], self.rows[key]["details"]["pageProcessing"])
        self.assertFalse(rows["lg-web-browser"]["renderingMode"])
        with self.assertRaisesRegex(ValueError, "invalid rendering mode"):
            catalog.check_details(self.rows["babe32"]["details"] | {"renderingMode": "Unknown"}, "MCU")

    def test_kiosk_evidence_and_exports(self):
        info = self.rows["kiosk-pro-lite"]["details"]
        for field in ("kioskType", "sessionControl"):
            with self.assertRaises(ValueError):
                catalog.check_details({k: v for k, v in info.items() if k != field}, "Kiosk")
        with self.assertRaisesRegex(ValueError, "invalid kiosk deployment"):
            catalog.check_details(info | {"kioskType": "Fullscreen"}, "Kiosk")
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertEqual(rows["fully-kiosk-browser"]["kioskType"], "Dedicated app")
        self.assertIn("Guided Access", rows["kiosk-pro-lite"]["sessionControl"])
        self.assertFalse(rows["paperweb"]["kioskType"])

    def test_kiosk_modes_reuse_browser_marks(self):
        for key, base in (("edge-kiosk", "microsoft-edge"), ("firefox-kiosk", "mozilla-firefox"),
                          ("chromeos-web-kiosk", "google-chrome")):
            row = self.rows[key]
            src = catalog.ROOT / "web" / row["icon"]["src"]
            self.assertEqual(src.read_bytes(), (src.parents[1] / "browsers" / (base + ".png")).read_bytes())
        self.assertEqual(self.rows["chromeos-web-kiosk"]["details"]["integration"], "Web runtime")
        with self.assertRaisesRegex(ValueError, "inconsistent browser mode"):
            catalog.check_details(self.rows["edge-kiosk"]["details"] | {"integration": "Installable"}, "Edge")

    def test_runtime_scope_and_exports(self):
        info = self.rows["geckoview"]["details"]
        for change in ({"integration": "Installable"}, {"runtimeType": "Browser"}, {"updateMethod": ""}):
            with self.assertRaises(ValueError):
                catalog.check_details(info | change, "GeckoView")
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertEqual(rows["geckoview"]["runtimeType"], "Embeddable library")
        self.assertIn("Evergreen", rows["webview2"]["updateMethod"])
        self.assertFalse(rows["amazon-silk-tv"]["runtimeType"])
        self.assertNotEqual(self.rows["amazon-webview"]["icon"]["src"], self.rows["amazon-silk-tv"]["icon"]["src"])

    def test_embedded_runtime_types_and_upstreams(self):
        for key, kind, engine in (("wpe-webkit", "Embedded port", "WebKit"),
                                  ("cef", "Embeddable library", "Blink"),
                                  ("qt-webengine", "Embeddable library", "Blink"),
                                  ("electron", "Application framework", "Blink")):
            row = self.rows[key]
            self.assertEqual(row["details"]["runtimeType"], kind)
            self.assertEqual(row["details"]["variants"][0]["engine"], engine)
            self.assertIn(row["github"], row["details"]["sources"])
            self.assertEqual(row["details"]["integration"], "Web runtime")

    def test_webkit_integrations_have_separate_delivery(self):
        gtk = self.rows["webkitgtk"]["details"]
        sdk = self.rows["ultralight"]["details"]
        self.assertEqual(gtk["releases"], "https://webkitgtk.org/atom.xml")
        self.assertIn("ephemeral", gtk["storage"][0])
        self.assertEqual(sdk["model"], "Mixed")
        self.assertIn("proprietary", sdk["licenseNote"])
        self.assertNotEqual(gtk["runtimeType"], sdk["runtimeType"])
        self.assertEqual(self.rows["webkitgtk"]["icon"]["artwork"], "provider")

    def test_framework_engine_variants(self):
        tauri = self.rows["tauri"]["details"]
        engines = {p: v["engine"] for v in tauri["variants"] for p in v["platforms"]}
        self.assertEqual(engines, {"Linux": "WebKitGTK", "Windows": "Blink", "Android": "Blink",
                                   "iOS": "WebKit", "macOS": "WebKit"})
        self.assertIn("fixed WebView2", tauri["updateMethod"])
        nw = self.rows["nwjs"]["details"]
        self.assertEqual(nw["channels"], ["Normal", "SDK"])
        self.assertEqual(nw["variants"][0]["javascript"], "V8")

    def test_kiosk_os_and_mac_mode(self):
        info = self.rows["porteus-kiosk"]["details"]
        self.assertEqual({v["engine"] for v in info["variants"]}, {"Gecko", "Blink"})
        self.assertEqual(info["kioskType"], "Kiosk OS")
        with self.assertRaisesRegex(ValueError, "inconsistent kiosk OS"):
            catalog.check_details(info | {"integration": "Installable"}, "Porteus")
        mac = self.rows["icab-kiosk"]["details"]
        self.assertEqual(mac["variants"][0]["platforms"], ["macOS"])
        self.assertEqual(mac["integration"], "Browser mode")

    def test_kiosk_client_variants_are_platform_specific(self):
        def engines(key, platform):
            return {v["engine"] for v in self.rows[key]["details"]["variants"] if platform in v["platforms"]}
        self.assertEqual(engines("sitekiosk-online", "Windows"), {"Electron / Chromium", "WebView2"})
        self.assertEqual(engines("kioware", "Windows"), {"Chromium Embedded Framework"})
        for key in ("sitekiosk-online", "kioware"):
            self.assertEqual(engines(key, "Android"), {"Android WebView"})
        self.assertEqual(engines("surefox", "Android"), {"Android WebView"})
        self.assertEqual(engines("surefox", "iOS"), {None})
        self.assertEqual(engines("surefox", "iPadOS"), {None})
        self.assertTrue(all(v["javascript"] is None for v in self.rows["surefox"]["details"]["variants"]))

    def test_classic_editions_keep_support_and_engine_evidence_separate(self):
        site = self.rows["sitekiosk-classic"]
        self.assertEqual(site["status"], "retirement-announced")
        self.assertIn("2030", site["details"]["summary"])
        self.assertNotIn("artwork", site["icon"])
        classic = catalog.ROOT / "web" / site["icon"]["src"]
        self.assertEqual(classic.suffix, ".png")
        self.assertNotEqual(classic.read_bytes(), (catalog.ROOT / "web" / self.rows["sitekiosk-online"]["icon"]["src"]).read_bytes())
        self.assertEqual(catalog.read_yaml("data/icons.yaml")["logos"]["sitekiosk-classic"]["sha256"],
                         "700706dd500ba8b68cec5d0fac2a97fba52810c41fb57d3d57fe90d9c4ce4e12")
        self.assertEqual(self.rows["kioware-classic"]["engine"], "Internet Explorer")
        self.assertEqual(self.rows["kioware-classic"]["details"]["lifecycle"], ["Historical"])
        for current in ("sitekiosk-online", "kioware"):
            self.assertEqual(self.rows[current]["status"], "listed")
            self.assertNotIn("lifecycle", self.rows[current]["details"])

    def test_kioware_os_profile(self):
        os = self.rows["kioware-os"]["details"]
        self.assertEqual(os["integration"], "Kiosk OS")
        self.assertEqual(os["variants"][0]["platforms"], ["Linux"])
        self.assertIn("print queue", os["sessionControl"])
        self.assertEqual(len({self.rows[k]["icon"]["src"] for k in
                              ("kioware-classic", "kioware", "kioware-os")}), 3)

    def test_surefox_evidence_distinguishes_artifacts(self):
        row = self.rows["surefox"]
        self.assertIn("16.00000", row["engine"])
        self.assertIn("3.25.1", row["engine"])
        self.assertIn("2.19", row["engine"])
        self.assertIn("provider unverified", row["engine"])
        sources = row["details"]["sources"]
        self.assertIn("https://docs.42gears.com/v2/surefox-android/getting-started/get-started", sources)
        self.assertIn("https://itunes.apple.com/lookup?id=672615828&country=us", sources)


    def test_surefox_provider_defaults_are_not_device_observations(self):
        row = self.rows["surefox"]
        self.assertIn("active provider unverified", row["engine"])
        self.assertIn("Android 10+", row["engine"])
        self.assertTrue(any(url.endswith("/webview-providers.md") for url in row["details"]["sources"]))
        android = [v for v in row["details"]["variants"] if "Android" in v["platforms"]]
        self.assertEqual([v["engine"] for v in android], ["Android WebView"])

    def test_surefox_storefronts_are_context_only(self):
        row = self.rows["surefox"]
        sources = row["details"]["sources"]
        for country in ("us", "de", "jp"):
            self.assertIn(f"https://itunes.apple.com/lookup?id=672615828&country={country}", sources)
        self.assertIn("https://developer.apple.com/support/alternative-browser-engines/", sources)
        self.assertIn("https://developer.apple.com/support/alternative-browser-engines-jp/", sources)
        self.assertIn("3.25.1 remains unconfirmed", row["engine"])

    def test_surefox_play_listing_is_not_an_apk_observation(self):
        details = self.rows["surefox"]["details"]
        self.assertIn("Google Play lists cache clearing after Android reboot", details["sessionControl"])
        self.assertIn("Binary equivalence is unverified", details["sessionControl"])
        self.assertIn("https://play.google.com/store/apps/details?id=com.gears42.surefox", details["sources"])
        guide = (catalog.ROOT / "docs/browsers/device-browsers.md").read_text()
        self.assertIn("| Minimum / target API | 21 / 36 | 21 / 36 |", guide)
        self.assertIn("| Version code | 4000 | Unverified |", guide)

    def test_sitekiosk_classic_cleanup_is_windows_specific(self):
        details = self.rows["sitekiosk-classic"]["details"]
        for article in ("24020", "25910", "25784"):
            self.assertTrue(any(url.endswith("ArticleID=" + article) for url in details["sources"]))
        for phrase in ("Windows 9.8", "Only IE", "temporary file deletion in Chrome", "restart in IE from 9.7"):
            self.assertIn(phrase, details["sessionControl"])
            self.assertNotIn(phrase, self.rows["sitekiosk-online"]["details"]["sessionControl"])

    def test_classic_android_update_policy_is_separate_from_windows_support(self):
        details = self.rows["sitekiosk-classic"]["details"]
        for ticket in ("26865", "26922"):
            self.assertTrue(any(url.endswith("ArticleID=" + ticket) for url in details["sources"]))
        for text in ("2.11.8554", "up to Android 10", "no further Android updates", "Windows support ends on December 31, 2030"):
            self.assertIn(text, details["summary"])
        self.assertNotIn("no further Android updates", self.rows["sitekiosk-online"]["details"]["summary"])

    def test_kioware_classic_notices_do_not_imply_final_builds(self):
        details = self.rows["kioware-classic"]["details"]
        for text in ("7.6.0 (December 2017)", "7.7.0 (December 2018)", "Final builds are unconfirmed"):
            self.assertIn(text, details["summary"])
        self.assertIn(details["supportSource"], details["sources"])
        self.assertIn("2015", details["supportNote"])
        self.assertIn("date remains unconfirmed", details["supportNote"])
        self.assertIn("Classic 7.x defaults remain unverified", details["sessionControl"])
        self.assertNotIn("Classic 7.x", self.rows["kioware"]["details"]["sessionControl"])

    def test_kioware_annual_coverage_is_not_retirement(self):
        details = self.rows["kioware-classic"]["details"]
        self.assertIn("7.7.0 for Lite and Basic/Full", details["summary"])
        self.assertEqual(details["variants"][0]["platforms"], ["Windows"])
        self.assertIn("first purchase anniversary", details["supportNote"])
        self.assertIn("https://www.kioware.com/renew-kioware-support/", details["sources"])
        self.assertIn("https://account.kioware.com/supportrenewal.aspx", details["sources"])

    def test_classic_factory_values_are_scoped_to_each_edition(self):
        details = self.rows["kioware-classic"]["details"]
        self.assertIn("defaults remain unverified", details["sessionControl"])
        self.assertIn("limit cache removal to HTTPS", details["sessionControl"])
        guide = (catalog.ROOT / "docs/browsers/device-browsers.md").read_text()
        section = guide.split("#### Factory settings by Classic edition", 1)[1].split("### ", 1)[0]
        for label in ("Lite 6.3.0", "Lite 6.5.0", "Kiosk Basic 6.5.0"):
            self.assertIn(label, section)
        for edition in ("Lite 7.5.0", "Basic 7.6.0", "Full 7.6.0", "Lite 7.7.0", "Basic 7.7.0", "Full 7.7.0"):
            self.assertIn(f"| {edition} | Unverified | Unverified |", section)
        for path in ("new_versions_of_kioware_lite_and_basic_ship", "kioware_lite_version_650_released",
                     "kioware_kiosk_basic_version_650_released"):
            url = f"https://www.kioware.com/{path}/"
            self.assertIn(url, details["sources"])
            self.assertIn(url, section)

    def test_kioware_capture_manifest_distinguishes_sources(self):
        details = self.rows["kioware-classic"]["details"]
        import json
        captures = json.loads((catalog.ROOT / "reports/2026-12-30/kioware-classic.json").read_text())
        sources = {item["source"] for item in captures if item["status"] == 200}
        for pid in (2, 3, 4):
            self.assertIn(f"https://www.kioware.com/versionhistory.aspx?pid={pid}", sources)
        self.assertIn("https://www.kioware.com/download.aspx?m=Download&cat=KWClassic", sources)
        for item in captures:
            self.assertRegex(item["recordSha256"], r"^[a-f0-9]{64}$")
            self.assertGreater(item["length"], 0)
            self.assertTrue(item["archive"].startswith("https://data.commoncrawl.org/crawl-data/"))
        self.assertIn("Final builds are unconfirmed", details["summary"])
        for capture in ("20200416221355", "20210101092636", "20220501194935"):
            self.assertTrue(any(f"replay/{capture}id_/" in url for url in details["sources"]))

    def test_kioware_history_corroborates_ifv_versions(self):
        row = self.rows["kioware-classic"]
        todo = (catalog.ROOT / "TODO.md").read_text()
        for version, page in (("7.2.1", 27), ("7.7.0", 21)):
            self.assertIn(version, row["details"]["summary"])
            self.assertIn(f"#page={page}) lists Lite {version}", todo)
        guide = (catalog.ROOT / "docs/browsers/device-browsers.md").read_text()
        self.assertIn("ConfigBrowserTab.html--browserEmulationMode", guide)
        self.assertIn("ConfigAttractTab.html--sessionEndBrowser", guide)
        self.assertIn("https://arquivo.pt/noFrame/replay/20191011094126id_/https://www.kioware.com/",
                      row["details"]["sources"])

    def test_kioware_manual_versions_are_distinct_from_release_entries(self):
        details = self.rows["kioware-classic"]["details"]
        for edition in (2, 4):
            for chapter in ("manualinstallation", "configattracttab"):
                self.assertIn(f"https://account.kioware.com/docs.aspx?u={chapter}.html&p=1&v=7.7.0&t={edition}",
                              details["sources"])
        self.assertFalse(any("v=7.2.1" in url for url in details["sources"]))
        self.assertIn("also clears cookies", details["sessionControl"])

    def test_classic_browser_trial_is_not_the_basic_or_lite_package(self):
        import json
        captures = json.loads((catalog.ROOT / "reports/2026-12-30/kioware-classic.json").read_text())
        groups = set()
        for entry in captures:
            if entry["status"] != 200 or "cat=KWClassic" not in entry["source"]:
                continue
            browser = "kwb=true" in entry["source"]
            groups.add(browser)
            trials = [(p["edition"], p["version"], p["displaySize"]) for p in entry["advertisedTrials"]]
            if browser:
                self.assertEqual(trials, [("Browser", "7.3.0", "9.1 MB")])
            else:
                self.assertEqual(trials, [("Lite", "7.7.0", "11.8 MB"), ("Basic/Full", "7.7.0", "14.1 MB")])
        self.assertEqual(groups, {True, False})

    def test_classic_download_redirect_is_not_package_evidence(self):
        import json
        entries = json.loads((catalog.ROOT / "reports/2026-12-30/kioware-classic.json").read_text())
        classic = [e for e in entries if e["source"].endswith("cat=KWClassic")]
        dates = sorted(e["captured"][:10] for e in classic if e["status"] == 200)
        self.assertEqual((len(set(dates)), dates[0], dates[-1]), (9, "2019-03-21", "2021-05-06"))
        redirect, = [e for e in classic if e["status"] == 301]
        self.assertNotIn("advertisedTrials", redirect)
        self.assertEqual(redirect["captured"][:10], "2021-09-17")
        destination, = [e for e in entries if e["source"] == redirect["location"]]
        self.assertEqual(destination["captured"][:10], redirect["captured"][:10])
        self.assertEqual(destination["advertisedTrials"],
                         [{"edition": "Windows", "version": "8.29", "displaySize": "121.5 MB"}])
        summary = self.rows["kioware-classic"]["details"]["summary"]
        self.assertIn("Authenticode signatures remain unverified", summary)
        self.assertNotIn("8.29", summary)

    def test_classic_support_terms_have_edition_specific_sources(self):
        import json
        details = self.rows["kioware-classic"]["details"]
        self.assertIn("optional annual client support", details["summary"])
        self.assertIn("Lite FAQ describes 30 days", details["supportNote"])
        self.assertIn("date remains unconfirmed", details["supportNote"])
        captures = json.loads((catalog.ROOT / "reports/2026-12-30/kioware-classic.json").read_text())
        for route in ("kwlclassic", "kwk_basicclassic", "kwfwsclassic"):
            years = {c["captured"][:4] for c in captures
                     if f"/{route}.aspx?" in c["source"] and c["source"].endswith("_pricing")}
            self.assertEqual(years, {"2018", "2021"})
        for faq in ("-2060584041", "-576862307"):
            self.assertIn(f"https://account.kioware.com/faqs.aspx?id={faq}", details["sources"])

    def test_classic_cleanup_controls_and_reset_evidence(self):
        details = self.rows["kioware-classic"]["details"]
        guide = (catalog.ROOT / "docs/browsers/device-browsers.md").read_text()
        for edition in (2, 4):
            for chapter in ("configattracttab", "configfilemenu"):
                url = f"https://account.kioware.com/docs.aspx?u={chapter}.html&p=1&v=7.7.0&t={edition}"
                self.assertIn(url, details["sources"])
                self.assertIn(url, guide)
        self.assertIn("inactivity timer active", details["sessionControl"])
        self.assertIn("default printer", details["sessionControl"])
        for name in ("Lite", "Basic", "Full"):
            self.assertIn(f"| {name} 7.7.0 | Unverified | Unverified |", guide)

    def test_classic_client_parity_and_configuration_evidence(self):
        import json
        details = self.rows["kioware-classic"]["details"]
        self.assertIn("Basic and Full shared client features", details["summary"])
        self.assertIn("Full added centralized management", details["summary"])
        self.assertIn("https://account.kioware.com/docs.aspx?u=confighelpmenu.html&p=1&v=7.7.0&t=4", details["sources"])
        records = json.loads((catalog.ROOT / "reports/2026-12-30/kioware-classic.json").read_text())
        sources = {c["source"].split("/")[-1].lower() for c in records
                   if c["status"] == 200 and c["captured"].startswith("2021-")}
        for route in ("kwk_basicclassic.aspx", "kwfwsclassic.aspx"):
            self.assertIn(route, sources)
        for route in ("kwlclassic.aspx", "kwk_basicclassic.aspx", "kwfwsclassic.aspx"):
            self.assertTrue(any(s.startswith(route + "?") and s.endswith("configtool") for s in sources), route)
        self.assertIn("defaults remain unverified", details["sessionControl"])

    def test_classic_monitoring_scope_and_printer_evidence(self):
        import json
        details = self.rows["kioware-classic"]["details"]
        self.assertIn("chart marks remote monitoring for Full only", details["summary"])
        self.assertIn("separate Remote Monitoring model remain unverified", details["summary"])
        records = json.loads((catalog.ROOT / "reports/2026-12-30/kioware-classic.json").read_text())
        self.assertTrue(any(r["source"].endswith("/kioware-comparison-chart-windowsclassic.pdf")
                            and r["captured"].startswith("2019-02-16") and r["status"] == 200 for r in records))
        guide = (catalog.ROOT / "docs/browsers/device-browsers.md").read_text()
        for chapter in ("configservertab", "configextdevicestab", "configtoolsmenu"):
            url = f"https://account.kioware.com/docs.aspx?u={chapter}.html&p=1&v=7.7.0&t=4"
            self.assertIn(url, details["sources"])
            self.assertIn(url, guide)
        for term in ("Boca Lemur USB", "Hengstler C-56", "PJL", "programmable retraction"):
            self.assertIn(term, guide.split("#### Classic printer support")[1].split("####")[0])
