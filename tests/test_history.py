"""Regression tests for edition boundaries and historical evidence."""
from copy import deepcopy
import unittest

from scripts import catalog, history, ownership, portal


class HistoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = portal.dataset()["records"]
        cls.org = ownership.load(cls.rows)
        cls.data = catalog.read_yaml("data/history.json")

    def test_register_and_timeline(self):
        graph = portal.ecosystem(self.rows)
        dates = [e["date"] for e in graph["timeline"]]
        self.assertLess(dates.index("2008-03-01"), dates.index("September 2008"))
        items = {item["id"]: item for item in graph["graveyard"]}
        self.assertEqual({e["entry"] for e in graph["timeline"] if "entry" in e}, set(items))
        self.assertEqual(items["opera-presto"]["kind"], "Engine transition")
        self.assertEqual(items["kiwi"]["date"], "2025-01")
        self.assertIsNone(items["arc"]["reason"])
        self.assertEqual([e["event"] for e in graph["timeline"] if "arc" in e.get("related", [])],
                         ["Agreement announced", "Acquisition closed"])
        self.assertFalse(any(e["product"] == "bromite" for e in items.values()))
        self.assertEqual([e["date"] for e in graph["timeline"] if e.get("company") == "browser-company"],
                         ["2025-09-04", "2025-10-20"])

    def test_reject_invented_or_dangling_transitions(self):
        for patch in ({"id":"arc"}, {"product":"google-chrome"}, {"date":"2007-02-29"},
                      {"date":"2100-01"}, {"source":"http://example.org"}, {"reason":["missing"]},
                      {"next":["unknown","Unverified","https://example.org/"]}):
            data = deepcopy(self.data)
            data["entries"][0].update(patch)
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                history.compile_history(data,self.rows,[],self.org)

    def test_unknown_event_target(self):
        data = deepcopy(self.data)
        data["events"][0]["entry"] = "unknown"
        with self.assertRaises(ValueError):
            history.compile_history(data,self.rows,[],self.org)

    def test_catalog_history_excludes_archive_only_records(self):
        from scripts.release_diff import attach_history
        rows = {r["id"]: {} for r in self.rows}
        attach_history(rows, self.data)
        self.assertNotIn(None, rows)
        self.assertFalse(rows["dia"])
        self.assertIn("graveyard.opera-presto", rows["opera"])
