"""Automation clients and browser infrastructure have different scopes."""
import unittest
from scripts import portal


class InfrastructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in portal.dataset()["records"]
                    if r["group"] in {"automation", "cloud-browsers"}}

    def test_coverage_and_visual_provenance(self):
        for group, minimum in (("automation", 60), ("cloud-browsers", 25)):
            self.assertGreaterEqual(sum(r["group"] == group for r in self.rows.values()), minimum)
        for key in ("cypress", "robot-framework-browser", "agent-browser", "browsercat", "moon"):
            self.assertIn("src", self.rows[key]["icon"])
        for key in ("browsergym", "selenium-grid", "playwright-python"):
            self.assertEqual(self.rows[key]["icon"]["artwork"], "provider")

    def test_license_scope(self):
        self.assertEqual(self.rows["selenium-grid"]["license"], "Apache-2.0")
        self.assertNotEqual(self.rows["selenium-grid"]["website"], self.rows["selenium-webdriver"]["website"])
        self.assertEqual(self.rows["playwright-python"]["details"]["repositoryScope"], "Python binding")
        self.assertIsNone(self.rows["browserstack"]["license"])
        self.assertIn("Cloudflare Browser Rendering", self.rows["cloudflare-browser"]["aliases"])
