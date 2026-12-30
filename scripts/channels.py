"""Refresh public version strings only. Never fetch installers or execute feed data."""
from datetime import date, datetime, timezone
from http.client import HTTPException
import json
from email.utils import format_datetime, parsedate_to_datetime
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
OPERA = "https://blogs.opera.com/desktop/feed/"
VIVALDI = "https://vivaldi.com/blog/desktop/feed/"
ANDROID = {
    "https://github.com/fork-maintainers/iceraven-browser/releases.atom": ("iceraven", "Iceraven", "iceraven-"),
    "https://github.com/anthonycr/Lightning-Browser/releases.atom": ("lightning-browser", "Lightning Browser", "v"),
}
SAFARI = "https://developer.apple.com/tutorials/data/documentation/safari-release-notes.json"
PREVIEW = SAFARI.replace("safari-release", "safari-technology-preview-release")
GTK = "https://webkitgtk.org/atom.xml"
MAC = "https://update.vivaldi.com/update/1.0/mac/appcast.xml"
DEB = "https://repo.vivaldi.com/stable/deb/dists/stable/main/binary-"
SNAPS = "https://storage.googleapis.com/chromium-browser-snapshots/"
TARGETS = {"Linux_x64": "Linux x64", "Win_x64": "Windows x64", "Mac": "Mac Intel", "Mac_Arm": "Mac ARM"}
XML = {OPERA, VIVALDI, GTK, MAC, *ANDROID}
PLATFORMS = {"mac": "macOS x64", "mac_arm64": "macOS ARM64", "linux": "Linux", "android": "Android"}
EDGE_TARGETS = {"win-arm64": ("Windows", "arm64"), "mac": ("MacOS", "universal"),
                "linux": ("Linux", "x64")}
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
    **{f"chrome-win64-{ch}": (f"Chrome · {ch.title()} · Windows x64",
                              WIN64.replace("/stable/", f"/{ch}/"), ())
       for ch in ("beta", "dev", "canary")},
    **{f"edge-{ch.lower()}-{target}": (f"Edge · {ch} · {platform} {arch}", EDGE, (ch, platform, arch))
       for target, (platform, arch) in EDGE_TARGETS.items() for ch in ("Stable", "Beta", "Dev")},
    "brave": ("Brave · Latest GitHub release", BRAVE, ()),
    **{"chrome-" + platform.replace("_", "-"): ("Chrome · Stable · " + label, WIN64.replace("win64", platform), ())
       for platform, label in PLATFORMS.items()},
    **{key: (name + " · Android · GitHub tag", url, (prefix,))
       for url, (key, name, prefix) in ANDROID.items()},
    **{"opera-" + ch: ("Opera · Desktop · " + ch.title() + " posts", OPERA, (ch,))
       for ch in ("stable", "developer")},
    "vivaldi-snapshot": ("Vivaldi · Desktop Snapshot posts", VIVALDI, ()),
    **{"chromium-" + name.lower().replace("_", "-"): ("Chromium · Snapshot revision · " + label,
       SNAPS + name + "/LAST_CHANGE", ()) for name, label in TARGETS.items()},
    "safari": ("Safari · Release notes", SAFARI, ()),
    "safari-preview": ("Safari Technology Preview · macOS · Release number", PREVIEW, ()),
    "webkit-gtk": ("WebKitGTK · Port release", GTK, ()),
    "vivaldi-mac": ("Vivaldi · Stable · macOS", MAC, ()),
    **{"vivaldi-" + arch: ("Vivaldi · Stable · Debian " + arch, DEB + arch + "/Packages", (arch,))
       for arch in ("amd64", "arm64")},
    "tor-linux": ("Tor Browser · Linux x64", TOR + "linux-x86_64.json", ("version",)),
    "tor-windows": ("Tor Browser · Windows x64", TOR + "windows-x86_64.json", ("version",)),
}
ERRORS = (ET.ParseError, OverflowError, IndexError, OSError, HTTPException, ValueError, TypeError, KeyError, AttributeError)


def valid(value):
    return isinstance(value, str) and bool(re.fullmatch(r"\d{1,6}(?:\.\d{1,6}){1,4}(?:esr|[ab]\d{1,4})?", value))


