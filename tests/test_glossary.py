"""Check the field guide and the reviewed topic map without fetching external pages."""

from pathlib import Path
import re
import unittest

from scripts import catalog


ROOT = Path(__file__).resolve().parents[1]
GUIDE = (ROOT / "docs/research/glossary.md").read_text()
TERMS = re.findall(r"^### (.+)$", GUIDE, re.M)
IDS = {name.lower().replace(" ", "-").replace(".", "") for name in TERMS}


class GlossaryTests(unittest.TestCase):
    def test_alphabet_and_references(self):
        self.assertEqual(TERMS, sorted(TERMS, key=str.casefold))
        self.assertEqual(len(TERMS), len(IDS))
        self.assertGreaterEqual(len(IDS), 49)
        letters = sorted({name[0] for name in TERMS})
        self.assertEqual(re.findall(r"^## ([A-Z])$", GUIDE, re.M), letters)
        self.assertEqual(re.findall(r"\[([A-Z])\]\(#[a-z]\)", GUIDE), letters)
        for section in GUIDE.split("\n### ")[1:]:
            links = set(re.findall(r"\]\(#([a-z0-9-]+)\)", section))
            self.assertGreaterEqual(len(links), 2)
            self.assertFalse(links - IDS)
            self.assertRegex(section, r"\]\((https://|\.\./)")

    def test_catalog_links_resolve(self):
        links = set(re.findall(r"/#resource/([\w-]+)", GUIDE))
        self.assertIn("playwright", links)
        self.assertFalse(links - catalog.load_catalog()[1].keys())

    def test_topic_map(self):
        report = (ROOT / "reports/discovery/glossary.md").read_text()
        sources = re.findall(r"crawlroute.com/glossary/([a-z0-9-]+)/", report)
        targets = re.findall(r"glossary.md#([a-z0-9-]+)", report)
        self.assertEqual(len(set(sources)), 25)
        self.assertEqual(len(set(targets)), 25)
        self.assertFalse(set(targets) - IDS)
        self.assertTrue({"dom", "cdp", "browser-context", "rag", "robotstxt"} <= set(targets))
