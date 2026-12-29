"""Refresh public version strings only. Never fetch installers or execute feed data."""
from datetime import date, datetime, timezone
from http.client import HTTPException
import json
from email.utils import format_datetime
from xml.etree import ElementTree as ET
from pathlib import Path
import re
import sys
from urllib.request import urlopen

from scripts.maintenance import CHROME, FIREFOX, AGENT
from urllib.request import Request

SNAPSHOT = Path(__file__).resolve().parents[1] / "data/channels.json"
PUBLIC = "https://browsers.osintech.dev/downloads/releases.json"
EDGE = "https://edgeupdates.microsoft.com/api/products?view=enterprise"
BRAVE = "https://api.github.com/repos/brave/brave-browser/releases/latest"
WIN64 = "https://versionhistory.googleapis.com/v1/chrome/platforms/win64/channels/stable/versions/all/releases?pageSize=5"
TOR = "https://aus1.torproject.org/torbrowser/update_3/release/download-"
FEEDS = {
    "chrome-for-testing": ("Chrome for Testing · Stable", CHROME, ("channels", "Stable", "version")),
    "firefox": ("Firefox · Release", FIREFOX, ("LATEST_FIREFOX_VERSION",)),
    "firefox-esr": ("Firefox · ESR", FIREFOX, ("FIREFOX_ESR",)),
    "firefox-beta": ("Firefox · Beta", FIREFOX, ("LATEST_FIREFOX_RELEASED_DEVEL_VERSION",)),
    "firefox-developer": ("Firefox · Developer Edition", FIREFOX, ("FIREFOX_DEVEDITION",)),
    "firefox-nightly": ("Firefox · Nightly", FIREFOX, ("FIREFOX_NIGHTLY",)),
    **{"testing-" + ch.lower(): ("Chrome for Testing · " + ch, CHROME, ("channels", ch, "version"))
       for ch in ("Beta", "Dev", "Canary")},
    "chrome-win64": ("Chrome · Stable · Windows x64", WIN64, ()),
    **{"edge-" + ch.lower(): ("Edge · " + ch + " · Windows x64", EDGE, (ch,))
       for ch in ("Stable", "Beta", "Dev")},
    "brave": ("Brave · Latest GitHub release", BRAVE, ()),
    "tor-linux": ("Tor Browser · Linux x64", TOR + "linux-x86_64.json", ("version",)),
    "tor-windows": ("Tor Browser · Windows x64", TOR + "windows-x86_64.json", ("version",)),
}
ERRORS = (OSError, HTTPException, ValueError, TypeError, KeyError, AttributeError)


def valid(value):
    return isinstance(value, str) and bool(re.fullmatch(r"\d{1,6}(?:\.\d{1,6}){1,4}(?:esr|[ab]\d{1,4})?", value))


def read_feed(url):
    if url not in {entry[1] for entry in FEEDS.values()}:
        raise ValueError("Unknown feed")
    with urlopen(Request(url, headers={"User-Agent": AGENT}), timeout=12) as response:
        return response.status, json.loads(response.read(2_000_000))


def parse(url, payload, path):
    if url == EDGE:
        rows = [r for product in payload if product["Product"] == path[0] for r in product["Releases"]
                if r["Platform"] == "Windows" and r["Architecture"] == "x64"]
        latest = max(rows, key=lambda r: datetime.fromisoformat(r["PublishedTime"]))
        return latest["ProductVersion"], {"published": latest["PublishedTime"][:10]}
    if url == WIN64:
        active = [r for r in payload["releases"] if not r["serving"].get("endTime")
                  and 0 < r["fraction"] <= 1]
        latest = max(active, key=lambda r: datetime.fromisoformat(r["serving"]["startTime"]))
        return latest["version"], {"servingSince": latest["serving"]["startTime"][:10],
                                   "fraction": latest["fraction"]}
    if url == BRAVE:
        if payload["draft"] or payload["prerelease"]:
            raise ValueError("Unpublished release")
        return payload["tag_name"].removeprefix("v"), {"published": payload["published_at"][:10]}
    for part in path:
        payload = payload[part]
    return payload, {}


