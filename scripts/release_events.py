"""Join reviewed product events to discovery metadata offline, separate from channel feeds."""

from datetime import date
import json
import re

from scripts.catalog import ROOT, require, plain, source_url

KINDS = {"version", "security", "engine", "feature", "api", "change", "plan",
         "retirement", "repository", "license", "acquisition"}
BASE = "https://crawlroute.com/updates/"


def day(value):
    require(isinstance(value, str) and date.fromisoformat(value).isoformat() == value,
            f"Invalid calendar day {value}")
    return value


def validate(snapshot, events, products):
    observed = day(snapshot["observed"])
    require(snapshot["source"] == BASE, "Unexpected discovery source")
    sources = {}
    for lead in snapshot["entries"]:
        key = lead["id"]
        require(re.fullmatch(r"[a-z0-9-]+", key) and key not in sources, f"Duplicate or invalid lead {key}")
        require(source_url(lead["source"]) and type(lead["archiveAddition"]) is bool,
                f"Invalid discovery metadata for {key}")
        require(day(lead["directoryChecked"]) <= observed, f"Future directory check for {key}")
        if lead["reportedDate"] is not None:
            day(lead["reportedDate"])
        if "hold" in lead:
            require(plain(lead["hold"]), f"Missing hold reason for {key}")
        sources[key] = lead

    result, seen = [], set()
    for event in events:
        key = event["id"]
        require(key in sources and key not in seen, f"Duplicate or unknown event {key}")
        lead = sources[key]
        require("hold" not in lead, f"Unresolved event {key}")
        product = {"selenium": "selenium-webdriver"}.get(lead["tool"], lead["tool"])
        if product == "crawlee" and "/apify/crawlee-python/" in lead["source"]:
            product = "crawlee-python"
        require(event["product"] == product and product in products, f"Check product for {key}")
        require(event["kind"] in KINDS and plain(event["summary"]), f"Check event type for {key}")
        require(day(event["discovered"]) <= observed and
                day(event["discovered"]) <= day(event["verified"]), f"Check review dates for {key}")
        require(event["basis"] in ("publisher", "month", "metadata", "package"), f"Invalid basis for {key}")
        published = event["published"]
        if event["basis"] == "month":
            require(re.fullmatch(r"\d{4}-\d{2}", published) and published <= event["verified"][:7],
                    f"Check publication month for {key}")
            day(published + "-01")
        else:
            require(day(published) <= event["verified"], f"Future publication for {key}")
        if "version" in event or event["kind"] == "version":
            require(plain(event.get("version")), f"Missing version for {key}")
        if "evidence" in event or event["basis"] == "package":
            require(source_url(event.get("evidence")), f"Missing additional evidence for {key}")
        seen.add(key)
        result.append(dict(event, source=lead["source"], archiveAddition=lead["archiveAddition"],
                           directoryChecked=lead["directoryChecked"], discoveryUrl=BASE + "#" + key))
    require(seen == {k for k, row in sources.items() if "hold" not in row}, "Missing release decision")
    return sorted(result, key=lambda row: row["published"], reverse=True)


def load(records):
    snapshot = json.loads((ROOT / "data/discovery/updates.json").read_text())
    events = json.loads((ROOT / "data/release-events.json").read_text())
    return validate(snapshot, events, {r["id"] for r in records})
