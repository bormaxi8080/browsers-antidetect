"""Static public JSON. No service, credentials, runtime lookups or private inventory."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

from scripts.catalog import ROOT, require
from scripts.directory import BASE

# Explicit names from the reviewed ownership diagram. Never infer ownership by publisher.
ENTITIES = {
    "mozilla-foundation": "Mozilla Foundation",
    "mozilla-corporation": "Mozilla Corporation",
    "atlassian": "Atlassian",
    "the-browser-company": "The Browser Company of New York",
    "tor-project": "Tor Project",
    "mullvad": "Mullvad",
}


def publish(out, data, graph, statistics):
    root = Path(out) / "api/v1"
    hashes = {}
    indexes = {}

    def emit(path, value):
        require(path not in hashes, f"Duplicate API path {path}")
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        raw = (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
        file.write_bytes(raw)
        hashes[path] = sha256(raw).hexdigest()

    def directory(key, items):
        rows = []
        for row in items:
            rid = row["id"]
            require(re.fullmatch(r"[a-z0-9][a-z0-9.-]*", rid) and rid != "index", f"Invalid API ID {rid}")
            path = f"{key}/{rid}.json"
            emit(path, row)
            rows.append({"id": rid, "path": path})
        indexes[key] = f"{key}/index.json"
        emit(indexes[key], rows)

    products = []
    for r in data["records"]:
        item = {k: r[k] for k in ("id", "name", "aliases", "category", "group", "website", "github",
                                  "engine", "license", "status", "reviewed", "details", "quality",
                                  "fieldSources", "citation", "profileFacts", "alternatives", "access", "extensionPackages", "automationConfigs", "privacyEvidence") if k in r}
        item["details"] = {k: v for k, v in r["details"].items() if k != "licenseFollowUp"}
        item.update(profile=BASE + "resources/" + r["id"] + "/", guide=BASE + r["guide"])
        products.append(item)
    require(Counter(r["group"] for r in products) == statistics["groups"], "API group mismatch")
    directory("products", products)
    for key, test in (("browsers", lambda r: r["group"] == "browsers"),
                      ("engines", lambda r: r["category"] == "Engine documentation"),
                      ("publications", lambda r: r["group"] == "publications")):
        directory(key, filter(test, products))
    companies = []
    for key, name in ENTITIES.items():
        edges = [edge for edge in graph["ownership"] if name in (edge[0], edge[2])]
        require(edges, f"Missing ownership diagram entry for {name}")
        companies.append({"id": key, "name": name, "relationships": edges,
                          "guide": BASE + "guide/browsers/ownership/"})
    snapshot = graph["organizations"]
    existing = {row["id"]: row for row in companies}
    for slug, entity in snapshot["entities"].items():
        # Preserve the original API path and graph labels for existing clients.
        key = "the-browser-company" if slug == "browser-company" else slug
        if key not in existing:
            existing[key] = {"id": key, "name": entity["name"], "relationships": [],
                             "guide": BASE + "guide/browsers/ownership/"}
        existing[key].update(slug=slug, entity=entity, reviewed=snapshot["reviewed"],
                             profile=BASE + "#ecosystem?view=ownership&company=" + slug,
                             control=[r for r in snapshot["relationships"]
                                      if slug in (r["parent"], r["child"])])
    directory("companies", existing.values())
    directory("releases", graph["releases"])
    directory("release-events", graph["releaseEvents"])
    directory("changes", [dict(snapshot, id=snapshot["version"]) for snapshot in data["changes"]])
    emit("catalog.json", {"schema": 1, "version": data["version"], "records": products})
    emit("statistics.json", statistics)
    emit("categories.json", data["groups"])
    emit("ecosystem.json", graph)
    emit("schemas/product.json", json.loads((ROOT / "schemas/product.json").read_text()))
    emit("index.json", {"schema": 1, "version": data["version"], "directories": indexes,
                        "files": ["catalog.json", "statistics.json", "categories.json", "ecosystem.json",
                                  "schemas/product.json", "checksums.json"],
                        "documentation": "https://github.com/bormaxi8080/browsers-antidetect/blob/main/API.md"})
    emit("checksums.json", dict(sorted(hashes.items())))
