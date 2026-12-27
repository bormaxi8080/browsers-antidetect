"""Regression checks for the Madify 1.2.3 disposable profile audit."""

import json
from pathlib import Path
import tempfile
import unittest

from reports.madify_residue import scan


class ProfileScanTests(unittest.TestCase):
    def test_split_marker_and_unicode_are_found_without_logging_values(self):
        tags = {"url": "a9c77c18d91b406d8574e129", "title": "71f2cd1310ee4fdb9f47d3b0"}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / tags["url"]).write_bytes(b"." * (1024 * 1024 - 5) + tags["url"].encode())
            (root / "utf16").write_bytes(tags["title"].encode("utf-16le"))
            (root / "negative").write_text("fixture")
            result = scan(root, tags)
        self.assertEqual(result["files"], 3)
        self.assertEqual(result["unreadable"], 0)
        self.assertEqual(result["matches"], {"<marker>": ["url"], "utf16": ["title"]})
        for value in tags.values():
            self.assertNotIn(value, json.dumps(result))

    def test_empty_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = scan(Path(tmp), {"url": "test"})
        self.assertEqual(result, dict(files=0, bytes=0, matches={}, unreadable=0))

class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sessions = json.loads(Path("reports/madify-residue.json").read_text())["sessions"]

    def test_restarts_and_disk_controls(self):
        for mode in ("normal", "private", "ember"):
            for case in ("close", "host", "tree"):
                with self.subTest(mode=mode, case=case):
                    rows = {(r["stage"], r["step"]): r for r in self.sessions[mode]["data"]
                            if r["case"] == case}
                    self.assertIn("/bits/11111", rows["seed", "loaded"]["events"])
                    bits = "00000"
                    if mode == "normal":
                        bits = "01011" if case == "tree" else "11011"
                    self.assertIn("/bits/" + bits, rows["check", "loaded"]["events"])
                    for stage in ("seed", "check"):
                        disk = rows[stage, "disk"]
                        self.assertGreater(disk["files"], 0)
                        self.assertEqual(disk["unreadable"], 0)
                        self.assertEqual(disk["exit"] == 0, stage == "check" or case == "close")
                        if mode != "normal":
                            self.assertFalse(disk["matches"])
                        elif stage == "seed":
                            for path in ("riwayat.json", "sesi.json", "mesin/EBWebView/Default/History"):
                                self.assertEqual(set(disk["matches"][path]), {"title", "url"})
                            self.assertIn(["session"], disk["matches"].values())

    def test_reload_is_separate_from_readback(self):
        events = {r["mode"]: r["events"] for r in self.sessions["restore"]["data"]
                  if r["stage"] == "check" and r["step"] == "loaded"}
        for mode in ("normal", "private", "ember"):
            self.assertEqual(events[mode].get("/seed-request", 0), int(mode == "normal"))

    def test_ember_overlap_controls(self):
        events = {r["step"]: r["events"] for r in self.sessions["overlap"]["data"]
                  if "events" in r and r["stage"] == "seed"}
        for step, request in (("loaded", "/bits/11111"), ("normal-tab", "/bits/00000"),
                              ("both-ember", "/bits/11011"), ("second-only", "/later/11011"),
                              ("new-ember", "/bits/00000")):
            self.assertIn(request, events[step])
