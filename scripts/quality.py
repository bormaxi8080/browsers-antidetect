"""Presence of catalog evidence, independent of product quality and safety."""
from collections import Counter

FIELDS = {
    "publisher": "Publisher or project", "website": "Primary source",
    "model": "Source model", "engine": "Engine notes", "variants": "Editions",
    "channels": "Release channels", "storage": "Profile storage", "license": "Repository license",
}
BROWSERS = {"browsers", "antidetect", "cloud-browsers"}
REFERENCE = {"Protocol", "Discovery directory", "Example collection", "Articles & practitioner guides",
             "Release reference", "Research directory", "Engine documentation"}


HOSTED = {"Remote session", "Remote testing", "Hosted automation", "Hosted platform",
          "Search result API", "Workflow orchestration"}


def losses(rows, baseline):
    """Identify losses even when another record fills the same field."""
    now = {r["id"]: r["quality"] for r in rows}
    return {key: sorted(missing) for key, fields in baseline.items()
            if (missing := {f for f in fields if now.get(key, {}).get(f) != "Documented"})}


def assess(row):
    d = row["details"]
    group = row["group"]
    applicable = {"publisher", "website"}
    if group in {"in-app-browsers", "device-browsers"}:
        applicable.update(("engine", "variants", "channels"))
    if group in BROWSERS:
        applicable.update(("model", "engine", "variants", "storage"))
    if group == "automation" and row["category"] in {"AI browser", "Headless runtime", "Shared browser"}:
        applicable.update(("engine", "variants", "storage"))
    if group != "publications" and row["category"] not in REFERENCE:
        applicable.add("model")
        if (group in BROWSERS | {"extensions", "automation", "scraping"}
                and row["category"] not in HOSTED | {"Benchmark"}
                and row["status"] not in {"retired", "archived"}):
            applicable.add("channels")
    if row["category"] in {"Session isolation", "Shared workspace"}:
        applicable.discard("engine")
    if row["github"]:
        applicable.add("license")

    states = {}
    for field in FIELDS:
        if row.get(field) or d.get(field):
            state = "Documented"
        elif field not in applicable:
            state = "Not applicable"
        elif (field == "license" and (d.get("licenseNote") or d.get("licenseFollowUp"))) or (
                field == "channels" and row["id"] == "the-hound"):
            state = "Unknown"
        else:
            state = "Not reviewed"
        states[field] = state
    return states


def summary(rows):
    groups = {}
    for row in rows:
        counts = groups.setdefault(row["group"], {key: Counter() for key in FIELDS})
        for key, state in row["quality"].items():
            counts[key][state] += 1
    return {"fields": FIELDS, "groups": groups, "latestReview": max(r["reviewed"] for r in rows)}
