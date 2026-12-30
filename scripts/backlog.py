"""Compile the tracked TODO checkboxes into a public, offline research register."""
from collections import Counter, defaultdict
from datetime import date
import re

from scripts.catalog import ROOT, require

MARKER = re.compile(
    r"<!-- (B\d{4,}) (research|lab|development) (P[123]) "
    r"(open|planned|deferred|recheck) (-|[a-z0-9.-]+(?:,[a-z0-9.-]+)*)"
    r"(?: (\d{4}-\d{2}-\d{2}))? -->$"
)
CHECK = re.compile(r"^\s*- \[([ xX])\] (.+)$")


def parse(text, ids, as_of):
    tasks, seen, titles = [], set(), set()
    section = ""
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("##"):
            section = line.lstrip("# ")
        check = CHECK.match(line)
        marker = MARKER.search(line)
        message = f"TODO.md line {number}"
        if not check:
            require(not marker, message)
            continue
        closed = check[1] != " "
        if closed and not marker:
            continue  # Legacy completions predate the register.
        require(marker and section, message)
        key, kind, priority, state, targets, revisit = marker.groups()
        products = [] if targets == "-" else targets.split(",")
        require(key not in seen and len(set(products)) == len(products)
                and set(products) <= ids, message)
        seen.add(key)
        title = re.sub(r"\[([^]]+)\]\((?:[^()]|\([^()]*\))*\)", r"\1",
                       check[2].split("<!--")[0]).strip().replace("**", "").replace(chr(96), "")
        require(title and title.casefold() not in titles, message)
        titles.add(title.casefold())
        if section == "Catalog privacy review queue":
            require(len(products) == 1, message)
        if revisit and date.fromisoformat(revisit) <= as_of:
            state = "recheck"
        tasks.append(dict(id=key, title=title, section=section, kind=kind, priority=priority,
                          status="closed" if closed else state, products=products,
                          revisit=revisit, line=number))
    return tasks


def compile_register(records, version, as_of, trend):
    tasks = parse((ROOT / "TODO.md").read_text(), {r["id"] for r in records}, as_of)
    tasks.sort(key=lambda t: (t["priority"], t["id"]))
    links = defaultdict(list)
    pending = [t for t in tasks if t["status"] != "closed"]
    for task in pending:
        for slug in task["products"]:
            links[slug].append(task["id"])
    for r in records:
        if r["id"] in links:
            r["researchTasks"] = links[r["id"]]
    return dict(schema=1, version=version, asOf=as_of.isoformat(),
                pending=len(pending), linkedProducts=len(links),
                byKind=Counter(t["kind"] for t in pending),
                byStatus=Counter(t["status"] for t in tasks),
                trend=sorted(trend, key=lambda r: tuple(map(int, r["version"].split(".")))),
                tasks=tasks)
