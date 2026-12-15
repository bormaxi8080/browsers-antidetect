"""The article extractor runs against local, synthetic markup only."""

import json
import unittest
from pathlib import Path

from docs.examples.extract_article import extract


class ExtractionTests(unittest.TestCase):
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
