"""Validate product metadata independently of rendering."""

import unittest

from scripts.catalog import check_details, load_catalog


class DetailTests(unittest.TestCase):
    def test_platforms_are_bound_to_their_engines(self):
        _, records = load_catalog()
        variants = records["duckduckgo"]["details"]["variants"]
        self.assertEqual(next(v["engine"] for v in variants if "Android" in v["platforms"]), "Android WebView")
        self.assertFalse(any("Android" in v["platforms"] and v["engine"] == "WebKit" for v in variants))

    def test_product_metadata_links(self):
        _, records = load_catalog()
        for key, row in records.items():
            info = row["details"]
            self.assertTrue(info.get("publisher"), key)
            if info.get("homepage"):
                self.assertNotEqual(info["homepage"], row["website"], key)
            if info.get("licenseNote") or info.get("repositoryScope"):
                self.assertTrue(row["github"], key)
        self.assertIn("Historical", records["tampermonkey"]["details"]["repositoryScope"])
        self.assertIn("MIT", records["cloakbrowser-manager"]["details"]["licenseNote"])
        self.assertIsNone(records["yandex-browser"]["license"])

    def test_engine_evidence_stays_with_its_edition(self):
        _, rows = load_catalog()
        luna = rows["lunascape"]
        self.assertIn("1.0.1-beta.10", luna["engine"])
        self.assertIn("Chromium 148", luna["engine"])
        editions = luna["details"]["variants"]
        self.assertEqual(set(editions[0]["platforms"]), {"Windows", "macOS", "iOS", "iPadOS", "Android"})
        self.assertTrue(all(v["engine"] is None and v["javascript"] is None for v in editions))
        self.assertIn("password manager", luna["details"]["summary"])
        uc = rows["uc-browser"]["details"]
        self.assertEqual(uc["variants"], [dict(platforms=["Android"], engine="U4", javascript=None)])
        self.assertTrue(any("hl=en_IN" in url for url in uc["sources"]))
        hound = rows["the-hound"]
        self.assertIn("Gecko via LibreWolf", hound["engine"])
        self.assertIn("March 2024 demo only", hound["engine"])
        self.assertTrue(all(v["engine"] is None and v["javascript"] is None
                            for v in hound["details"]["variants"]))
        self.assertIn("https://librewolf.net/", hound["details"]["sources"])
        self.assertNotIn("channels", rows["the-hound"]["details"])
        self.assertEqual(rows["truth-hounds-guide"]["website"], "https://truth-hounds.org/compendium/")

    def test_release_evidence_is_scoped_to_product_and_platform(self):
        _, rows = load_catalog()
        for key, scope in {
            "epic-privacy-browser": "historical, 2020", "uc-browser": "iOS",
            "sigmaos": "Historical", "sessionbox": "extension",
            "dolphin-anty": "automatic updates", "incogniton": "browser release",
            "morelogin": "Numbered releases",
        }.items():
            info = rows[key]["details"]
            self.assertIn(scope, " ".join(info["channels"]), key)
            self.assertTrue(info["sources"], key)
        gx = rows["opera-gx"]["details"]
        self.assertIn("Early Bird", gx["summary"])
        self.assertNotIn("Early Bird", " ".join(gx["channels"]))

    def test_storage_scope_and_unresolved_profiles(self):
        _, rows = load_catalog()
        for key, scope in {
            "blisk": "Incognito", "bromite": "historical", "cromite": "in memory",
            "icab": "Saved sessions", "onion-browser": "exceptions",
            "nook-browser": "development revision", "srware-iron": "Windows portable",
            "uc-browser": "vendor claim", "sigmaos": "cookies (off by default)",
            "safari-technology-preview": "Reading List",
        }.items():
            info = rows[key]["details"]
            self.assertIn(scope, " ".join(info["storage"]), key)
            self.assertTrue(info["sources"], key)

    def test_hound_cleanup_has_a_historical_scope(self):
        _, rows = load_catalog()
        info = rows["the-hound"]["details"]
        note = " ".join(info["storage"])
        for phrase in ("Windows Standard", "April 2024", "cookies and search history", "unverified"):
            self.assertIn(phrase, note)
        self.assertIn("manually added login entries", note)
        self.assertIn("local profile import on macOS", note)
        self.assertTrue(any(url.startswith("https://www.irf.ua/") for url in info["sources"]))
        self.assertNotIn("channels", info)

    def test_hound_current_builds_require_independent_evidence(self):
        _, rows = load_catalog()
        info = rows["the-hound"]["details"]
        self.assertNotIn("releases", info)
        self.assertIn("Persistence after restart was not tested", " ".join(info["storage"]))
        self.assertEqual({p for variant in info["variants"] for p in variant["platforms"]},
                         {"Windows", "macOS"})
        self.assertTrue(all(v["engine"] is None for v in info["variants"]))

    def test_hound_artwork_is_evidence_only(self):
        _, rows = load_catalog()
        row = rows["the-hound"]
        self.assertIn("https://truth-hounds.org/wp-content/uploads/2026/04/mockup-768x453.webp", row["details"]["sources"])
        self.assertNotIn("channels", row["details"])
        self.assertNotIn("releases", row["details"])
        self.assertIsNone(row["github"])

    def test_icecat_local_files_do_not_establish_active_path(self):
        import json
        from pathlib import Path
        report = json.loads(Path("reports/package-evidence.json").read_text())["gnu-icecat"]
        profile = report["profile_storage"]
        self.assertIsNone(profile["active_path"])
        self.assertEqual(profile["relative_paths"], ["times.json", "bookmarkbackups/"])
        for filename in ("application.ini", "icecat-bin", "omni.ja", "omni.ja!/modules/ProfileAge.sys.mjs",
                         "omni.ja!/modules/PlacesBackups.sys.mjs"):
            self.assertRegex(profile["sha256"][filename], r"^[0-9a-f]{64}$")
        info = load_catalog()[1]["gnu-icecat"]["details"]
        self.assertTrue(any(url.endswith("/reports/package-evidence.json") for url in info["sources"]))
        self.assertIn("Fedora 44 RPM, static review", " ".join(info["storage"]))
        self.assertNotIn(profile["profile_identifier"], " ".join(info["storage"]))

    def test_unresolved_licenses_keep_revision_and_scope(self):
        _, rows = load_catalog()
        for key, evidence in {
            "maxthon": "EULA", "lunascape": "section 2.2", "gologin": "empty LICENSE",
            "adspower": "localAPI", "mini-browser": "npm", "noi": "desktop app",
            "mozilla-fingerprinting-in-the-wild-2026": "extended paper",
        }.items():
            row = rows[key]
            info = row["details"]
            self.assertIsNone(row["license"], key)
            self.assertIn(evidence, info["licenseNote"])
            self.assertTrue(info["licenseFollowUp"])
            self.assertRegex(next(url for url in info["sources"] if url.startswith(row["github"] + "/tree/")),
                             r"/tree/[0-9a-f]{40}$")
        self.assertNotIn("model", rows["noi"]["details"])
        self.assertIn("https://www.youtube.com/watch?v=cZagDz_mSTg", rows["the-hound"]["details"]["sources"])

    def test_pending_license_needs_evidence(self):
        for missing in ("licenseNote", "sources"):
            info = dict(licenseFollowUp="Check SDK", licenseNote="Empty file", sources=["https://example.org/"])
            del info[missing]
            with self.assertRaises(ValueError):
                check_details(info, "fixture")

    def test_repository_scope_and_profile_evidence(self):
        _, rows = load_catalog()
        sdk = rows["kameleo"]
        self.assertIsNone(sdk["license"])
        self.assertIn("MIT", sdk["details"]["licenseNote"])
        self.assertEqual(sum(url.endswith("/LICENSE.txt") for url in sdk["details"]["sources"]), 3)
        self.assertIn("README", rows["vibetest-mcp"]["details"]["licenseNote"])
        self.assertIn("BSD 3-Clause", rows["web-platform-tests"]["details"]["licenseNote"])
        for key in ("webdriver-bidi", "w3c-mitigating-browser-fingerprinting-in-web-specifications"):
            self.assertIn("published document", rows[key]["details"]["licenseNote"])
        self.assertIn("Optional sync", rows["dia"]["details"]["storage"])
        self.assertIn("Nightly", rows["gnome-web-epiphany"]["details"]["channels"])

    def test_missing_evidence_can_remain_unknown(self):
        check_details({"variants": [{"platforms": ["macOS"], "engine": None, "javascript": None}]}, "item")

    def test_reject_malformed_metadata(self):
        variant = {"platforms": ["Windows"], "engine": "Blink", "javascript": "V8"}
        for details in ({"model": "Maybe"}, {"channels": ["Stable", "Stable"]}, {"storage": "Local"},
                        {"variants": [variant, variant]}, {"variants": [variant | {"platforms": ["Desktop"]}]},
                        {"publisher": ""}, {"sources": ["file:///test"]}, {"releases": "https://user@example.org"},
                        {"homepage": "http://example.com"}, {"repositoryScope": ""}, {"licenseNote": "<script>"},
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

class AdvisoryTests(unittest.TestCase):
    def test_advisories_need_evidence_and_plain_text(self):
        for obj in ({"advisory": "Unverified", "advisoryType": "Historical finding"},
                    {"advisory": "<script>", "advisoryType": "Data transfer", "sources": ["https://example.com/"]},
                    {"advisoryType": "Unreviewed"},
                    {"advisory": "Test", "advisoryType": "Unreviewed", "sources": ["https://example.com/"]}):
            with self.assertRaises(ValueError):
                check_details(obj, "sample")

    def test_advisories_are_scoped(self):
        _, rows = load_catalog()
        notes = {k: v["details"]["advisory"] for k, v in rows.items() if "advisory" in v["details"]}
        self.assertTrue({"yandex-browser", "microsoft-edge", "uc-browser", "maxthon", "adspower",
                         "brave", "apple-safari", "dia", "onion-browser"} <= notes.keys())
        self.assertIn("stopped", notes["yandex-browser"])
        self.assertEqual(rows["yandex-search"]["details"]["advisoryType"], "Sensitive use warning")
        self.assertIn("Potentially unsafe", notes["yandex-search"])
        self.assertIn("queries", notes["yandex-search"])
        self.assertNotIn("spyware", notes["yandex-search"].lower())
        self.assertIn("Supply chain", notes["adspower"])
        self.assertEqual(rows["duckduckgo"]["details"]["advisoryType"], "Scope limitation")
        self.assertIn("ad click", notes["duckduckgo"])
        self.assertIn("1.20.110", notes["brave"])
        self.assertIn("installation profile ID", notes["vivaldi"])

    def test_privacy_links_and_classification(self):
        from pathlib import Path
        _, records = load_catalog()
        import re
        guide = Path("docs/research/privacy-advisories.md").read_text()
        index = Path("docs/research/privacy-review.md").read_text()
        sections = re.split(r"^## ", guide, flags=re.MULTILINE)[1:]
        for key, row in records.items():
            details = row["details"]
            if "advisory" not in details:
                continue
            self.assertIn(f"privacy-advisories.md#{key})", index)
            section = next((s for s in sections if re.sub(r"[^a-z0-9]+", "-", s.splitlines()[0].lower()).strip("-") == key), "")
            self.assertTrue(any(f"({url})" in section for url in details["sources"]), key)
            self.assertIn(f'| {details["advisoryType"]} | [{details["advisory"]}]', index)

    def test_review_counts_and_remaining_queue(self):
        from collections import Counter
        from pathlib import Path
        _, records = load_catalog()
        rows = [line.split(" | ") for line in Path("docs/research/privacy-review.md").read_text().splitlines()
                if line.startswith("| [")]
        self.assertEqual(len(rows), len(records))
        self.assertEqual(len({r[0] for r in rows}), len(rows))
        table = Path("docs/research/privacy-review.md").read_text()
        queue = Path("TODO.md").read_text().split("## Catalog privacy review queue")[1].split("## ", 1)[0]
        for kind, count in Counter(r[1] for r in rows).items():
            self.assertIn(f"| {kind} | {count} |", table)
        for label, kind, _ in rows:
            self.assertEqual(label[2:] in queue, kind in {"Open question", "Source gap"}, label)

    def test_madify_release_and_sync_evidence(self):
        from pathlib import Path
        from reports.madify_windows import HASHES, check
        details = load_catalog()[1]["madify"]["details"]
        report = Path("reports/madify.md").read_text()
        guide = Path("docs/research/privacy-advisories.md").read_text().split("## Madify\n")[1].split("\n## ")[0]
        self.assertIn("Google Drive", guide)
        self.assertIn("icons for saved sites", guide)
        self.assertIn("no Authenticode signature", guide)
        self.assertIn("overlapping Ember tabs", details["advisory"])
        for anchor in ("ember-tabs-and-private-windows", "translation-on-windows", "ten-minute-network-tests",
                       "storage-isolation-across-tabs", "crash-recovery-and-profile-residue"):
            self.assertTrue(any(s.endswith("#" + anchor) for s in details["sources"]))
            self.assertIn("#" + anchor, guide)
        self.assertIn("hidden text", details["advisory"])
        self.assertTrue(any(s.endswith("#translation-request-contents") for s in details["sources"]))
        self.assertIn("GitHub build provenance", report)
        for anchor in ("release-files", "windows-network-observations", "what-sync-copies-and-what-survives-opt-out"):
            self.assertTrue(any(s.endswith("#" + anchor) for s in details["sources"]))
        for name, digest in HASHES.items():
            self.assertIn(digest, report)
            with self.assertRaises(ValueError):
                check(name, b"unexpected file")
        self.assertIn("d87baa44dd11a4bcaab95943d0bc99648ca4093e", report)
        self.assertIn("mail.google.com", report)
        self.assertIn("NotSigned", report)
        self.assertIn("appDataFolder", report)

    def test_peekvoya_distinguishes_logging_from_local_history(self):
        from pathlib import Path
        _, records = load_catalog()
        details = records["peekvoya"]["details"]
        self.assertEqual(details["advisoryType"], "Data transfer")
        self.assertIn("When logging is enabled", details["advisory"])
        section = Path("docs/research/privacy-advisories.md").read_text().split("## PeekVoya\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("30 recent searches", section)
        for slug in ("privacy", "methodology", "terms"):
            self.assertIn(f"https://peekvoya.com/{slug}", details["sources"])
            self.assertIn(f"(https://peekvoya.com/{slug})", section)

    def test_icecat_package_scope(self):
        import json
        from pathlib import Path
        evidence = json.loads(Path("reports/package-evidence.json").read_text())["gnu-icecat"]
        row = load_catalog()[1]["gnu-icecat"]["details"]
        self.assertIn("application and system", row["advisory"])
        self.assertTrue(any(evidence["packaging_revision"] in url for url in row["sources"]))
        self.assertIn(evidence["build"], evidence["url"])
        self.assertIs(evidence["settings"]["extensions.update.enabled"], False)
        self.assertIs(evidence["settings"]["toolkit.telemetry.enabled"], False)
        self.assertEqual(evidence["settings"]["toolkit.telemetry.server"], "")

    def test_iron_home_is_distinct_from_startup(self):
        import json
        from pathlib import Path
        evidence = json.loads(Path("reports/package-evidence.json").read_text())
        for key, record in evidence.items():
            for field in ("sha256", "file_sha256"):
                self.assertRegex(record[field], r"^[0-9a-f]{64}$")
            self.assertEqual(record["reviewed"], str(load_catalog()[1][key]["reviewed"]))
        settings = evidence["srware-iron"]["settings"]
        self.assertEqual(settings["homepage"], "http://iron-start.com")
        self.assertTrue(settings["browser"]["show_home_button"])
        self.assertEqual(settings["session"]["startup_urls"], [])
        self.assertEqual(settings["first_run_tabs"], [])
        row = load_catalog()[1]["srware-iron"]["details"]
        self.assertIn("Automatic loading was not established", row["advisory"])

    def test_hosted_retention_scope(self):
        _, records = load_catalog()
        for key, rule in {
            "browserless": "1 to 90 days by plan",
            "visualping": "three months by default",
            "testmu-ai": "Web Automation",
            "hyperbrowser": "depends on the plan",
            "stillio": "Optional Google Drive",
        }.items():
            self.assertIn(rule, records[key]["details"]["advisory"], key)

    def test_network_observations_link_to_method(self):
        from pathlib import Path
        _, rows = load_catalog()
        report = Path("reports/extension-network.md").read_text()
        for key, host in {
            "chameleon": "sereneblue.github.io",
            "clearurls": "rules2.clearurls.xyz",
            "noscript": "noscript.net",
            "dnslytics": "addon.dnslytics.uk",
        }.items():
            details = rows[key]["details"]
            self.assertIn(host, details["advisory"])
            self.assertIn(host, report)
            self.assertTrue(any(s.endswith("/reports/extension-network.md") for s in details["sources"]))

    def test_sampling_profiles_match_reviewed_archives(self):
        import json
        from pathlib import Path
        reports = Path("reports")
        audit = json.loads((reports / "tampermonkey-sampling.json").read_text())
        packages = json.loads((reports / "extension-comparison.json").read_text())["packages"]["tampermonkey"]
        for platform, package in packages.items():
            build = audit["builds"][platform]
            self.assertEqual(package["version"], audit["version"])
            self.assertEqual(build["sha256"], package["sha256"])
            self.assertTrue(package["id"].startswith(build["branch"]))
            self.assertEqual(build["threshold_percent"]["script_update"], 10)
        self.assertEqual(audit["builds"]["firefox"]["threshold_percent"]["default"], 50)
        self.assertEqual(audit["builds"]["chrome"]["threshold_percent"]["default"], 1)

    def test_tampermonkey_consent_scope(self):
        from pathlib import Path
        details = load_catalog()[1]["tampermonkey"]["details"]
        self.assertIn("kept the local Matomo visitor ID", details["advisory"])
        guide = Path("docs/research/privacy-advisories.md").read_text().split("## Tampermonkey\n")[1].split("\n## ")[0]
        self.assertIn("www.tampermonkey.net", guide)
        self.assertIn("www.tampermonkey.net", Path("reports/extension-network.md").read_text())
        self.assertTrue(any(s.endswith("/reports/extension-network.md") for s in details["sources"]))
        self.assertIn("simulated day", details["advisory"])
        self.assertIn("blocked delivery", guide)
        self.assertIn("checked on first inspection", guide)
        self.assertIn("popup offered a choice", guide)
        for anchor in ("firefox-consent-and-restart", "how-tampermonkey-selects-matomo-events",
                       "firefox-consent-withdrawal", "firefox-daily-timer", "chrome-consent-withdrawal",
                       "chrome-options-timer"):
            self.assertTrue(any(s.endswith("#" + anchor) for s in details["sources"]))
            self.assertIn("#" + anchor, guide)
        self.assertTrue(any(s.endswith("#tampermonkey-statistics") for s in details["sources"]))
        report = Path("reports/extension-network.md").read_text().split("## Tampermonkey statistics")[1]
        for choice in ("On", "Off"):
            self.assertIn(f"| {choice} | www.tampermonkey.net, blacklist.tampermonkey.net", report)

    def test_firefox_statistics_restart_evidence(self):
        import json
        from pathlib import Path
        reports = Path("reports")
        audit = json.loads((reports / "tampermonkey-consent.json").read_text())
        sampling = json.loads((reports / "tampermonkey-sampling.json").read_text())
        self.assertEqual(audit["version"], sampling["version"])
        for choice in ("enable", "decline"):
            runs = audit["profiles"][choice]
            self.assertEqual([run["session"] for run in runs], ["install", "restart"])
            for run in runs:
                self.assertIs(run["statistics_checked"], choice == "enable")
                hosts = [entry["host"] for entry in run["connect"]]
                self.assertEqual(hosts.count("a.tampermonkey.net"), int(choice == "enable"))
                for entry in run["connect"]:
                    self.assertLess(entry["seconds"], run["elapsed_seconds"])

    def test_safety_check_records_original_ids(self):
        import json
        from pathlib import Path
        reports = Path("reports")
        evidence = json.loads((reports / "extension-comparison.json").read_text())
        items = json.loads((reports / "chrome-safety-check.json").read_text())["items"]
        expected = {k: v["chrome"] for k, v in evidence["packages"].items()}
        expected["hunchly"] = evidence["single_platform"]["hunchly"]
        self.assertEqual(set(items), set(expected))
        _, records = load_catalog()
        for key in items:
            self.assertTrue(any(url.endswith("/chrome-safety-check.json")
                                for url in records[key]["details"]["sources"]), key)
        for key, record in items.items():
            for field in ("id", "version"):
                self.assertEqual(record[field], expected[key][field])
            self.assertEqual(record["enabled"], key != "hunchly")
            self.assertEqual(record["source"] == "Chrome Web Store", key != "hunchly")

    def test_restart_profiles_match_packages(self):
        import json
        from pathlib import Path
        reports = Path("reports")
        profiles = json.loads((reports / "extension-restarts.json").read_text())["profiles"]
        packages = json.loads((reports / "extension-signatures.json").read_text())["packages"]
        self.assertEqual(set(profiles), set(packages) - {"hunchly"})
        for key, builds in profiles.items():
            self.assertEqual(set(builds), set(packages[key]))
            for platform, observation in builds.items():
                self.assertEqual(observation["version"], packages[key][platform]["version"])
                for phase in ("first", "restart"):
                    self.assertNotIn("sample.invalid", observation[phase])
        self.assertIn("rules2.clearurls.xyz", profiles["clearurls"]["firefox"]["restart"])
        self.assertEqual(profiles["chameleon"]["firefox"]["restart"], [])

    def test_blocklist_snapshot_matches_signed_versions(self):
        import json
        from pathlib import Path
        status = json.loads(Path("reports/extension-status.json").read_text())
        packages = json.loads(Path("reports/extension-signatures.json").read_text())["packages"]
        for key, pair in packages.items():
            if "chrome" in pair:
                self.assertEqual(status["chrome_update_response"][key], pair["chrome"]["sha256"])
            if "firefox" in pair:
                row = status["firefox"][key]
                self.assertEqual(row["filter_key"].rsplit(":", 1)[1], pair["firefox"]["version"])
                for leaf in ("cms_leaf", "cose_leaf"):
                    self.assertIn(pair["firefox"][leaf], row["certificates"])
                for flag in ("onecrl_match", "stash_match", "bloomfilter-base", "softblocks-bloomfilter-base"):
                    self.assertIs(row[flag], False)

    def test_signature_snapshot(self):
        import json
        from pathlib import Path
        reports = Path("reports")
        result = json.loads((reports / "extension-signatures.json").read_text())
        paired = json.loads((reports / "extension-comparison.json").read_text())
        packages = paired["packages"]
        for key, row in paired["single_platform"].items():
            packages[key] = {row["platform"]: row}
        for key, row in json.loads((reports / "firefox-evidence.json").read_text()).items():
            packages[key] = {"firefox": row}
        self.assertEqual(set(result["packages"]), set(packages))
        for key, builds in packages.items():
            for platform, build in builds.items():
                proof = result["packages"][key][platform]
                self.assertEqual(proof["sha256"], build["sha256"])
                self.assertEqual(proof["version"], build["version"])
                if platform == "chrome":
                    self.assertIn(result["chrome_store_spki"], proof["verified_spki_sha256"])
                    self.assertGreaterEqual(len(set(proof["verified_spki_sha256"])), 2)
                else:
                    self.assertGreater(proof["payload_files"], 0)
                    if key == "wayback-machine":
                        self.assertRegex(proof["current_cms_and_cose_intermediate"], r"^[0-9a-f]{64}$")
                    for kind in ("cms", "cose"):
                        self.assertEqual(proof[kind] == "current", key != "wayback-machine")

    def test_single_platform_evidence(self):
        import json
        from pathlib import Path
        _, records = load_catalog()
        packages = json.loads(Path("reports/extension-comparison.json").read_text())["single_platform"]
        for key, platform in (("hunchly", "chrome"), ("chameleon", "firefox")):
            self.assertEqual(packages[key]["platform"], platform)
            self.assertIn(packages[key]["version"], records[key]["details"]["advisory"])
        self.assertIn("nativeMessaging", packages["hunchly"]["permissions"])
        self.assertIn("geoip-lookup.vercel.app", records["chameleon"]["details"]["advisory"])
        self.assertIn("unofficial", records["localcdn"]["details"]["advisory"])

    def test_paired_store_evidence(self):
        import json
        from pathlib import Path
        _, records = load_catalog()
        pairs = json.loads(Path("reports/extension-comparison.json").read_text())["packages"]
        self.assertEqual(set(pairs), {"chrome-extension-source-viewer", "wayback-machine",
                                      "dnslytics", "noscript", "tampermonkey"})
        for key, pair in pairs.items():
            chrome, firefox = pair["chrome"], pair["firefox"]
            self.assertRegex(chrome["id"], r"^[a-p]{32}$")
            self.assertTrue(chrome["store"].endswith("/" + chrome["id"]))
            self.assertIn("addons.mozilla.org/api/", firefox["metadata"])
            for build in pair.values():
                self.assertIn("manifest.json", build["files"])
                for digest in [build["sha256"], *build["files"].values()]:
                    self.assertRegex(digest, r"^[0-9a-f]{64}$")
                details = records[key]["details"]
                self.assertIn(build["store"], details["sources"])
                self.assertIn(build["version"], details["advisory"])
        tm = pairs["tampermonkey"]
        self.assertIn("downloads", tm["chrome"]["optional_permissions"])
        self.assertNotIn("downloads", tm["chrome"]["permissions"])
        self.assertIn("downloads", tm["firefox"]["permissions"])
        self.assertIn("proxy", tm["firefox"]["optional_permissions"])
        self.assertEqual(pairs["noscript"]["chrome"]["files"]["ui/siteInfo.js"],
                         pairs["noscript"]["firefox"]["files"]["ui/siteInfo.js"])
        for build in pairs["wayback-machine"].values():
            self.assertIn("bookmarks", build["optional_permissions"])
            self.assertNotIn("bookmarks", build["permissions"])

    def test_firefox_package_links(self):
        import json
        from pathlib import Path
        _, records = load_catalog()
        packages = json.loads(Path("reports/firefox-evidence.json").read_text())
        self.assertEqual(set(packages), {"clearurls", "localcdn", "resurrect-pages"})
        for key, package in packages.items():
            details = records[key]["details"]
            self.assertIn(package["version"], details["advisory"])
            self.assertIn(package["metadata"], details["sources"])
            self.assertIn("manifest.json", package["files"])
            for digest in [package["sha256"], *package["files"].values()]:
                self.assertRegex(digest, r"^[0-9a-f]{64}$")

    def test_privacy_controls_preserve_scope(self):
        _, rows = load_catalog()
        for key, phrases in {
            "mojeek": ("website logs", "API customers can choose"),
            "helium": ("Optional", "up to 30 days"),
            "amiunique": ("four-month", "five-minute"),
            "blacklight": ("cached", "2024"),
            "firefox-developer-edition": ("by default", "submitted"),
        }.items():
            for phrase in phrases:
                self.assertIn(phrase, rows[key]["details"]["advisory"], key)

    def test_profile_recovery_limits(self):
        _, records = load_catalog()
        for key, limit in {
            "gologin": "at least five days",
            "multilogin": "until restored or permanently removed",
            "adspower": "30 days",
            "octo-browser": "72 hours",
        }.items():
            self.assertIn(limit, records[key]["details"]["advisory"], key)
