"""Publication dates, platform histories and RFC 5545 interchange."""
import unittest
from scripts import release_calendar as cal, channels


class CalendarTests(unittest.TestCase):
    def test_ics_utc_stamp_exclusive_end_utf8_and_escaping(self):
        item = dict(id="test-1", date="2024-02-29", verified="2024-03-01",
                    url="https://example.org/notes", title="π" * 90,
                    description="A,B;C\\D\r\nBEGIN:VALARM")
        payload = cal.ical([item])
        for line in payload.split(b"\r\n"):
            self.assertLessEqual(len(line), 75)
            line.decode()
        raw = payload.decode().replace("\r\n ", "")
        self.assertIn("DTEND;VALUE=DATE:20240301\r\n", raw)
        self.assertIn("DTSTAMP:20240301T000000Z", raw)
        self.assertIn("SUMMARY:" + item["title"], raw)
        self.assertIn(r"DESCRIPTION:A\,B\;C\\D\nBEGIN:VALARM", raw)
        self.assertTrue(raw.endswith("END:VCALENDAR\r\n"))
        with self.assertRaises(ValueError):
            cal.ical([dict(item,url="https://example.org/\nEND:VEVENT")])

    def test_archive_preserves_first_seen_and_publications(self):
        row = dict(id="edge-dev", product="microsoft-edge", label="Dev", version="1.0",
                   source="https://example.org/", checked="2026-01-03", published="2026-01-01",
                   history=[dict(version="1.0",seen="2026-01-02")], stale=False)
        later = dict(row, history=[dict(version="1.0",seen="2026-01-03")])
        result = cal.build([], [dict(basis="month")], [[row],[later]])
        self.assertEqual(len(result["publications"]), 1)
        self.assertEqual(result["publications"][0]["date"], "2026-01-01")
        self.assertEqual(result["observations"][0]["seen"], "2026-01-02")
        for patch in [dict(stale=True),dict(published=None,servingSince="2026-01-01"),
                      dict(published=None,entryUpdated="2026-01-02")]:
            self.assertFalse(cal.build([],[],[[dict(row,**patch)]])["publications"])

    def test_platform_types(self):
        for key in channels.FEEDS:
            self.assertTrue(all(cal.dimensions(key)))
        self.assertEqual(cal.dimensions("chrome-win64-canary"), ("Canary","Windows x64"))
        self.assertEqual(cal.dimensions("edge-dev-linux"), ("Dev","Linux x64"))
        self.assertEqual(cal.dimensions("testing-dev"), ("Dev","Testing builds"))
        self.assertEqual(cal.dimensions("firefox-esr")[0], "ESR")

    def test_publication_survives_new_versions_and_feed_failure(self):
        from datetime import date

        def sample(version, day):
            def fetch(url):
                if url != channels.BRAVE:
                    return 503, None
                return 200, dict(tag_name="v"+version, draft=False, prerelease=False, published_at=day)
            return fetch

        first = channels.refresh([],date(2026,1,2),sample("1.0","2026-01-01"))
        second = channels.refresh(first,date(2026,1,4),sample("1.1","2026-01-03"))
        failed = channels.refresh(second,date(2026,1,5),lambda url: (503,None))
        days = cal.build([],[],[failed])["publications"]
        self.assertEqual([e["date"] for e in days], ["2026-01-01","2026-01-03"])