def read_feed(url):
    if url not in {entry[1] for entry in FEEDS.values()}:
        raise ValueError("Unknown feed")
    with urlopen(Request(url, headers={"User-Agent": AGENT}), timeout=12) as response:
        raw = response.read(2_000_000)
        if url.startswith((DEB, SNAPS)):
            return response.status, raw.decode("utf-8").strip()
        return response.status, ET.fromstring(raw) if url in XML else json.loads(raw)


def announcement(url, payload, path):
    """Accept only publisher links and explicit version markers in feed order."""
    if url in ANDROID:
        base = url.removesuffix(".atom") + "/tag/" + path[0]
        for entry in payload.findall("{http://www.w3.org/2005/Atom}entry"):
            link = entry.find("{*}link[@rel='alternate']")
            href = link.get("href", "") if link is not None else ""
            version = href.removeprefix(base)
            if href.startswith(base) and re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version) and valid(version):
                updated = datetime.fromisoformat(entry.findtext("{*}updated", ""))
                return version, {"entryUpdated": updated.date().isoformat(), "releaseUrl": href}
    else:
        pattern = (r"Opera ([0-9]+(?:\.[0-9]+){3}) " + path[0] + " update" if url == OPERA
                   else r".*Desktop Snapshot ([0-9]+\.[0-9]+)")
        for item in payload.findall("channel/item"):
            match = re.fullmatch(pattern, item.findtext("title", ""), re.I)
            href = item.findtext("link", "")
            if match and href.startswith(url.removesuffix("feed/")):
                stamp = parsedate_to_datetime(item.findtext("pubDate", ""))
                return match[1], {"published": stamp.astimezone(timezone.utc).date().isoformat(),
                                  "releaseUrl": href}
    raise ValueError("No matching release announcement")


def apple_notes(url, payload):
    preview = url == PREVIEW
    for section in payload["topicSections"]:
        for ref in section["identifiers"]:
            item = payload["references"][ref]
            match = re.fullmatch(r"Safari Technology Preview ([0-9]+) Release Notes" if preview
                                 else r"Safari ([0-9]+(?:\.[0-9]+){1,2}) Release Notes", item["title"])
            if not match:
                continue
            version = match[1]
            path = ("/documentation/safari-technology-preview-release-notes/stp-release-" + version if preview
                    else "/documentation/safari-release-notes/safari-" + version.replace(".", "_") + "-release-notes")
            if item["url"] != path:
                raise ValueError("Unexpected Apple release URL")
            extra = {"releaseUrl": "https://developer.apple.com" + path}
            if not preview:
                stamp = re.match(r"Released ([A-Za-z]+ [0-9]+, [0-9]{4})", item["abstract"][0]["text"])
                if not stamp:
                    raise ValueError("Missing Safari release date")
                extra["published"] = datetime.strptime(stamp[1], "%B %d, %Y").date().isoformat()
            return version, extra
    raise ValueError("No qualifying Apple notes")


def product(key):
    if key in ("safari", "safari-preview"):
        return "apple-safari" if key == "safari" else "safari-technology-preview"
    if key in ("chrome-for-testing", "firefox-developer"):
        return "chrome-for-testing" if key == "chrome-for-testing" else "firefox-developer-edition"
    return {"chrome": "google-chrome", "testing": "chrome-for-testing", "firefox": "mozilla-firefox",
            "tor": "tor-browser", "edge": "microsoft-edge", "lightning": "lightning-browser"}.get(
                key.split("-")[0], key.split("-")[0])


