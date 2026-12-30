"""Exercise review decisions locally using synthetic responses."""

from datetime import date
from unittest import TestCase
from unittest.mock import patch

from scripts import maintenance as review


def record():
    return {"github": "https://github.com/old/project", "license": "MIT", "status": "listed",
            "reviewed": "2025-01-01", "inventory": [], "article": "docs/index.md"}


class ReviewTests(TestCase):
    def test_source_recheck_covers_baseline_once(self):
        reports = review.ROOT / "reports"
        def urls(path):
            text = (reports / path).read_text()
            return sorted(cell.strip() for line in text.splitlines() if line.startswith("| ")
                          for cell in line.split("|") if cell.strip().startswith("https://"))
        baseline = urls("0.12.0/broken-links.md")
        self.assertEqual(len(set(baseline)), 45)
        self.assertEqual(urls("2026-12-29/source-recheck.md"), baseline)
        review_log = (reports / "2026-12-29/destinations.md").read_text()
        self.assertEqual(sorted(line.split("|")[1].strip() for line in review_log.splitlines()
                                if line.startswith("| https://")), baseline)

    def test_offline_by_default(self):
        with patch.object(review, "repository_reports", side_effect=AssertionError), \
                patch.object(review, "link_report", side_effect=AssertionError):
            reports = review.generate("offline")
        self.assertEqual(set(reports), {"missing-metadata", "research-coverage", "archived-projects", "outdated-sources"})

    def test_metadata_gaps_include_dedicated_pages_and_exclude_reference_entries(self):
        report = review.generate("offline")["missing-metadata"]
        self.assertIn("| gologin | Seek an explicit Python SDK license", report)
        self.assertIn("| maxthon | Confirm which terms", report)
        self.assertIn("| the-hound | Seek platform-specific", report)
        self.assertIn("| the-hound | Check release channels", report)
        self.assertNotIn("| gnu-icecat | Check documented profile storage", report)
        self.assertNotIn("| the-hound | Check documented profile storage", report)
        self.assertNotIn("| uc-browser | Check documented profile storage", report)
        self.assertIn("| lunascape | Seek platform-specific", report)
        self.assertNotIn("| web-platform-tests |", report)
        self.assertNotIn("| yandex-search |", report)

    def test_monthly_checks_links_without_repeating_release_feeds(self):
        with patch.object(review, "repository_reports", return_value={"test": "ok"}), \
                patch.object(review, "link_report", return_value="checked"), \
                patch.object(review, "release_report", side_effect=AssertionError):
            reports = review.generate("monthly")
        self.assertIn("test", reports)
        self.assertEqual("checked", reports["broken-links"].splitlines()[0])

    def test_weekly_avoids_full_link_sweep(self):
        with patch.object(review, "repository_reports", return_value={}), patch.object(
                review, "link_report", side_effect=AssertionError), patch.object(
                review, "release_report", return_value="checked"):
            self.assertEqual("checked", review.generate("weekly")["browser-releases"].splitlines()[0])

    def test_website_review_inputs(self):
        sources = review.citations()
        self.assertIn("https://www.w3.org/TR/prov-dm/", sources)
        self.assertTrue(all("#" not in url for url in sources))
        self.assertFalse(any(page.startswith("drafts/2026-12-15/") for paths in sources.values() for page in paths))

    def test_age_threshold(self):
        rows = {"item": record()}
        for day, expected in [(29, False), (30, True)]:
            reports = review.local_reports({"test": list(rows.values())}, rows, {}, date(2025, 6, day))
            self.assertEqual("item" in reports["outdated-sources"], expected)

    def test_rename_archive_and_license(self):
        def fetch(url):
            if url.endswith("/old/project"):
                return 301, "https://api.github.com/repositories/123"
            self.assertEqual(url, "https://api.github.com/repositories/123")
            return 200, {"full_name": "new/project", "archived": True, "license": {"spdx_id": "ISC"}}
        reports = review.repository_reports({"item": record()}, fetch)
        for name in ("renamed-projects", "archive-changes", "license-changes"):
            self.assertIn("item", reports[name])

    def test_redirect_is_restricted(self):
        seen = []

        def fetch(url):
            seen.append(url)
            return 301, "https://example.invalid/repositories/123"
        reports = review.repository_reports({"item": record()}, fetch)
        self.assertEqual(seen, ["https://api.github.com/repos/old/project"])
        self.assertIn("301", reports["repository-status"])

    def test_rate_limit_stops_later_requests(self):
        result = review.repository_reports({"one": record(), "two": record()}, lambda _: (429, None))
        self.assertIn("Skipped", result["repository-status"])
        self.assertIn("2 unresolved", result["repository-status"])

    def test_reports_keep_unknowns_separate(self):
        urls = {f"https://example.invalid/{n}": {"page.md"} for n in [200, 301, 403, 404, 405, 410]}
        with patch.object(review, "check_link", side_effect=lambda u: int(u.rsplit("/", 1)[1])), \
                patch.object(review.time, "sleep"):
            result = review.link_report(urls)
        self.assertIn("5 require attention", result)
        self.assertEqual(result.count("Possible removal"), 2)
        self.assertEqual(result.count("Inconclusive"), 2)
        self.assertEqual(result.count("Review redirect"), 1)

    def test_throttle_stops_requests_to_one_host(self):
        urls = ["https://www.rfc-editor.org/a", "https://www.rfc-editor.org/b", "https://www.rfc-editor.org/c"]
        with patch.object(review, "check_link", side_effect=[200, 429]) as request, \
                patch.object(review.time, "sleep") as wait:
            result = review.by_host(urls)
        self.assertEqual(request.call_count, 2)
        wait.assert_called_once_with(2.5)
        self.assertEqual(result[urls[-1]], "Host rate limited")

    def test_url_scope(self):
        for url in ("http://example.com", "https://user@example.com/x", "https://example.com/?secret=value",
                    "https://example.com:9000/", "https://example.com/#part"):
            with self.assertRaises(ValueError):
                review.public_url(url)
        self.assertEqual(review.check_link("https://127.0.0.1/page"), "Skipped address")
        with self.assertRaises(ValueError):
            review.read_json("https://example.org/repos/a/b")

    def test_incomplete_release_response(self):
        def fetch(url):
            if url == review.CHROME:
                raise TimeoutError
            return 200, {"LATEST_FIREFOX_VERSION": "129.0.1"}
        report = review.release_report(fetch)
        self.assertIn("129.0.1", report)
        self.assertIn("TimeoutError", report)
        self.assertIn("KeyError", report)
