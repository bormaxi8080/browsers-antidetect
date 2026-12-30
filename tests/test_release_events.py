import json
import unittest

from scripts import catalog, release_events as updates


class ReleaseEvents(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = json.loads((catalog.ROOT / "data/discovery/updates.json").read_text())
        cls.events = json.loads((catalog.ROOT / "data/release-events.json").read_text())
        cls.products = catalog.load_catalog()[1].keys()

    def test_archive_and_date_precision(self):
        rows = updates.validate(self.snapshot, self.events, self.products)
        self.assertEqual(len(rows), 161)
        self.assertEqual(len(self.snapshot["entries"]), 200)
        self.assertEqual(sum(r["archiveAddition"] for r in rows), 160)
        self.assertEqual(sum(len(r["published"]) == 7 for r in rows), 6)
        self.assertEqual(sum(r["basis"] == "package" for r in rows), 4)
        self.assertEqual({r["product"] for r in rows if r["id"].startswith("crawlee-")},
                         {"crawlee", "crawlee-python"})
        self.assertTrue(all("hold" not in r for r in rows))

    def test_reject_misleading_events(self):
        row, *others = self.events
        for patch in ({"product": "curl"}, {"verified": "2026-01-01"}, {"kind": "rumor"},
                      {"published": "2026-13"}, {"basis": "month"}, {"id": others[0]["id"]},
                      {"basis": "package"}, {"id": "unknown"}, {"kind": "version"}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                updates.validate(self.snapshot, [{**row, **patch}, *others], self.products)

    def test_no_undecided_or_held_events(self):
        with self.assertRaisesRegex(ValueError, "Missing release decision"):
            updates.validate(self.snapshot, self.events[:-1], self.products)
        lead = next(r for r in self.snapshot["entries"] if "hold" in r)
        with self.assertRaisesRegex(ValueError, "Unresolved event"):
            updates.validate(self.snapshot, [{"id": lead["id"]}], self.products)
