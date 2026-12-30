from datetime import date
from unittest import TestCase

from scripts import backlog, portal


class ResearchRegister(TestCase):
    def test_release(self):
        db = portal.dataset()
        register = db["backlog"]
        tasks = register["tasks"]
        self.assertEqual(len(tasks), len({t["id"] for t in tasks}))
        self.assertEqual(register["pending"], sum(register["byKind"].values()))
        self.assertEqual(register["version"], db["version"])
        self.assertEqual(register["trend"][-1]["version"], db["version"])
        self.assertEqual(register["trend"][-1]["documented"], db["audit"]["comparison"]["after"])
        self.assertEqual({t["id"] for t in tasks if int(t["id"][1:]) <= 24},
                         {f"B{i:04}" for i in range(1,25)})
        ids = {r["id"] for r in db["records"] if r.get("researchTasks")}
        self.assertEqual(len(ids), register["linkedProducts"])
        for row in db["records"]:
            self.assertEqual(row.get("researchTasks", []),
                             [t["id"] for t in tasks if row["id"] in t["products"] and t["status"] != "closed"])
        privacy = [t for t in tasks if t["section"] == "Catalog privacy review queue"]
        self.assertTrue(privacy)
        self.assertTrue(all(len(t["products"]) == 1 for t in privacy))

    def test_dates_and_closure(self):
        text = "## Group\n- [ ] [Card](https://example.org/) — Check. <!-- B1234 research P1 deferred card 2027-01-16 -->"
        def read(day, source=text):
            return backlog.parse(source, {"card"}, date(2027, 1, day))[0]
        self.assertEqual(read(15)["status"], "deferred")
        self.assertEqual(read(16)["status"], "recheck")
        self.assertEqual(read(16)["title"], "Card — Check.")
        self.assertEqual(read(17, text.replace("[ ]","[x]"))["status"], "closed")
        self.assertEqual(read(17, "\n" + text)["id"], "B1234")

    def test_bad_annotations(self):
        line = "- [ ] Check. <!-- B2222 lab P3 deferred card -->"
        for bad in ("- [ ] Missing metadata", line.replace("P3","P4"), line.replace("card","other"),
                    line.replace("lab","video"), line.replace("card","card,card"),
                    line + "\n" + line.replace("Check.", "Different."),
                    line + "\n" + line.replace("2222", "2223")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                backlog.parse("## Area\n" + bad, {"card"}, date(2026,12,30))
