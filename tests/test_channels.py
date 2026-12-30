from datetime import date
from unittest import TestCase
from scripts import channels


class Channels(TestCase):
    def test_partial_failure_keeps_known_value_and_check_date(self):
        calls = []
        def fetch(url):
            calls.append(url)
            if url == channels.CHROME:
                raise OSError()
            return 200, {"LATEST_FIREFOX_VERSION": "12.5", "FIREFOX_ESR": "invalid"}
        previous = [{"id":"chrome-for-testing", "version":"10.0", "checked":"2026-01-02"}]
        chrome, firefox, esr, *_ = channels.refresh(previous, date(2026, 1, 4), fetch)
        self.assertEqual((chrome["version"], chrome["checked"], chrome["stale"]), ("10.0", "2026-01-02", True))
        self.assertEqual((firefox["version"], firefox["stale"]), ("12.5", False))
        self.assertEqual((esr["version"], esr["stale"]), (None, True))
        self.assertEqual(len(calls), len(set(calls)))

    def test_future_fallback_and_nonversions_are_rejected(self):
        prior = [{"id":"firefox", "version":"17.2", "checked":"2030-01-01"}]
        rows = channels.refresh(prior, date(2026, 1, 4), lambda url: (500,None))
        self.assertTrue(all(r["version"] is None and r["stale"] for r in rows))
        self.assertFalse(channels.valid("<script>"))
        self.assertTrue(channels.valid("153.9.0esr"))

    def test_platforms_and_rollout(self):
        payload = [{"Product":"Stable","Releases":[
            {"Platform":"Windows","Architecture":arch,"ProductVersion":v,"PublishedTime":d}
            for arch,v,d in [("x64","4.1","2026-01-01"),("arm64","9.3","2026-01-03"),
                             ("x64","4.2","2026-01-02")]]}]
        self.assertEqual(channels.parse(channels.EDGE, payload, ("Stable",))[0], "4.2")
        active = {"version":"1.2","fraction":0.4,"serving":{"startTime":"2026-01-01"}}
        ended = dict(active,version="1.1",serving={"startTime":"2025-12-01","endTime":"2025-12-30"})
        self.assertEqual(channels.parse(channels.WIN64, {"releases":[ended,active]}, ()),
                         ("1.2", {"servingSince":"2026-01-01","fraction":0.4}))
        self.assertTrue(channels.valid("163.0b7"))
        self.assertTrue(channels.valid("164.0a1"))

    def test_release_feeds_and_product_ids(self):
        from scripts import portal
        from xml.etree import ElementTree as ET
        ids = {r["id"] for r in portal.dataset()["records"] if r["group"] == "browsers" or r["id"] == "webkit"}
        self.assertTrue(all(channels.product(key) in ids for key in channels.FEEDS))
        url = channels.FEEDS["iceraven"][1]
        base = url.removesuffix(".atom") + "/tag/iceraven-"
        def feed(href):
            return ET.fromstring(f'<feed xmlns="http://www.w3.org/2005/Atom"><entry>'
                                 f'<link rel="alternate" href="{href}"/><updated>2026-12-14T12:00:00Z</updated>'
                                 '</entry></feed>')
        for bad in ("https://example.org/2.55.0", base+"2.55.0-rc", base+"2.55.0/foo"):
            with self.assertRaises(ValueError):
                channels.parse(url, feed(bad), ("iceraven-",))
        version, info = channels.parse(url, feed(base+"2.55.0"), ("iceraven-",))
        self.assertEqual((version, info["entryUpdated"]), ("2.55.0", "2026-12-14"))
        self.assertNotIn("published", info)

    def test_desktop_posts_require_explicit_channel_and_version(self):
        from xml.etree import ElementTree as ET
        for url, path, name, version in (
            (channels.OPERA, ("stable",), "Opera 142.0.6098.63 stable update", "142.0.6098.63"),
            (channels.VIVALDI, (), "Fixes — Desktop Snapshot 4255.6", "4255.6")
        ):
            data = ET.fromstring(f'<rss><channel><item><title>{name}</title>'
                                 f'<link>{url.removesuffix("feed/")}release/</link>'
                                 '<pubDate>Fri, 18 Dec 2026 11:44:17 +0000</pubDate></item></channel></rss>')
            self.assertEqual(channels.parse(url, data, path)[0], version)
            data.find(".//title").text = "Opera 143 developer"
            with self.assertRaises(ValueError):
                channels.parse(url, data, path)

    def test_snapshot_and_preview_are_distinct_from_browser_versions(self):
        self.assertTrue(channels.valid_for("chromium-mac", "1783588"))
        self.assertFalse(channels.valid_for("chromium-mac", "159.0"))
        self.assertTrue(channels.valid_for("safari-preview", "259"))
        self.assertFalse(channels.valid_for("safari", "259"))

    def test_safari_skips_beta_and_requires_release_date(self):
        apple = {"topicSections": [{"identifiers": ["beta", "stable"]}], "references": {
            "beta": {"title": "Safari 27.4 Beta Release Notes"},
            "stable": {"title": "Safari 27.3 Release Notes",
                       "url": "/documentation/safari-release-notes/safari-27_3-release-notes",
                       "abstract": [{"text": "Released December 14, 2026"}]}}}
        self.assertEqual(channels.parse(channels.SAFARI, apple, ())[0], "27.3")
        apple["references"]["stable"]["abstract"][0]["text"] = "Coming soon"
        with self.assertRaises(ValueError):
            channels.parse(channels.SAFARI, apple, ())

    def test_vivaldi_stable_ignores_snapshot_and_other_architectures(self):
        data = "Package: vivaldi-snapshot\nArchitecture: amd64\nVersion: 8.4.1234.1-1"
        url = channels.DEB + "amd64/Packages"
        both = data + "\n\n" + data.replace("snapshot", "stable").replace("8.4", "8.3")
        self.assertEqual(channels.parse(url, both, ("amd64",)), ("8.3.1234.1", {"packageRevision": "1"}))
        with self.assertRaises(ValueError):
            channels.parse(url, both, ("arm64",))

    def test_history_and_syndication(self):
        import tempfile
        from pathlib import Path
        from xml.etree import ElementTree as ET
        rows = []
        for day, version in enumerate(["1.0","1.0","1.1"], 1):
            rows = channels.refresh(rows, date(2026,1,day), lambda url: (200,{"LATEST_FIREFOX_VERSION":version}))
        self.assertEqual([v["seen"] for v in rows[1]["history"]], ["2026-01-03","2026-01-01"])
        with tempfile.TemporaryDirectory() as tmp:
            channels.syndicate(rows, Path(tmp))
            self.assertEqual(len(ET.parse(Path(tmp)/"releases.rss").findall(".//item")), 2)
            self.assertEqual(len(ET.parse(Path(tmp)/"releases.atom").findall("{*}entry")), 2)

    def test_edge_targets_do_not_mix_platforms_or_channels(self):
        payload = [{"Product": "Dev", "Releases": [
            dict(Platform="Windows", Architecture="x64", ProductVersion="8.1", PublishedTime="2026-01-03"),
            dict(Platform="Windows", Architecture="arm64", ProductVersion="7.1", PublishedTime="2026-01-01"),
            dict(Platform="Linux", Architecture="x64", ProductVersion="7.2", PublishedTime="2026-01-02")]}]
        def fetch(url):
            if url == channels.EDGE:
                return 200, payload
            return 503, None
        rows = {r["id"]: r for r in channels.refresh([], date(2026,1,4), fetch)}
        self.assertEqual(rows["edge-dev-win-arm64"]["version"], "7.1")
        self.assertEqual(rows["edge-dev-linux"]["version"], "7.2")
        self.assertTrue(rows["edge-dev-mac"]["stale"])
        self.assertTrue(rows["edge-stable-linux"]["stale"])
        for ch in ("beta","dev","canary"):
            self.assertIn("/win64/channels/" + ch + "/", rows["chrome-win64-" + ch]["source"])
