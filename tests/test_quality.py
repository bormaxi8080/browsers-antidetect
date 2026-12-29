import csv
import io
import json
import unittest

from scripts import portal, quality


class QualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = portal.dataset()["records"]
        cls.by_id = {r["id"]: r for r in cls.rows}

    def test_documented_counts_against_snapshot(self):
        snapshot = portal.ROOT / "reports/2026-12-29/quality.json"
        previous = json.loads(snapshot.read_text())["groups"]
        current = quality.summary(self.rows)["groups"]
        for group, fields in previous.items():
            for key, counts in fields.items():
                with self.subTest(group=group, field=key):
                    self.assertGreaterEqual(current[group][key]["Documented"], counts.get("Documented", 0))

    def test_scope_and_review_differ(self):
        self.assertEqual(self.by_id["the-hound"]["quality"]["channels"], "Unknown")
        self.assertEqual(self.by_id["yandex-search"]["quality"]["storage"], "Not applicable")
        self.assertEqual(self.by_id["blisk"]["quality"]["variants"], "Not reviewed")
        self.assertEqual(self.by_id["arc"]["quality"]["channels"], "Not applicable")
        self.assertEqual(self.by_id["arc"]["quality"]["variants"], "Documented")

    def test_totals_and_csv(self):
        out = io.StringIO()
        portal.write_csv(self.rows, out)
        totals = quality.summary(self.rows)
        for item in csv.DictReader(io.StringIO(out.getvalue())):
            r = self.by_id[item["id"]]
            self.assertEqual(json.loads(item["quality"]), r["quality"])
            self.assertEqual(r["quality"].keys(), quality.FIELDS.keys())
            for field in ("publisher", "website"):
                self.assertEqual(r["quality"][field], "Documented")
        for group, fields in totals["groups"].items():
            size = sum(r["group"] == group for r in self.rows)
            for counts in fields.values():
                self.assertEqual(sum(counts.values()), size)
                self.assertLessEqual(set(counts), {"Documented", "Not applicable", "Not reviewed", "Unknown"})
