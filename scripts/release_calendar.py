"""Offline channel archives and publication-only iCalendar export."""
from datetime import date, timedelta
import json

from scripts import channels
from scripts.catalog import ROOT, require, source_url


def dimensions(key):
    """Map known feed targets without treating a general feed as a platform build."""
    label, url, path = channels.FEEDS[key]
    if url == channels.EDGE:
        return path[0], " ".join(path[1:]) or "Windows x64"
    if url.startswith("https://versionhistory.googleapis.com/"):
        return url.split("/channels/")[1].split("/")[0].title(), label.split(" · ")[-1]
    if url == channels.CHROME:
        return path[1], "Testing builds"
    if url == channels.FIREFOX:
        return {"firefox": "Stable", "firefox-developer": "Developer Edition"}.get(
            key, label.split(" · ")[-1]), "Firefox feed"
    if url.startswith(channels.SNAPS):
        return "Snapshot", label.split(" · ")[-1]
    if url in channels.ANDROID:
        return "GitHub tag", "Android"
    if url == channels.OPERA:
        return ("Stable" if key == "opera-stable" else "Developer"), "Desktop"
    if url == channels.VIVALDI:
        return "Snapshot", "Desktop"
    if key.startswith("vivaldi-") or key.startswith("tor-"):
        return "Stable", label.split(" · ")[-1]
    return {"safari": ("Release notes", "Safari feed"), "safari-preview": ("Preview", "macOS"),
            "brave": ("GitHub release", "Repository"), "webkit-gtk": ("Port release", "WebKitGTK")}[key]


def text(value):
    return (value.replace("\\", "\\\\").replace("\r\n", "\n").replace("\r", "\n")
            .replace("\n", "\\n").replace(",", "\\,").replace(";", "\\;"))


def fold(line):
    part = ""
    for char in line:
        if len((part + char).encode()) > 75:
            yield part
            part = " "
        part += char
    yield part


def ical(entries):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//OSINTech//Release Tracker//EN",
             "CALSCALE:GREGORIAN", "X-WR-CALNAME:Browsers & Antidetect publications"]
    for item in entries:
        day = date.fromisoformat(item["date"])
        stamp = date.fromisoformat(item["verified"])
        require(day <= stamp and source_url(item["url"]), "Invalid publication evidence")
        lines.extend(["BEGIN:VEVENT", "UID:" + item["id"] + "@browsers.osintech.dev",
                      f"DTSTAMP:{stamp:%Y%m%d}T000000Z", f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
                      f"DTEND;VALUE=DATE:{day + timedelta(days=1):%Y%m%d}", "TRANSP:TRANSPARENT",
                      "SUMMARY:" + text(item["title"]), "DESCRIPTION:" + text(item["description"]),
                      "URL:" + item["url"], "END:VEVENT"])
    lines.append("END:VCALENDAR")
    return "".join(chunk + "\r\n" for line in lines for chunk in fold(line)).encode()


def build(records, events, snapshots):
    names = {r["id"]: r["name"] for r in records}
    publications = {}
    for e in events:
        if e["basis"] == "month":
            continue
        key = "event-" + e["id"]
        publications[key] = dict(id=key, date=e["published"], product=e["product"],
                                 title=names[e["product"]] + " · " + e.get("version", e["kind"]),
                                 description=e["summary"], url=e.get("evidence", e["source"]),
                                 verified=e["verified"], basis=e["basis"])
    seen, retained = {}, {}
    for rows in snapshots:
        for row in rows:
            channel = row["id"]
            for event in row["history"]:
                key = channel, event["version"]
                seen[key] = min(event["seen"], seen.get(key, event["seen"]))
                if event.get("published"):
                    uid = "channel-" + channel + "-" + event["version"]
                    retained[uid] = dict(id=uid, date=event["published"], product=row["product"],
                        title=row["label"] + " · " + event["version"], description="Published channel update",
                        url=row["source"], verified=event["checked"], basis="channel")
            if row["stale"] or not row.get("published") or not row.get("version"):
                continue
            key = "channel-" + channel + "-" + row["version"]
            publications.setdefault(key, dict(id=key, date=row["published"], product=row["product"],
                title=row["label"] + " · " + row["version"], description="Published channel update",
                url=row.get("releaseUrl", row["source"]), verified=row["checked"], basis="channel"))
    for uid, item in retained.items():
        publications.setdefault(uid, item)
    archive = [dict(channel=k, version=v, seen=d) for (k,v),d in sorted(seen.items())]
    return {"publications": sorted(publications.values(), key=lambda e: (e["date"], e["id"])),
            "observations": sorted(archive, key=lambda e: e["seen"], reverse=True)}


def publish(downloads, records, network):
    folder = downloads / "channel-archive"
    folder.mkdir(exist_ok=True)
    archives = {}
    for path in sorted((ROOT / "data/channel-archive").glob("*.json")):
        day = date.fromisoformat(path.stem).isoformat()
        rows = json.loads(path.read_text())
        require(rows and all(r["checked"] <= day and r["id"] in channels.FEEDS and
                             channels.valid_for(r["id"], r["version"]) for r in rows), "Invalid snapshot")
        archives[day] = rows
        (folder / path.name).write_bytes(path.read_bytes())
    result = build(records, network["releaseEvents"], [*archives.values(), network["releases"]])
    result["snapshots"] = list(reversed(archives))
    result["targets"] = {r["id"]: dict(zip(("channel", "platform"), dimensions(r["id"])))
                         for r in network["releases"]}
    (downloads / "releases.ics").write_bytes(ical(result["publications"]))
    return result