def refresh(previous, day, fetch=read_feed):
    results, cache = [], {}
    for key, (label, url, path) in FEEDS.items():
        row = dict(id=key, label=label, source=url, version=None, checked=None, stale=True)
        history = set()
        for old in previous:
            if not isinstance(old, dict) or old.get("id") != key or not valid(old.get("version")):
                continue
            try:
                checked = date.fromisoformat(old["checked"])
            except ERRORS:
                continue
            if checked <= day and checked.isoformat() >= (row["checked"] or ""):
                row.update(checked=checked.isoformat(), version=old["version"])
            if isinstance(old.get("history"), list):
                for entry in old["history"]:
                    try:
                        if valid(entry["version"]) and date.fromisoformat(entry["seen"]) <= day:
                            history.add((date.fromisoformat(entry["seen"]).isoformat(), entry["version"]))
                    except ERRORS:
                        continue
            elif checked <= day:
                history.add((checked.isoformat(), old["version"]))
        try:
            if url not in cache:
                cache[url] = (None, None)
                cache[url] = fetch(url)
            status, value = cache[url]
            if status == 200:
                value, extra = parse(url, value, path)
                if valid(value):
                    row.update(version=value, checked=day.isoformat(), stale=False, **extra)
        except ERRORS:
            pass
        if row["version"] and not any(v == row["version"] for _, v in history):
            history.add((row["checked"], row["version"]))
        first = {v: d for d, v in sorted(history, reverse=True)}
        ordered = sorted(first.items(), key=lambda pair: (pair[1], pair[0]), reverse=True)
        row["history"] = [dict(seen=d, version=v) for v,d in ordered[:30]]
        results.append(row)
    return results


def syndicate(rows, downloads):
    """Emit one item per observed channel and version, with stable identities."""
    site = "https://browsers.osintech.dev/#ecosystem?view=releases"
    title = "Browsers & Antidetect · Channel observations"
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    atom = ET.Element("feed", xmlns="http://www.w3.org/2005/Atom")
    for root in (channel, atom):
        ET.SubElement(root, "title").text = title
    ET.SubElement(channel, "link").text = site
    ET.SubElement(channel, "description").text = "Dates indicate first observation in this tracker."
    ET.SubElement(atom, "id").text = site
    ET.SubElement(ET.SubElement(atom, "author"), "name").text = "Browsers & Antidetect"
    ET.SubElement(atom, "link", href="https://browsers.osintech.dev/downloads/releases.atom", rel="self")
    events = [(entry["seen"], r["id"], entry["version"], r) for r in rows for entry in r["history"]]
    latest = max((e[0] for e in events), default="1970-01-01")
    ET.SubElement(atom, "updated").text = latest + "T00:00:00Z"
    for day, key, version, row in sorted(events, reverse=True):
        item = ET.SubElement(channel, "item")
        entry = ET.SubElement(atom, "entry")
        identity = f"tag:browsers.osintech.dev,2026:{key}/{version}"
        for node in (item, entry):
            ET.SubElement(node, "title").text = row["label"] + " · " + version
        ET.SubElement(item, "link").text = row["source"]
        ET.SubElement(item, "guid", isPermaLink="false").text = identity
        ET.SubElement(item, "pubDate").text = format_datetime(datetime.fromisoformat(day + "T00:00:00+00:00"), usegmt=True)
        ET.SubElement(entry, "link", href=row["source"])
        ET.SubElement(entry, "id").text = identity
        ET.SubElement(entry, "updated").text = day + "T00:00:00Z"
        ET.SubElement(entry, "summary").text = "Observed on " + day + " UTC."
    for suffix, root in (("rss", rss), ("atom", atom)):
        ET.ElementTree(root).write(downloads / ("releases." + suffix), encoding="utf-8", xml_declaration=True)


def main():
    previous = json.loads(SNAPSHOT.read_text()) if SNAPSHOT.exists() else []
    if "--published" in sys.argv:
        try:
            with urlopen(PUBLIC, timeout=8) as response:
                live = json.loads(response.read(250000))
            if isinstance(live, list):
                previous.extend(live)
        except ERRORS:
            print("Using the committed fallback")
    result = refresh(previous, datetime.now(timezone.utc).date())
    SNAPSHOT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print("Updated", sum(not item["stale"] for item in result), "of", len(result), "channels")


if __name__ == "__main__":
    main()
