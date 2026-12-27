"""Check the published 1.2.3 observations, not expectations for other releases."""

import json
from pathlib import Path
import unittest


class MadifySessionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        report = json.loads(Path("reports/madify-sessions.json").read_text())
        cls.sessions = report["sessions"]

    def test_live_windows_and_clean_exits(self):
        for case, session in self.sessions.items():
            with self.subTest(case=case):
                self.assertIn("/actions/runs/", session["job"])
                if case != "control":
                    self.assertEqual([(item["stage"], item["exit"]) for item in session["shutdowns"]],
                                     [("seed", 0), ("check", 0)])
                if case in ("control", "private", "normal"):
                    windows = [row for row in session["windows"] if row["stage"] == "seed"]
                    self.assertGreaterEqual(windows[-1]["seconds"], 600)
                    self.assertTrue(all(row["events"].get("/pulse", 0) > 0 for row in windows))

    def test_storage_markers(self):
        for mode in ("normal", "private", "ember"):
            with self.subTest(mode=mode):
                session = self.sessions["storage-" + mode]
                first, last = session["windows"][0], session["windows"][-1]
                self.assertIn("/state/seed/111", first["events"])
                self.assertIn("/state/durable/11", first["events"])
                normal = mode == "normal"
                self.assertIn("/state/check/" + ("110" if normal else "000"), last["events"])
                self.assertIn("/state/durable/" + ("11" if normal else "00"), last["events"])
                records = session["shutdowns"][0]["url_marker"]
                self.assertEqual(any(records.values()), normal)

    def test_translation_after_page_changes(self):
        phases = {row["phase"]: row["events"] for row in self.sessions["mutations"]["windows"]}
        host = "Madify/translate.googleapis.com"
        self.assertIn("/selected", phases["selection-only"])
        self.assertNotIn(host, phases["selection-only"])
        self.assertIn(host, phases["translate"])
        for phase in ("first-addition", "second-addition"):
            self.assertIn("/added", phases[phase])
        self.assertIn(host, phases["first-addition"])
        self.assertNotIn(host, phases["second-addition"])

    def test_same_origin_ember_overlap(self):
        phases = {row["phase"]: row["events"] for row in self.sessions["overlap"]["windows"]}
        self.assertIn("/state/seed/111", phases["seed-only"])
        self.assertIn("/state/check/110", phases["both"])
        self.assertIn("/state/later/110", phases["second-only"])
        self.assertIn("/watch-pulse", phases["second-only"])
        self.assertNotIn("/pulse", phases["second-only"])
        self.assertIn("/state/check/000", phases["third-ember"])
        self.assertIn("/state/check/000", phases["reopened"])

    def test_translation_requires_an_action_in_these_sessions(self):
        host = "Madify/translate.googleapis.com"
        for mode in ("normal", "private"):
            windows = self.sessions[mode]["windows"]
            matching = [row["phase"] for row in windows if host in row["events"]]
            self.assertEqual(matching, ["translation"])
            self.assertEqual(windows[0]["events"].get("Madify/api.github.com", 0), int(mode == "normal"))
            self.assertIn("WebView2/edge.microsoft.com", windows[1]["events"])
        self.assertFalse(any(host in row["events"] for row in self.sessions["control"]["windows"]))
