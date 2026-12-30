import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from scripts.discovery import watch


class DiscoveryWatch(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.data = Path(work.name)
        self.urls = {
            "robots.txt": "User-agent: *\nAllow: /\nCrawl-delay: 3",
            "updates/": '<article id="new" data-news-product="demo"><a data-source-link '
                        'href="https://example.org/release">source</a></article>',
            "": '<article class="tool-card" data-id="demo" data-name="Demo" data-category="browser" '
                'data-open="true"><span class="tool-domain">example.org</span></article>',
            "sitemap.xml": '<urlset><url><loc>https://crawlroute.com/tools/demo/</loc>'
                           '<lastmod>2026-12-29</lastmod></url></urlset>',
            "tools/demo/": '<main><a href="https://example.org/docs/">Docs</a></main>'
        }
        self.calls = []
        self.delays = []
        (self.data / "updates.json").write_text(json.dumps({"entries": [
            dict(id="old", tool="demo", source="https://example.org/release", reportedDate=None)]}))
        (self.data / "crawlroute.json").write_text('{"cards":[]}')

    def get(self, path):
        self.calls.append(path)
        return self.urls[path]

    def scan(self, mode, state=None):
        return watch.scan(mode, state or {}, self.get, self.delays.append, self.data)

    def test_daily_scope_and_unreviewed_diffs(self):
        report, state = self.scan("daily")
        self.assertEqual(self.calls, ["robots.txt", "updates/"])
        self.assertEqual(self.delays, [3])
        self.assertEqual(report["updates"], dict(added=["new"], missing=["old"], changed=[]))
        self.assertNotIn("example.org", json.dumps([report, state]))
        self.urls["updates/"] = self.urls["updates/"].replace("/release", "/v2")
        self.assertEqual(self.scan("daily", state)[0]["sinceLastFeed"]["changed"], ["new"])

    def test_cache_invalidation_and_monthly_bypass(self):
        report, state = self.scan("weekly")
        self.assertEqual(report["references"]["added"], ["demo"])
        self.assertEqual(report["directory"]["added"], ["demo"])
        self.assertEqual(report["sitemap"]["added"], ["demo"])
        self.assertEqual(self.delays, [3] * 4)
        _, state = self.scan("daily", state)
        self.calls.clear()
        self.assertEqual(self.scan("weekly", state)[0]["reusedPages"], 1)
        self.assertNotIn("tools/demo/", self.calls)
        self.urls["tools/demo/"] = self.urls["tools/demo/"].replace("docs", "doc")
        report, _ = self.scan("monthly", state)
        self.assertEqual(report["sinceLastSurvey"]["changed"], ["demo"])
        self.urls["sitemap.xml"] = self.urls["sitemap.xml"].replace("29", "30")
        self.assertEqual(self.scan("weekly", state)[0]["readPages"], 1)
        self.urls["sitemap.xml"] = self.urls["sitemap.xml"].replace("<lastmod>2026-12-30</lastmod>", "")
        self.assertEqual(self.scan("weekly", state)[0]["readPages"], 1)

    def test_robots_and_path_restrictions(self):
        self.urls["robots.txt"] = "User-agent: *\nDisallow: /updates/"
        with self.assertRaisesRegex(ValueError, "Disallowed"):
            self.scan("daily")
        self.assertEqual(self.calls, ["robots.txt"])
        for path in ("//example.org", "tools/../", "demo.mp4"):
            with self.assertRaises(ValueError):
                watch.fetch(path)

    def test_reject_incomplete_or_duplicate_data(self):
        for body in ("", self.urls["updates/"] * 2, self.urls["updates/"][:-10]):
            self.urls["updates/"] = body
            with self.assertRaises(ValueError):
                self.scan("daily")

    def test_backoff_retains_snapshot_and_suppresses_requests(self):
        path = self.data / "state.json"
        path.write_text('{"updates":{"old":"digest"}}')
        output = self.data / "diff.json"
        error = HTTPError(watch.BASE, 429, "busy", {"Retry-After": "7200"}, None)
        with patch.object(watch, "scan", side_effect=error) as scan, patch.object(watch.time, "time", return_value=100):
            with self.assertRaises(HTTPError):
                watch.run("daily", self.data, output, 100)
            watch.run("daily", self.data, output, 200)
            scan.assert_called_once()
        self.assertEqual(json.loads(path.read_text()), {"updates": {"old": "digest"}, "retry": 7300})
        self.assertFalse(output.exists())
        self.assertEqual(watch.retry_at("Thu, 01 Jan 1970 02:00:00 GMT", 0), 7200)
        self.assertEqual(watch.retry_at(None, 0), 3600)

    def test_workflow_scope(self):
        import yaml
        path = watch.DATA.parents[1] / ".github/workflows/discovery.yml"
        workflow = yaml.safe_load(path.read_text())
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        job = workflow["jobs"]["review"]
        self.assertIn("visibility == 'public'", job["if"])
        self.assertEqual(job["runs-on"], "ubuntu-latest")
        self.assertFalse(job["steps"][0]["with"]["persist-credentials"])
        self.assertEqual(job["steps"][-1]["with"]["retention-days"], 7)
        schedules = workflow.get("on", workflow.get(True))["schedule"]
        mode = next(step["env"]["MODE"] for step in job["steps"] if "env" in step)
        self.assertEqual(len(schedules), 3)
        for trigger in schedules[1:]:
            self.assertIn(trigger["cron"], mode)
        for step in job["steps"]:
            if "uses" in step:
                self.assertRegex(step["uses"], r"^actions/[a-z/-]+@[0-9a-f]{40}$")
