"""Refresh public version strings only. Never fetch installers or execute feed data."""
from datetime import date, datetime, timezone
from http.client import HTTPException
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen

from scripts.maintenance import CHROME, FIREFOX, read_json

SNAPSHOT = Path(__file__).resolve().parents[1] / "data/channels.json"
PUBLIC = "https://browsers.osintech.dev/downloads/releases.json"
FEEDS = {
    "chrome-for-testing": ("Chrome for Testing · Stable", CHROME, ("channels", "Stable", "version")),
    "firefox": ("Firefox · Release", FIREFOX, ("LATEST_FIREFOX_VERSION",)),
    "firefox-esr": ("Firefox · ESR", FIREFOX, ("FIREFOX_ESR",)),
}
ERRORS = (OSError, HTTPException, ValueError, TypeError, KeyError, AttributeError)


def valid(value):
    return isinstance(value, str) and bool(re.fullmatch(r"\d{1,6}(?:\.\d{1,6}){1,4}(?:esr)?", value))


def refresh(previous, day, fetch=read_json):
    results, cache = [], {}
    for key, (label, url, path) in FEEDS.items():
        row = dict(id=key, label=label, source=url, version=None, checked=None, stale=True)
        for old in previous:
            if not isinstance(old, dict) or old.get("id") != key or not valid(old.get("version")):
                continue
            try:
                checked = date.fromisoformat(old["checked"])
            except ERRORS:
                continue
            if checked <= day and checked.isoformat() >= (row["checked"] or ""):
                row.update(checked=checked.isoformat(), version=old["version"])
        try:
            if url not in cache:
                cache[url] = (None, None)
                cache[url] = fetch(url)
            status, value = cache[url]
            if status == 200:
                for part in path:
                    value = value[part]
                if valid(value):
                    row.update(version=value, checked=day.isoformat(), stale=False)
        except ERRORS:
            pass
        results.append(row)
    return results


def main():
    previous = json.loads(SNAPSHOT.read_text()) if SNAPSHOT.exists() else []
    if "--published" in sys.argv:
        try:
            with urlopen(PUBLIC, timeout=8) as response:
                live = json.loads(response.read(32000))
            if isinstance(live, list):
                previous.extend(live)
        except ERRORS:
            print("Using the committed fallback")
    result = refresh(previous, datetime.now(timezone.utc).date())
    SNAPSHOT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print("Updated", sum(not item["stale"] for item in result), "of", len(result), "channels")


if __name__ == "__main__":
    main()
