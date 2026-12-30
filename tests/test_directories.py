import unittest
from copy import deepcopy
from collections import Counter

from scripts.discovery import directories as review


class DirectoryReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = review.load_catalog()[1]
        cls.rows = review.load(cls.records)

    def test_report_and_decisions(self):
        self.assertEqual(review.REPORT.read_text(), review.render(self.records))
        self.assertEqual(len(self.rows), 6)
        items = [d for row in self.rows for d in row["decisions"]]
        self.assertEqual(Counter(d["status"] for d in items),
                         dict(added=7, existing=17, related=6, excluded=2, held=4))
        self.assertIsNone(next(d for d in items if d["label"] == "Nightwatch")["target"])

    def test_invalid_decisions(self):
        for patch in (dict(path="/go/referral"), dict(target="unknown-product"),
                      dict(status="held"), dict(status="automatic")):
            rows = deepcopy(self.rows)
            rows[0]["decisions"][0].update(patch)
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                review.load(self.records, rows)

    def test_no_duplicate_additions_or_changed_art(self):
        rows = deepcopy(self.rows)
        rows[-1]["decisions"][-1]["target"] = "lighthouse"
        with self.assertRaises(ValueError):
            review.load(self.records, rows)
        rows = deepcopy(self.rows)
        rows[0]["logo"]["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            review.load(self.records, rows)
