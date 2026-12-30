"""Presence of catalog evidence, independent of product quality and safety."""
from collections import Counter
from datetime import date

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


STATES = ("Verified", "Unknown", "Not applicable", "Unverified", "Conflicting", "Outdated")


def field_status(row, as_of, conflicts):
    """Evidence is independent of presence. Freeze review age on the release date."""
    age = (as_of - date.fromisoformat(row["reviewed"])).days
    if age < 0:
        raise ValueError(f"Future review for {row['id']}")
    for field, refs in conflicts.items():
        if (row["quality"].get(field) in (None, "Not applicable")
                or not isinstance(refs, list) or len(set(refs)) < 2
                or not set(refs) <= {row["website"], *row["details"].get("sources", [])}):
            raise ValueError(f"Check conflict evidence for {row['id']} {field}")
    result = {}
    for field, presence in row["quality"].items():
        if field in conflicts:
            state = "Conflicting"
        elif presence == "Not applicable":
            state = presence
        elif presence in ("Unknown", "Not reviewed"):
            state = "Unknown"
        elif age >= 180:
            state = "Outdated"
        elif field in row["fieldSources"]:
            state = "Verified"
        else:
            state = "Unverified"
        result[field] = state
    return result


def audit(rows, baseline, version, as_of):
    """Report the denominator explicitly and keep record churn separate from edits."""
    groups, categories = {}, {}
    totals = Counter(dict.fromkeys(STATES, 0))
    previous = baseline["documented"]
    ids = {r["id"] for r in rows}
    changes = {}
    for row in rows:
        counts = Counter(row["fieldStatus"].values())
        totals.update(counts)
        present = {k for k, v in row["quality"].items() if v == "Documented"}
        for buckets, name in ((groups, row["group"]), (categories, row["category"])):
            bucket = buckets.setdefault(name, dict(records=0, applicable=0, documented=0, verified=0))
            bucket["records"] += 1
            bucket["applicable"] += len(FIELDS) - counts["Not applicable"]
            bucket["documented"] += len(present)
            bucket["verified"] += counts["Verified"]
        key = row["id"]
        if key in previous:
            before = set(previous[key])
            if before != present:
                changes[key] = dict(gained=sorted(present - before), lost=sorted(before - present))
    return dict(version=version, asOf=as_of.isoformat(), states=totals,
                byGroup=groups, byCategory=categories,
                comparison=dict(base=baseline["version"], added=sorted(ids - previous.keys()),
                                removed=sorted(previous.keys() - ids), fields=changes,
                                before=sum(map(len, previous.values())),
                                after=sum(v["documented"] for v in groups.values())))
