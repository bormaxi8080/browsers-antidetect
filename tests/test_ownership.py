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
