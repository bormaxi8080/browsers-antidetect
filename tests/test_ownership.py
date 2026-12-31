"""Check control edges separately from developer and collaboration roles."""
import unittest

from scripts import ownership, portal


class OwnershipTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = portal.dataset()["records"]

    def setUp(self):
        self.data = ownership.load(self.records)
        self.edges = self.data["relationships"]

    def test_roles_and_control(self):
        self.assertEqual({k for k, e in self.data["entities"].items() if "mullvad-browser" in e["products"]},
                         {"mullvad", "tor-project"})
        parents = {r["child"]: r["parent"] for r in self.edges}
        self.assertEqual(parents["mullvad"], "amagicom")
        self.assertNotIn("tor-project", parents)
        deal = next(e for e in self.edges if e["child"] == "browser-company")
        self.assertEqual([e[:2] for e in deal["events"]],
                         [["2025-09-04", "Agreement announced"], ["2025-10-20", "Acquisition closed"]])

    def invalid(self):
        with self.assertRaises(ValueError):
            ownership.validate(self.data, self.records)

    def test_cycles(self):
        self.edges.append(dict(self.edges[0], parent="mozilla-corporation", child="mozilla-foundation"))
        self.invalid()

    def test_conflicting_parent(self):
        self.edges.append(dict(self.edges[0], parent="alphabet"))
        self.invalid()

    def test_unknown_products(self):
        self.data["entities"]["apple"]["products"]["missing"] = ["Publisher", "https://www.apple.com/"]
        self.invalid()

    def test_unsafe_links(self):
        self.data["entities"]["google"]["links"]["GitHub"] = "https://github.com.evil.example/google"
        self.invalid()

    def test_event_evidence_and_chronology(self):
        event = self.edges[1]["events"][0]
        event[0] = "2016-01-01"
        self.invalid()
        event[0] = "2015-08-10"
        event[3] = ""
        self.invalid()

    def test_release_history_scopes_control_changes(self):
        from scripts.release_diff import attach_ownership, changes
        before = {row["id"]: {} for row in self.records}
        after = {row["id"]: {} for row in self.records}
        attach_ownership(before, self.data)
        self.data["relationships"] = [e for e in self.edges if e["parent"] != "atlassian"]
        attach_ownership(after, self.data)
        self.assertEqual(set(changes(before, after)), {"arc", "dia"})

    def test_company_artwork_has_a_profile_and_credit(self):
        from pathlib import Path
        files = list(Path("web/assets/companies").iterdir())
        credits = Path("web/ASSETS.md").read_text()
        self.assertGreaterEqual(len(files), 7)
        for path in files:
            self.assertIn(path.stem, self.data["entities"])
            self.assertIn(f"[{path.name}](https://", credits)
            self.assertTrue(path.read_bytes().startswith((b"\x89PNG", b"\0\0\1\0")))

    def test_separate_financial_and_control_evidence(self):
        orgs = self.data["entities"]
        self.assertEqual([e["kind"] for e in orgs["browser-company"]["milestones"]],
                         ["Announced terms", "Purchase accounting"])
        self.assertEqual(orgs["alphabet"]["milestones"][0]["date"], "2025-05")
        self.assertEqual(orgs["tor-project"]["milestones"][0]["date"], "2024")
        self.assertFalse(next(e for e in self.edges if e["child"] == "mullvad")["events"])
        for key, product in [("cloudflare","cloudflare-browser"), ("microsoft","playwright"),
                             ("mozilla-corporation","facebook-container"), ("google","chrome-for-testing")]:
            self.assertIn(product, orgs[key]["products"])

    def test_invalid_milestones_and_icons(self):
        apple = self.data["entities"]["apple"]
        event = apple["milestones"][0]
        for patch in [{"date":"2025-02-29"}, {"date":"2025-13"}, {"date":"2099"},
                      {"source":"javascript:alert(1)"}, {"note":""}]:
            apple["milestones"] = [dict(event, **patch)]
            self.invalid()
        apple["milestones"] = [event, event]
        self.invalid()
        apple["milestones"] = [event]
        apple["icon"] = "assets/companies/../app-192.png"
        self.invalid()
