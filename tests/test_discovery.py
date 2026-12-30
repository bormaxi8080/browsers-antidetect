import json
import unittest

from scripts.discovery import crawlroute as cr, review


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.pages = {
            "robots.txt": "User-agent: *\nAllow: /",
            "": self.card("demo") + self.card("short"),
            "sitemap.xml": '<urlset xmlns="urn:test"><url><loc>https://crawlroute.com/tools/demo/</loc>'
                           '</url><url><loc>https://crawlroute.com/de/tools/demo/</loc></url></urlset>',
            "tools/demo/": '<main><a href="/go/demo">Go</a><a href="https://demo.org/doc">Doc</a>'
                           '<a href="https://demo.org/doc">Again</a><footer>'
                           '<a href="https://other.org/">Other</a></footer></main>',
        }
        self.row = dict(name="Demo", website="https://www.demo.org/about",
                        github="https://github.com/a/demo", details={})
        self.card_data = dict(id="demo", name="Demo", domain="demo.org")

    @staticmethod
    def card(key):
        return (f'<article class="tool-card" data-name="Demo" data-id="{key}" '
                'data-open="true" data-category="framework"><span class="tool-domain">'
                'demo.org</span><img src="/image"></article>')

    def collect(self):
        return cr.collect(self.pages.__getitem__, lambda _: None)["cards"]

    def test_index_only_and_detail(self):
        first, second = self.collect()
        self.assertEqual(first["references"], ["https://demo.org/doc"])
        self.assertNotIn("detail", second)
        self.assertTrue(first["open_source_claim"])

    def test_robots_and_delay(self):
        self.pages["robots.txt"] = "User-agent: *\nDisallow: /tools/\nCrawl-delay: 7"
        waits = []
        with self.assertRaisesRegex(ValueError, "Disallowed"):
            cr.collect(self.pages.__getitem__, waits.append)
        self.assertEqual(waits, [7, 7])

    def test_bad_inputs(self):
        for text in ("", self.card("../bad"), self.card("demo") * 2, self.card("other")):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.pages[""] = text
                self.collect()

    def test_matching_and_conflict(self):
        self.assertEqual(review.compare(self.card_data, {"demo": self.row})[0], "likely")
        other = dict(self.row, name="Other")
        status, ids, _ = review.compare(self.card_data, {"demo": self.row, "other": other})
        self.assertEqual((status, ids), ("review", ["demo", "other"]))

    def test_repository_identity_and_shared_host(self):
        card = dict(self.card_data, domain="github.com", id="different", name="Different")
        records = {"demo": dict(self.row, website=self.row["github"])}
        self.assertEqual(review.compare(card, records)[0], "candidate")
        card["references"] = ["https://github.com/A/Demo/blob/main/LICENSE"]
        self.assertEqual(review.compare(card, records)[0], "review")

    def test_service_vs_library(self):
        card = dict(self.card_data, id="scrapegraphai")
        self.assertEqual(review.compare(card, {"scrapegraphai": self.row})[0], "related")

    def test_snapshot_and_reports(self):
        snapshot = json.loads((review.DATA / "crawlroute.json").read_text())
        self.assertEqual(snapshot["source"], cr.BASE)
        self.assertTrue(snapshot["cards"])
        for card in snapshot["cards"]:
            if "detail" in card:
                self.assertEqual(card["detail"], cr.BASE + "tools/" + card["id"] + "/")
                self.assertTrue(card["references"])
                self.assertTrue(all(url.startswith("https://") and "/go/" not in url
                                    for url in card["references"]))
        for path, expected in review.outputs().items():
            self.assertEqual(path.read_text(), expected, path.name)

    def test_reviewed_scope_requires_same_identity(self):
        for key, (name, domain, target, url) in review.COVERED.items():
            card = dict(id=key, name=name, domain=domain)
            records = {target: dict(self.row, website=url)}
            self.assertEqual(review.compare(card, records)[:2], ("covered", [target]))
            self.assertNotEqual(review.compare(dict(card, domain="example.org"), records)[0], "covered")
