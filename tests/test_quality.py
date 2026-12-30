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
        self.assertEqual(self.by_id["blisk"]["quality"]["variants"], "Documented")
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

    def test_field_status_is_independent_of_presence(self):
        from datetime import date, timedelta
        row = self.by_id["morelogin"]
        day = date.fromisoformat(row["reviewed"])
        states = quality.field_status(row, day, {})
        self.assertEqual(states["variants"], "Verified")
        self.assertEqual(states["publisher"], "Unverified")
        self.assertEqual(self.by_id["the-hound"]["fieldStatus"]["channels"], "Unknown")
        self.assertEqual(self.by_id["arc"]["fieldStatus"]["channels"], "Not applicable")
        self.assertEqual(quality.field_status(row, day + timedelta(days=179), {})["variants"], "Verified")
        self.assertEqual(quality.field_status(row, day + timedelta(days=180), {})["variants"], "Outdated")
        refs = [row["website"], row["details"]["sources"][0]]
        self.assertEqual(quality.field_status(row, day, {"variants": refs})["variants"], "Conflicting")
        for bad in ({"variants": refs[:1]}, {"bogus": refs}, {"variants": [refs[0], "https://invalid.example"]}):
            with self.assertRaises(ValueError):
                quality.field_status(row, day, bad)

    def test_audit_reconciles_all_fields_and_csv(self):
        audit = portal.dataset()["audit"]
        self.assertEqual(set(audit["states"]), set(quality.STATES))
        self.assertEqual(sum(audit["states"].values()), len(self.rows) * len(quality.FIELDS))
        for key in ("byGroup", "byCategory"):
            buckets = audit[key].values()
            self.assertEqual(sum(b["records"] for b in buckets), len(self.rows))
            self.assertEqual(sum(b["verified"] for b in buckets), audit["states"]["Verified"])
            self.assertEqual(sum(b["documented"] for b in buckets), audit["comparison"]["after"])
            self.assertTrue(all(b["verified"] <= b["documented"] <= b["applicable"] for b in buckets))
        out = io.StringIO()
        portal.write_csv(self.rows, out)
        for row in csv.DictReader(io.StringIO(out.getvalue())):
            self.assertEqual(json.loads(row["fieldStatus"]), self.by_id[row["id"]]["fieldStatus"])

    def test_snapshot_tracks_churn_separately_from_field_changes(self):
        from datetime import date
        a, b = self.rows[:2]
        before = {"version":"old", "documented": {a["id"]: ["website", "former"], "removed": []}}
        result = quality.audit([a, b], before, "new", date.today())["comparison"]
        self.assertEqual(result["added"], [b["id"]])
        self.assertEqual(result["removed"], ["removed"])
        self.assertEqual(result["fields"][a["id"]]["lost"], ["former"])
        self.assertIn("publisher", result["fields"][a["id"]]["gained"])
