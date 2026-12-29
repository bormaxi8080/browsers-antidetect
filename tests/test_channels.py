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
