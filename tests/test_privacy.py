import json
import unittest
from datetime import date

from scripts import portal, privacy


class PrivacyEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = portal.dataset()["records"]
        cls.rows = privacy.export(cls.records)

    def test_scope(self):
        self.assertEqual(set(privacy.TOPICS), {r["topic"] for r in self.rows})
        for topic, expected in (
            ("Notice", sum(bool(r["details"].get("advisory")) for r in self.records)),
            ("Account", sum(bool(p["account"]) for r in self.records for p in r["access"])),
            ("Provenance", sum(len(r.get("extensionPackages", {})) for r in self.records) + 1),
        ):
            self.assertEqual(sum(r["topic"] == topic for r in self.rows), expected)
        self.assertEqual({r["product"] for r in self.rows if r["title"] == "CVE-2024-23222"},
                         {"apple-safari"})
        self.assertTrue({"cosign", "slsa"} <= {r["id"] for r in self.records if r["icon"].get("src")})

    def test_dated_proof_and_lab_scope(self):
        self.assertEqual(len([r for r in self.rows if r["topic"] == "Signature" and r["sha256"]]), 15)
        wayback = next(r for r in self.rows if r["product"] == "wayback-machine"
                       and r["platform"] == "Firefox" and r["topic"] == "Signature")
        self.assertIn("expired chain", wayback["note"])
        self.assertEqual({r["product"] for r in self.rows if r["basis"] == "Lab observation"},
                         {"tampermonkey"})

    def test_invalid_review(self):
        row = json.loads((privacy.ROOT / "data/privacy.json").read_text())[0]
        for patch in ({"product":"missing"}, {"event":"2099-01-01"}, {"fix":None},
                      {"basis":"rumor"}, {"source":"javascript:void(0)"}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                privacy.attach([dict(id=row["product"], details={})], date(2026,12,30),
                               [row | patch], {"packages":{}})

    def test_signature_cannot_follow_another_build(self):
        audit = json.loads((privacy.ROOT / "reports/extension-signatures.json").read_text())
        for field in ("version", "sha256"):
            proof = audit["packages"]["tampermonkey"]["chrome"]
            record = dict(id="tampermonkey", details={}, extensionPackages={})
            package = next(r for r in self.records if r["id"] == "tampermonkey")["extensionPackages"]["Chrome"]
            record["extensionPackages"]["Chrome"] = package | {field:"changed"}
            with self.assertRaises(ValueError):
                privacy.attach([record], date(2026,12,30), [],
                               {"packages":{"tampermonkey":{"chrome":proof}}})
