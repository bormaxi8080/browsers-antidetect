"""Offline package evidence and host separation."""
import copy
import unittest
from scripts import portal


class PackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in portal.dataset()["records"] if "extensionPackages" in r}

    def test_scope_and_artwork(self):
        self.assertGreaterEqual(len(self.rows), 40)
        self.assertGreaterEqual(sum(len(r["extensionPackages"]) == 2 for r in self.rows.values()), 22)
        self.assertNotIn("adobe-flash-player", self.rows)
        self.assertNotIn("awesome-browser-extensions-for-osint", self.rows)
        for r in self.rows.values():
            if r["reviewed"] == "2026-12-30":
                self.assertIn("src", r["icon"])
        self.assertEqual(self.rows["zeeschuimer"]["extensionPackages"]["Firefox"]["distribution"], "GitHub")

    def test_host_differences(self):
        pair = self.rows["single-file"]["extensionPackages"]
        self.assertEqual((pair["Chrome"]["manifest"], pair["Firefox"]["manifest"]), (3, 2))
        self.assertIn("identity", pair["Chrome"]["optional"])
        self.assertIn("identity", pair["Firefox"]["required"])
        self.assertIn("<all_urls>", pair["Firefox"]["requiredHosts"])

    def test_reject_invalid_evidence(self):
        row = self.rows["single-file"]
        for field, value in [("identifier", "bad"), ("policy", "javascript:alert(1)"),
                             ("manifest", 4), ("sha256", "xx"), ("optional", ["<all_urls>"])]:
            pair = copy.deepcopy(row["extensionPackages"])
            pair["Chrome"][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                portal.attach_packages([dict(row)], {row["id"]: pair})
