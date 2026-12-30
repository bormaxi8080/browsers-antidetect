"""Bibliography consistency and duplicate identifier checks."""

import copy
import json
import re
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

    def test_formats_describe_the_same_works(self):
        outputs = {p.suffix: body for p, body in catalog.bibliography(self.papers).items()}
        entries = json.loads(outputs[".json"])
        self.assertGreaterEqual(len(entries), 50)
        self.assertEqual(len(entries), len(self.papers))
        ris = outputs[".ris"].strip().split("\n\n")
        bib = outputs[".bib"].strip().split("\n\n")
        for item, block, record in zip(entries, ris, bib, strict=True):
            key = item["id"]
            c = next(p["citation"] for p in self.papers if p["id"] == key)
            self.assertTrue(block.startswith("TY  - ") and block.endswith("ER  -"))
            self.assertIn("ID  - " + key, block)
            self.assertIn("{" + key + ",", record)
            self.assertEqual(item["issued"]["date-parts"], [[c["year"]]])
            self.assertIn("PY  - " + str(c["year"]), block)
            self.assertIn("year = {" + str(c["year"]) + "}", record)
            self.assertEqual(item.get("DOI"), c["doi"])
            self.assertEqual(item["title"], c["title"])
            self.assertIn("TI  - " + item["title"], block)
            self.assertIn("title = {{" + item["title"] + "}}", record)
            self.assertEqual(len(re.findall(r"^(?:AU|A2)  - ", block, re.M)), len(c["authors"]))
            people = item.get("author", item.get("editor"))
            self.assertEqual([p["given"] + " " + p["family"] for p in people], c["authors"])
            for person in people:
                name = person["family"] + ", " + person["given"]
                self.assertIn(name, block)
                self.assertIn(name, record)
            if c["doi"]:
                self.assertIn("DO  - " + c["doi"], block)
                self.assertIn("doi = {" + c["doi"] + "}", record)

    def test_reject_inconsistent_metadata(self):
        for field, bad in [("affiliations", []), ("fullText", "javascript:alert(1)"),
                           ("artifact", "https://x y.org"), ("related", [])]:
            row = copy.deepcopy(self.papers[0])
            row["citation"][field] = bad
            with self.subTest(field=field), self.assertRaises(ValueError):
                catalog.bibliography([row])
