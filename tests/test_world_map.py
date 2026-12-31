from datetime import date
import unittest
from scripts import portal, world_map


class MapEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = portal.dataset()
        cls.rows = data["records"]
        orgs = portal.ecosystem(cls.rows)["organizations"]
        cls.world = world_map.build(cls.rows, orgs, date.fromisoformat(data["history"][0]["date"]))

    def test_all_country_badges_and_local_paths(self):
        items = self.world["items"]
        for r in self.rows:
            d = r["details"]
            if d.get("countryCode"):
                self.assertTrue(any(e["product"] == r["id"] and e["country"] == d["countryCode"]
                                    and e["source"] == d["countrySource"] for e in items))
        for row in items:
            shape = self.world["geo"]["countries"][row["country"]]
            self.assertTrue(shape["path"].startswith("M"))
            self.assertTrue(row["source"].startswith("https://"))

    def test_ownership_and_regional_presence_are_scoped(self):
        def by_id(key):
            return {(item["country"],item["basis"]) for item in self.world["items"] if item["product"] == key}
        self.assertEqual(by_id("vivaldi"), {("no","Headquarters"),("is","Regional presence")})
        self.assertIn(("us","Parent registration"),by_id("arc"))
        self.assertNotIn(("ie","Project origin"),by_id("google-chrome"))
        self.assertEqual(by_id("mullvad-browser"), {("se","Distributor address")})
        self.assertFalse(by_id("chromium"))
