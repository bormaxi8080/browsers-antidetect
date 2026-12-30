"""The article extractor runs against local, synthetic markup only."""

import hashlib
import json
import unittest
from pathlib import Path

from docs.examples.extract_article import extract


class ExtractionTests(unittest.TestCase):
    def test_recovery_observations(self):
        root = Path(__file__).resolve().parents[1]
        lab = root / "reports/parser-recovery"
        sample = (lab / "sample.txt").read_bytes()
        self.assertIn(hashlib.sha256(sample).hexdigest(), (lab / "README.md").read_text())
        chapter = (root / "docs/extraction/parsers.md").read_text()
        self.assertIn(sample.decode("utf-8"), chapter)
        observed = [line for line in chapter.splitlines() if line.startswith("| [") and " | 0 | " in line]
        self.assertEqual(len(observed), 6)
        for line in observed:
            expected = "1 | 0 | 1" if "HTML4" in line or "Parsel" in line else "0 | 1 | 2"
            self.assertIn(expected, line)

    def test_implementation_and_license_scope(self):
        from scripts.catalog import load_catalog
        rows = load_catalog()[1]
        self.assertEqual(rows["crawlee-python"]["github"], "https://github.com/apify/crawlee-python")
        self.assertNotEqual(rows["crawlee-python"]["github"], rows["crawlee"]["github"])
        for key, term in (("crawl4ai", "attribution"), ("drissionpage", "authorization")):
            self.assertEqual(rows[key]["details"]["model"], "Source available")
            self.assertIn(term, rows[key]["details"]["licenseNote"])
        self.assertEqual(rows["selectolax"]["license"], "MIT")
        self.assertIn("Apache 2.0 for Lexbor", rows["selectolax"]["details"]["licenseNote"])

    def test_manifest(self):
        root = Path(__file__).resolve().parents[1] / "docs/examples"
        sample = json.loads((root / "article-observation.json").read_text(encoding="utf-8"))
        self.assertEqual([row["path"] for row in sample["sources"]], ["article.html", "extract_article.py"])
        for source in sample["sources"]:
            self.assertEqual(hashlib.sha256((root / source["path"]).read_bytes()).hexdigest(), source["sha256"])
        self.assertIsNone(sample["capture_time"])
        self.assertEqual(sample["result"], extract((root / "article.html").read_text(encoding="utf-8")))

    def test_documented_output(self):
        docs = Path(__file__).resolve().parents[1] / "docs"
        example = (docs / "examples/article.html").read_text(encoding="utf-8")
        chapter = (docs / "extraction/content.md").read_text(encoding="utf-8")
        expected = json.loads(chapter.split("```json")[1].split("```")[0])
        self.assertEqual(extract(example), expected)

    def test_preserve_occurrences_and_skip_outside_text(self):
        body = '<h1>A &amp; B</h1><time datetime="2026-04-09"></time><p>One <b>item</b></p><p>One item</p>'
        result = extract(f"<p>menu</p><article>{body}</article><p>footer</p>")
        self.assertEqual(result["paragraphs"], ["One item", "One item"])
        self.assertEqual(result["title"], "A & B")

    def test_incomplete_or_ambiguous(self):
        complete = '<article><h1>Test</h1><time datetime="2026-04-09"></time><p>ok</p></article>'
        for bad in ("", complete * 2, complete.replace("datetime", "value"), complete.replace("</article>", "")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                extract(bad)
