import json
import unittest

from scripts import catalog, portal
from scripts.discovery import review


class WebDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in catalog.read_yaml("data/scraping.yaml")}

    def test_hosted_services_are_separate(self):
        matches = {r["id"]: r for r in json.loads((review.DATA / "candidates.json").read_text())}
        for source, target in (("scrapegraphai", "scrapegraphai-api"), ("context-dev", "context-dev")):
            self.assertEqual(matches[source]["targets"], [target])
            self.assertEqual(matches[source]["status"], "covered")
            self.assertNotIn("advisory", self.rows[target]["details"])
        api = self.rows["scrapegraphai-api"]
        self.assertNotEqual(api["github"], self.rows["scrapegraphai"]["github"])
        self.assertEqual(api["details"]["repositoryScope"], "Python client")

    def test_shutdown_scope(self):
        self.assertEqual(self.rows["parse-bot"]["status"], "retirement-announced")
        self.assertEqual(self.rows["parsehub"]["status"], "listed")

    def test_evidence_and_output_contract(self):
        self.assertTrue(catalog.EXTRACTION_FIELDS.keys() <= set(portal.FIELDS))
        details = self.rows["jina-reader"]["details"]
        for patch in ({"sources": []}, {"resultType": "API"}, {"extractionWorkflow": "Cloud"}):
            with self.subTest(patch=patch), self.assertRaisesRegex(ValueError, "invalid extraction"):
                catalog.check_details({**details, **patch}, "sample")
