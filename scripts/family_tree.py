"""Keep product ancestry, dependencies, transitions and corporate events separate."""
from datetime import date
from scripts.catalog import require, source_url

FAMILIES = {
    "chromium": "Chromium & Blink",
    "firefox": "Firefox & Gecko",
    "webkit": "WebKit & Safari",
    "microsoft": "Microsoft browsers",
    "android": "Android projects",
    "kde": "KDE browsers",
    "automation": "Automation & agents",
    "browser-company": "Arc & Dia",
}
KINDS = {
    "fork": "Fork", "base": "Shared code", "engine": "Engine dependency",
    "runtime": "Runtime dependency", "integration": "Component integration",
    "edition": "Edition", "successor": "Succession", "target": "Supported target",
    "migration": "Migration advice", "replacement": "Recommended alternative",
    "rename": "Renaming", "acquisition": "Acquisition", "milestone": "Project milestone",
    "ownership": "Organization event",
}


def build(network, records, as_of):
    ids = {r["id"] for r in records}
    edges = []
    # Families are navigation facets. Never propagate membership through a vendor or target.
    roots = {
        "chromium": {"chromium", "google-chrome", "blink", "v8", "ungoogled-chromium"},
        "firefox": {"mozilla-firefox", "gecko", "spidermonkey"},
        "webkit": {"webkit", "apple-safari", "javascriptcore"},
        "android": {"bromite", "lightning-browser"},
        "microsoft": {"microsoft-edge-legacy", "internet-explorer-11"},
    }
    memberships = {k: set(v) for k, v in roots.items()}
    memberships.update(kde={"falkon"}, automation=set())
    memberships["browser-company"] = {"arc", "dia"}
    memberships["chromium"].add("kiwi-browser")
    memberships["firefox"].add("mullvad-browser")
    memberships["microsoft"].add("microsoft-edge")
    for edge in network["dna"]:
        parent, child, kind = (edge[k] for k in ("parent", "child", "kind"))
        require(kind in KINDS and parent in ids and child in ids, "Unknown family link")
        if kind in {"integration", "migration", "target"}:
            groups = ["automation"]
        elif kind == "replacement":
            groups = ["browser-company"]
        else:
            groups = [key for key, values in roots.items() if parent in values]
        if child == "arc":
            groups.append("browser-company")
        if child == "blink":
            groups.append("chromium")
        if child == "microsoft-edge" and "microsoft" not in groups:
            groups.append("microsoft")
        require(groups, f"Classify family for {parent} and {child}")
        for group in groups:
            memberships[group].add(child)
        edges.append(dict(edge, families=groups))

    require("electron" in ids, "Missing Electron")
    edges.append(dict(parent="chromium", child="electron", kind="integration",
                      scope="Electron embeds Chromium and Node.js in its binary.",
                      source="https://www.electronjs.org/docs/latest/", reviewed="2026-12-31",
                      families=["chromium"]))
    events = []
    for event in network["dnaHistory"]:
        groups = [k for k, v in memberships.items() if v.intersection(event["products"])]
        require(groups, f"Classify family event {event['products']}")
        kind = {"Engine announcement": "fork", "Replacement": "successor",
                "Acquisition closed": "acquisition", "Desktop retirement": "replacement"}.get(
                    event["kind"], "ownership" if event.get("company") else "milestone")
        events.append(dict(event, category=kind, families=groups))
    events.append(dict(products=["falkon"], date="2018-02-27", kind="QupZilla → Falkon",
                       category="rename", families=["kde"], reviewed="2026-12-31",
                       note="KDE released Falkon 3.0 under the new name and announced one final QupZilla release.",
                       source="https://www.falkon.org/posts/2018/2018-02-27-falkon-300-released/"))
    for entry in edges + events:
        require(source_url(entry["source"]) and date.fromisoformat(entry["reviewed"]) <= as_of,
                "Unverified family evidence")
    return dict(families=FAMILIES, kinds=KINDS, edges=edges, events=sorted(events,key=lambda e:e["date"]))