def parse(url, payload, path):
    if url.startswith(SNAPS):
        return payload, {}
    if url in (SAFARI, PREVIEW):
        return apple_notes(url, payload)
    if url == GTK:
        for entry in payload.findall("{http://www.w3.org/2005/Atom}entry"):
            match = re.fullmatch(r"WebKitGTK ([0-9]+\.[0-9]+\.[0-9]+) released!", entry.findtext("{*}title", ""))
            if match:
                href = entry.find("{*}link").get("href", "")
                if not href.startswith("https://webkitgtk.org/") or match[1] not in href:
                    raise ValueError("Unexpected WebKitGTK link")
                return match[1], {"entryUpdated": datetime.fromisoformat(entry.findtext("{*}updated")).date().isoformat(),
                                  "releaseUrl": href}
        raise ValueError("Missing WebKitGTK release")
    if url == MAC:
        item = payload.find("channel/item")
        version = item.findtext("{*}version", "")
        notes = item.findtext("{*}releaseNotesLink", "")
        if (not re.fullmatch(r"[0-9]+(?:\.[0-9]+){3}", version)
                or not item.find("enclosure").get("url", "").startswith("https://downloads.vivaldi.com/stable-auto/")
                or notes != "https://update.vivaldi.com/update/1.0/relnotes/" + version + ".html"):
            raise ValueError("Unexpected Vivaldi Stable metadata")
        return version, {"releaseUrl": notes, "published": parsedate_to_datetime(item.findtext("pubDate")).date().isoformat()}
    if url.startswith(DEB):
        for stanza in payload.split("\n\n"):
            fields = dict(line.split(": ", 1) for line in stanza.splitlines() if ": " in line and not line.startswith(" "))
            if fields.get("Package") == "vivaldi-stable" and fields.get("Architecture") == path[0]:
                match = re.fullmatch(r"([0-9]+(?:\.[0-9]+){3})-([0-9]+)", fields["Version"])
                if match:
                    return match[1], {"packageRevision": match[2]}
        raise ValueError("No matching stable package")
    if url in XML:
        return announcement(url, payload, path)
    if url == EDGE:
        platform, arch = path[1:] if len(path) == 3 else ("Windows", "x64")
        rows = [r for product in payload if product["Product"] == path[0] for r in product["Releases"]
                if r["Platform"] == platform and r["Architecture"] == arch]
        latest = max(rows, key=lambda r: datetime.fromisoformat(r["PublishedTime"]))
        return latest["ProductVersion"], {"published": latest["PublishedTime"][:10]}
    if url.startswith("https://versionhistory.googleapis.com/"):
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


def valid_for(key, version):
    if key.startswith("chromium-") or key == "safari-preview":
        pattern = r"[1-9][0-9]{5,9}" if key.startswith("chromium-") else r"[1-9][0-9]{0,4}"
        return isinstance(version, str) and bool(re.fullmatch(pattern, version))
    return valid(version)


def refresh(previous, day, fetch=read_feed):
    results, cache = [], {}
    for key, (label, url, path) in FEEDS.items():
        row = dict(id=key, product=product(key), label=label, source=url, version=None, checked=None, stale=True)
        history, publications = set(), {}

        def remember(entry):
            try:
                version = entry["version"]
                published = date.fromisoformat(entry["published"])
                verified = date.fromisoformat(entry["checked"])
                if valid_for(key, version) and published <= verified <= day:
                    publications[version] = dict(published=published.isoformat(), checked=verified.isoformat())
            except ERRORS:
                pass

        for old in previous:
            if not isinstance(old, dict) or old.get("id") != key or not valid_for(key, old.get("version")):
                continue
            try:
                checked = date.fromisoformat(old["checked"])
            except ERRORS:
                continue
            if checked <= day and checked.isoformat() >= (row["checked"] or ""):
                row.update(checked=checked.isoformat(), version=old["version"])
            if not old.get("stale"):
                remember(old)
            if isinstance(old.get("history"), list):
                for entry in old["history"]:
                    try:
                        if valid_for(key, entry["version"]) and date.fromisoformat(entry["seen"]) <= day:
                            remember(entry)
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
                if valid_for(key, value) and all(date.fromisoformat(extra[k]) <= day for k in ("published", "entryUpdated", "servingSince") if k in extra):
                    row.update(version=value, checked=day.isoformat(), stale=False, **extra)
        except ERRORS:
            pass
        if row["version"] and not any(v == row["version"] for _, v in history):
            history.add((row["checked"], row["version"]))
        first = {v: d for d, v in sorted(history, reverse=True)}
        ordered = sorted(first.items(), key=lambda pair: (pair[1], pair[0]), reverse=True)
        if not row["stale"]:
            remember(row)
        row["history"] = [dict(seen=d, version=v, **publications.get(v, {})) for v,d in ordered[:30]]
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
