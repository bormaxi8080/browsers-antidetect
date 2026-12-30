import json
import unittest
from hashlib import sha256

from scripts.catalog import ROOT, load_catalog, read_yaml

CLOUD = set(["browserbase","anchor-browser","browsercloud","steel","kernel","adscrawl","remote-browser","lexmount-browser","headlessbrowserapi","stealthbrowser","surfsky","scrapeless"])


class CloudReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load_catalog()[1]
        cls.guide = (ROOT / "docs/automation/remote-browsers.md").read_text()

    def test_cloud_profiles_and_marks(self):
        logos = read_yaml("data/icons.yaml")["logos"]
        for key in CLOUD:
            with self.subTest(key=key):
                row = self.rows[key]
                self.assertEqual(row["article"], "docs/automation/remote-browsers.md")
                self.assertIn(row["website"], self.guide)
                self.assertIn(row["details"]["sources"][0], self.guide)
                mark = logos[key]
                path = ROOT / "web/assets/marks/cloud-browsers" / (key + "." + mark["format"])
                self.assertEqual(sha256(path.read_bytes()).hexdigest(), mark["sha256"])
                self.assertEqual(mark["usage"], "identification")

    def test_component_scope_and_engine_limits(self):
        for key, scope in {"browserbase": "Python SDK", "kernel": "Browser images",
                           "lexmount-browser": "Moli engine", "scrapeless": "Node.js SDK",
                           "steel": "Steel Browser server", "anchor-browser": "Agent skills"}.items():
            row = self.rows[key]
            self.assertEqual(row["details"]["repositoryScope"], scope)
            self.assertIn(row["license"], row["details"]["licenseNote"])
        self.assertIsNone(self.rows["remote-browser"]["license"])
        self.assertIsNone(self.rows["headlessbrowserapi"]["engine"])
        self.assertEqual(self.rows["lexmount-browser"]["engine"], "Moli or Chromium")

    def test_discovery_uses_service_ids(self):
        rows = json.loads((ROOT / "data/discovery/candidates.json").read_text())
        targets = {r["id"]: r["targets"] for r in rows}
        for key in CLOUD:
            self.assertIn(key, targets[key])
        self.assertNotIn("browserbase-mcp-example", targets["browserbase"])
