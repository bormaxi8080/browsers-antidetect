from datetime import date
import unittest
from scripts import portal, family_tree


class FamilyTree(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = portal.dataset()
        cls.records = data["records"]
        cls.net = portal.ecosystem(cls.records)
        cls.tree = family_tree.build(cls.net, cls.records, date.fromisoformat(data["history"][0]["date"]))

    def test_all_dna_links_retain_original_evidence(self):
        for source, row in zip(self.net["dna"], self.tree["edges"], strict=False):
            self.assertEqual({k:row[k] for k in source},source)
            self.assertTrue(set(row["families"]) <= self.tree["families"].keys())
            self.assertNotIn("date",row)
        self.assertEqual(len(self.tree["edges"]),len(self.net["dna"])+1)
        self.assertEqual(self.tree["edges"][-1]["kind"],"integration")

    def test_dated_events_have_distinct_meanings(self):
        events = self.tree["events"]
        self.assertEqual([e["date"] for e in events],sorted(e["date"] for e in events))
        self.assertEqual([e["date"] for e in events if e["category"]=="acquisition"],["2025-10-20"])
        self.assertTrue(any(e["date"]=="2013-04" and e["category"]=="fork" for e in events))
        self.assertTrue(any(e["products"]==["falkon"] and e["category"]=="rename" for e in events))

    def test_unclassified_links_fail_closed(self):
        edge = dict(self.net["dna"][0],parent="arc",kind="base")
        with self.assertRaises(ValueError):
            family_tree.build(dict(self.net,dna=[edge]),self.records,date(2026,12,31))
