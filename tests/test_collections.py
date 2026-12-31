import unittest
from datetime import date
from scripts.curated_lists import load_collections
from scripts.portal import dataset


class CollectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = dataset()
        cls.rows = {r["id"]: r for r in data["records"]}
        cls.entries = load_collections(cls.rows, date.fromisoformat(data["history"][0]["date"]))

    def test_curated_lists(self):
        self.assertGreaterEqual(len(self.entries), 16)
        self.assertIn("osint-research-toolkit", {item["slug"] for item in self.entries})

    def test_reject_invalid_membership_and_metadata(self):
        original = self.entries[0]
        for patch in (dict(slug="../outside"), dict(criteria=""), dict(reviewed="2027-01-01"),
                      dict(items=["brave","bad-id"]), dict(items=["brave","brave"]),
                      dict(slug="historical-browsers",items=["brave","chromium"])):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                load_collections(self.rows,date(2026,12,31),[original | patch])
        with self.assertRaises(ValueError):
            load_collections(self.rows,date(2026,12,31),[original,original])
