import unittest
from datetime import date

from scripts import portal, profiles


class ProductProfiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = portal.dataset()
        cls.rows = {row["id"]: row for row in cls.data["records"]}

    def test_organization_can_predate_browser(self):
        fact = dict(value="1976", source="https://example.org/", scope="Company", reviewed="2026-01-01")
        profiles.validate({"x":{"Organization founding year":fact}}, {"x"}, date(2026,1,1))
        with self.assertRaises(ValueError):
            profiles.validate({"x":{"Launch year":fact}}, {"x"}, date(2026,1,1))

    def test_browser_profiles_and_scoped_evidence(self):
        browsers = [r for r in self.rows.values() if r["group"] == "browsers"]
        self.assertGreaterEqual(len(browsers), 100)
        self.assertTrue(all(r["profileFacts"] for r in browsers))
        def facts(key):
            return self.rows[key]["profileFacts"]
        self.assertEqual(facts("falkon")["Former name"]["value"], "QupZilla")
        self.assertIn("Wyoming", facts("helium")["Jurisdiction"]["value"])
        self.assertIn("Phoebe", facts("lunascape")["Release tag"]["scope"])
        self.assertNotIn("Release tag", facts("firefox-focus"))
        self.assertIn("Retirement year", facts("ghostery-browser"))
        seller = facts("yandex-browser")["Store seller"]
        self.assertIn("US App Store", seller["scope"])
        self.assertTrue(any(p["source"] == seller["source"] and p["amount"] == "0"
                            for p in self.rows["yandex-browser"]["access"]))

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

    def test_access_terms_are_explicit(self):
        import csv
        import io
        import json
        plans = self.rows["firecrawl"]["access"]
        self.assertEqual([p["card"] for p in plans], ["Not required", "Required", None])
        self.assertIsNone(plans[2]["amount"])
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        for row in csv.DictReader(io.StringIO(stream.getvalue())):
            self.assertEqual(json.loads(row["access"]), self.rows[row["id"]]["access"])

    def test_invalid_offer_cannot_be_published(self):
        plan = self.rows["tavily"]["access"][1]
        def check(items):
            profiles.attach_access([{"id":"x"}], {"x":items}, date(2026,12,30))
        check([plan])
        for patch in ({"amount":"0"}, {"amount":"-1"}, {"amount":"1e6"}, {"unit":None},
                      {"currency":None}, {"pricing":"Free"}, {"account":False}, {"card":"No"},
                      {"source":"http://example.com"}, {"reviewed":"2100-01-01"}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                check([plan | patch])
        with self.assertRaises(ValueError):
            check([plan, plan])
