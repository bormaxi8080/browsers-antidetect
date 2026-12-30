"""Check standalone browser scope and evidence in the public catalog."""
import unittest
from scripts import portal


class ExpansionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in portal.dataset()["records"] if r["group"] == "browsers"}

    def test_platform_and_component_boundaries(self):
        for key in ("luakit", "dillo"):
            self.assertIn("BSD", self.rows[key]["details"]["variants"][0]["platforms"])
        self.assertEqual(self.rows["dillo"]["engine"], "Dillo")
        self.assertEqual(self.rows["browsh"]["category"], "Terminal browser")
        for key in ("responsively", "thorium", "vieb"):
            edition = self.rows[key]["details"]["variants"][0]
            self.assertEqual((edition["engine"],edition["javascript"]), ("Blink","V8"))
        self.assertEqual(self.rows["ghostery-browser"]["status"], "retired")
        self.assertEqual(self.rows["ironfox"]["details"]["variants"][0]["platforms"], ["Android"])
