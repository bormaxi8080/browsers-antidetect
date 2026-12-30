import unittest
from datetime import date

from scripts import portal, profiles


class ProductProfiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = portal.dataset()
        cls.rows = {row["id"]: row for row in cls.data["records"]}

    def test_role_and_edition_boundaries(self):
        firefox = self.rows["mozilla-firefox"]["profileFacts"]
        self.assertEqual(firefox["Parent company"]["value"], "Mozilla Foundation")
        self.assertNotIn("Jurisdiction", firefox)
        self.assertNotIn("Owner", self.rows["mullvad-browser"]["profileFacts"])
        self.assertIn("Windows 10", self.rows["internet-explorer-11"]["profileFacts"]["Retirement year"]["scope"])
        self.assertEqual(self.rows["microsoft-edge"]["profileFacts"]["Launch year"]["value"], "2020")

    def test_reject_unsupported_fields_dates_and_sources(self):
        fact = dict(value="2009", source="https://example.org/", reviewed="2010-01-01", scope="Stable")
        for field, patch in [("Owner", {"source":"javascript:void(0)"}), ("Launch year", {"value":"2011"}),
                             ("Legal entity", {"scope":""}), ("Origin guess", {}), ("Owner", {"reviewed":"2050-01-01"})]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                profiles.validate({"a": {field: fact | patch}}, {"a"}, date(2026,12,30))
        with self.assertRaises(ValueError):
            profiles.validate({"x": {"Owner":fact}}, {"a"}, date(2026,12,30))

    def test_alternatives_match_both_specialty_and_platform(self):
        def platforms(r):
            return {p for v in r["details"].get("variants", []) for p in v["platforms"]}
        self.assertTrue(self.rows["mozilla-firefox"]["alternatives"])
        for key, row in self.rows.items():
            items = row["alternatives"]
            self.assertLessEqual(len(items), 3)
            self.assertEqual(len(items), len({x["id"] for x in items}))
            for entry in items:
                other = self.rows[entry["id"]]
                self.assertNotEqual(key, entry["id"])
                self.assertEqual((row["category"], row["group"]), (other["category"], other["group"]))
                self.assertEqual(other["status"], "listed")
                self.assertFalse(other["details"].get("lifecycle"))
                self.assertNotEqual(other["details"].get("advisoryType"), "Sensitive use warning")
                self.assertEqual(entry["platforms"], sorted(platforms(row) & platforms(other)))
                if platforms(row) or platforms(other):
                    self.assertTrue(entry["platforms"])
