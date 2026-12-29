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

    def test_loss_cannot_be_hidden_by_another_record(self):
        baseline = json.loads((portal.ROOT / "reports/2026-12-29/catalog-1.9.0.json").read_text())
        self.assertEqual(quality.losses(self.rows, baseline["documented"]), {})
        data = portal.dataset()
        self.assertEqual(data["version"], data["changes"][0]["version"])
        latest = json.loads((portal.ROOT / "reports/2026-12-29/catalog-1.10.0.json").read_text())
        self.assertEqual(quality.losses(self.rows, latest["documented"]), {})
        self.assertEqual(latest["changes"]["kiwi-browser"]["kind"], "added")
        rows = [{"id": "a", "quality": {"engine": "Unknown"}},
                {"id": "b", "quality": {"engine": "Documented"}}]
        self.assertEqual(quality.losses(rows, {"a": ["engine"]}), {"a": ["engine"]})

    def test_history_and_field_links(self):
        from scripts.release_diff import changes
        diff = changes({"a": {"details": {"model": "X"}}, "b": {"id": "b"}},
                       {"a": {"details": {"model": "Y"}}, "c": {"id": "c"}})
        self.assertEqual(diff["a"]["fields"], ["model"])
        self.assertEqual((diff["b"]["kind"], diff["c"]["kind"]), ("removed", "added"))
        self.assertIn("morelogin.com/download", self.by_id["morelogin"]["fieldSources"]["variants"])
        self.assertNotIn("engine", self.by_id["morelogin"]["fieldSources"])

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
