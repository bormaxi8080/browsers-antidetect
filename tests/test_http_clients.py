import unittest

from scripts import catalog, portal
from scripts.discovery import review


class HttpClientTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in catalog.read_yaml("data/scraping.yaml")}

    def test_get_only_and_transform_scope(self):
        for key, redirects in {"httpx": "Opt-in", "curl": "Opt-in",
                               "requests": "Automatic", "aiohttp": "Automatic"}.items():
            self.assertEqual(self.rows[key]["details"]["getRedirects"], redirects)
        self.assertFalse(catalog.HTTP_FIELDS.keys() & self.rows["jq"]["details"].keys())
        self.assertTrue(catalog.HTTP_FIELDS.keys() <= set(portal.FIELDS))
        self.assertEqual(self.rows["curl"]["license"], "curl")
        self.assertIn("CC BY 3.0", self.rows["jq"]["details"]["licenseNote"])

    def test_require_policy_and_citations(self):
        details = self.rows["httpx"]["details"]
        for patch in ({"sources": []}, {"timeoutPolicy": ""}, {"getRedirects": "Sometimes"}):
            with self.subTest(patch=patch), self.assertRaisesRegex(ValueError, "HTTP client evidence"):
                catalog.check_details({**details, **patch}, "sample")

    def test_learning_links_require_full_identity(self):
        for key, (name, domain) in review.GUIDE.items():
            card = dict(id=key, name=name, domain=domain, category="learn")
            self.assertEqual(review.compare(card, {})[:2], ("guide", []))
            for field in card:
                self.assertEqual(review.compare({**card, field: "changed"}, {})[0], "candidate")
