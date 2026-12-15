"""Bibliography consistency and duplicate identifier checks."""

import copy
import unittest

from scripts import catalog


class CitationTests(unittest.TestCase):
    def setUp(self):
        self.papers = catalog.read_yaml("data/publications.yaml")

    def test_export(self):
        outputs = catalog.bibliography(self.papers)
        bib = outputs[catalog.Path("docs/research/references.bib")]
        for row in self.papers:
            self.assertEqual(bib.count("{" + row["id"] + ","), 1)
            self.assertIn(row["website"], bib)
        self.assertEqual(bib.count("{"), bib.count("}"))

    def test_duplicate_doi(self):
        example = next(p for p in self.papers if p["citation"]["doi"])
        other = copy.deepcopy(example)
        other["id"] += "-duplicate"
        with self.assertRaisesRegex(ValueError, "duplicate DOI"):
            catalog.bibliography([example, other])

    def test_invalid_date(self):
        paper = self.papers[0]
        paper["citation"]["year"] = 9999
        with self.assertRaisesRegex(ValueError, "Invalid year"):
            catalog.bibliography([paper])
