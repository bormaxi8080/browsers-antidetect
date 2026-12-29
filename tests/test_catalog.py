"""Regression checks for catalog inputs, provenance and offline exercises."""

import json
import math
import re
import unittest
from unittest.mock import patch

import yaml

from scripts import catalog


class GuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.groups, cls.records = catalog.load_catalog()
        cls.entries = catalog.load_inventory()
        cls.decisions = catalog.read_yaml("drafts/review.yaml")

    def test_profile_review_links(self):
        comparison = (catalog.ROOT / "docs/antidetect/comparison.md").read_text()
        directory = (catalog.ROOT / "docs/antidetect/directory.md").read_text()
        for record in self.groups[catalog.GROUPS["antidetect"]]:
            path = record["article"].removeprefix("docs/antidetect/")
            self.assertTrue(path.startswith("products/"), record["id"])
            self.assertIn(f"]({path})", comparison)
            self.assertIn(f"]({path})", directory)

    def test_duplicate_yaml_key(self):
        with self.assertRaisesRegex(ValueError, "Duplicate mapping key"):
            yaml.load("id: alpha\nid: beta", Loader=catalog.UniqueLoader)

    def test_bad_record(self):
        for change in (
            {"id": "Two Words"},
            {"website": "https://example.invalid/not-cited"},
            {"website": "file:///local.txt"},
            {"reviewed": "2026-02-30"},
            {"reviewed": "9999-12-31"},
            {"article": "docs/../README.md"},
            {"github": None, "license": "MIT"},
            {"inventory": "B045"},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                catalog.check_record(self.records["google-chrome"] | change, "sample")

    def test_duplicate_record_or_url(self):
        original = catalog.read_yaml("data/browsers.yaml")
        for duplicate, message in ((original[0], "Duplicate identifier"),
                                   (original[0] | {"id": "another-id"}, "Repeated source")):
            with patch.object(catalog, "read_yaml", return_value=original + [duplicate]):
                with self.assertRaisesRegex(ValueError, message):
                    catalog.load_catalog()

    def test_repeated_destination_preserves_both_bookmarks(self):
        assigned = catalog.align(self.entries, self.records, self.decisions)
        self.assertEqual(set(assigned), set(self.entries))
        for code in ("B053", "P009"):
            self.assertEqual(assigned[code][1]["id"], "isbot")
        tracker = catalog.status_page(self.entries, assigned)
        self.assertCountEqual(re.findall(r"^\| ([BPE]\d{3}) \|", tracker, re.M), self.entries.keys())

    def test_assignment_conflicts(self):
        for code, message in (("B999", "Unknown bookmark"), ("P009", "Conflicting assignments")):
            with self.assertRaisesRegex(ValueError, message):
                catalog.align(self.entries, self.records, {"partial": {}, "excluded": {code: "Example"}})

    def test_guide_references_require_the_matching_source(self):
        assigned = catalog.align(self.entries, self.records, self.decisions)
        self.assertEqual(len(assigned), 153)
        for code in ("B032", "B001", "B102"):
            self.assertEqual(assigned[code][0], "Referenced")
        self.assertEqual(assigned["B030"][0], "Partial")
        self.assertEqual(assigned["E007"][0], "Pending")
        wrong = self.decisions | {"referenced": {"B032": self.decisions["referenced"]["B017"]}}
        with self.assertRaisesRegex(ValueError, "Missing guide citation"):
            catalog.align(self.entries, self.records, wrong)

    def test_pending_and_partial_are_distinct(self):
        entries = {"B001": ("One", "Verify"), "B002": ("Two", "Check")}
        decisions = {"partial": {"B001": {"record": "related", "reason": "Context only"}}, "excluded": {}}
        assigned = catalog.align(entries, {"related": {"inventory": []}}, decisions)
        self.assertEqual(assigned["B001"][0], "Partial")
        self.assertEqual(assigned["B002"], ("Pending", None, "Check"))

    def test_catalog_output_is_current(self):
        output = catalog.catalog_page(self.groups, len(self.records), catalog.navigation())
        self.assertEqual(output, (catalog.ROOT / catalog.CATALOG).read_text(encoding="utf-8"))

    def test_measurement_example(self):
        raw = (catalog.ROOT / "docs/examples/measurements.json").read_text(encoding="utf-8")
        sample = json.loads(raw)
        before, after = sample["before"], sample["after"]
        frequencies = [before.count(x) for x in set(before)]
        probabilities = [n / len(before) for n in frequencies]
        self.assertAlmostEqual(-sum(p * math.log2(p) for p in probabilities), 1.75)
        self.assertEqual(frequencies.count(1) / len(before), 0.25)
        pairs = [(a, b) for a, b in zip(before, after, strict=True) if b is not None]
        self.assertEqual((sum(a == b for a, b in pairs), len(pairs)), (6, 7))

    def test_article_example(self):
        docs = catalog.ROOT / "docs"
        article = (docs / "examples/article.html").read_text(encoding="utf-8")
        chapter = (docs / "extraction/content.md").read_text(encoding="utf-8")
        expected = json.loads(chapter.split("```json")[1].split("```")[0])
        self.assertIn(f"<h1>{expected['title']}</h1>", article)
        self.assertIn(f'datetime="{expected["date"]}"', article)
        self.assertEqual(re.findall(r"<p>(.*?)</p>", article), expected["paragraphs"])

    def test_reference_counts(self):
        docs = catalog.ROOT / "docs"
        sample = json.loads((docs / "examples/expected.json").read_text(encoding="utf-8"))
        chapter = (docs / "preservation/verify-a-capture.md").read_text(encoding="utf-8")
        expanded = json.loads(chapter.split("```json")[1].split("```")[0])["expected"]
        first, last = sample["states"]
        for state in (first, last):
            self.assertEqual(state["occurrences"], state["browser_references"] + state["reading_list"])
            self.assertEqual(state["distinct_destinations"], state["occurrences"] - 1)
        self.assertEqual(last["occurrences"] - first["occurrences"], 97)
        self.assertEqual(expanded["shared_path"], sample["shared_path"])
        for key in ("browser_references", "reading_list", "occurrences", "distinct_destinations", "last_browser_path"):
            self.assertEqual(expanded[key], last[key])
