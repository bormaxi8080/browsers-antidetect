from datetime import date
from unittest import TestCase
from scripts import channels


class Channels(TestCase):
    def test_partial_failure_keeps_known_value_and_check_date(self):
        calls = []
        def fetch(url):
            calls.append(url)
            if url == channels.CHROME:
                raise OSError()
            return 200, {"LATEST_FIREFOX_VERSION": "12.5", "FIREFOX_ESR": "invalid"}
        previous = [{"id":"chrome-for-testing", "version":"10.0", "checked":"2026-01-02"}]
        chrome, firefox, esr = channels.refresh(previous, date(2026, 1, 4), fetch)
        self.assertEqual((chrome["version"], chrome["checked"], chrome["stale"]), ("10.0", "2026-01-02", True))
        self.assertEqual((firefox["version"], firefox["stale"]), ("12.5", False))
        self.assertEqual((esr["version"], esr["stale"]), (None, True))
        self.assertEqual(len(calls), 2)

    def test_future_fallback_and_nonversions_are_rejected(self):
        prior = [{"id":"firefox", "version":"17.2", "checked":"2030-01-01"}]
        rows = channels.refresh(prior, date(2026, 1, 4), lambda url: (500,None))
        self.assertTrue(all(r["version"] is None and r["stale"] for r in rows))
        self.assertFalse(channels.valid("<script>"))
        self.assertTrue(channels.valid("153.9.0esr"))
