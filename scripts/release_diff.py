"""Create an offline, reviewable field history from a local tag and the working catalog."""
import json
import subprocess
import sys
from datetime import date

import yaml
from scripts import catalog, quality


def flat(row):
    return {**{key: value for key, value in row.items() if key != "details"}, **row.get("details", {})}


def changes(old, current):
    result = {}
    for key in sorted(old.keys() | current.keys()):
        before, after = flat(old.get(key, {})), flat(current.get(key, {}))
        if before == after:
            continue
        kind = "added" if not before else "removed" if not after else "updated"
        fields = sorted(f for f in before.keys() | after.keys() if before.get(f) != after.get(f))
        result[key] = {"kind": kind, "fields": fields if kind == "updated" else []}
    return result


def attach_ownership(rows, data):
    for key, org in data["entities"].items():
        control = [rel for rel in data["relationships"] if rel["child"] == key]
        for product, role in org["products"].items():
            rows[product]["organization." + key] = [org["name"], role, control]


def attach_dna(rows, edges, events):
    for edge in edges:
        for side in ("parent", "child"):
            rows[edge[side]].setdefault("dna." + edge["kind"], []).append(edge)
    for event in events:
        for product in event["products"]:
            rows[product].setdefault("dna.history", []).append(event)
    for row in rows.values():
        for key in row:
            if key.startswith("dna."):
                row[key].sort(key=lambda item: json.dumps(item, sort_keys=True))


def attach_history(rows, archive):
    for item in archive["entries"]:
        if item["product"]:
            rows[item["product"]]["graveyard." + item["id"]] = item


def snapshot(tag, day):
    previous, current, documented = {}, {}, {}
    old_paths = set(subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", f"refs/tags/{tag}", "data"], cwd=catalog.ROOT,
        text=True).splitlines())
    for group in catalog.GROUPS:
        path = f"data/{group}.yaml"
        if path in old_paths:
            raw = subprocess.check_output(["git", "show", f"refs/tags/{tag}:{path}"], cwd=catalog.ROOT)
            previous.update({r["id"]: r for r in yaml.safe_load(raw)})
        for r in catalog.read_yaml(path):
            key = r["id"]
            current[key] = r
            states = quality.assess(dict(r, group=group))
            documented[key] = sorted(k for k, state in states.items() if state == "Documented")
    evidence_path = "data/evidence.json"
    old_evidence = json.loads(subprocess.check_output(
        ["git", "show", f"refs/tags/{tag}:{evidence_path}"], cwd=catalog.ROOT)) if evidence_path in old_paths else {}
    for rows, evidence in ((previous, old_evidence), (current, json.loads((catalog.ROOT / evidence_path).read_text()))):
        for key, fields in evidence.items():
            for field, source in fields.items():
                rows[key]["citation." + field] = source
    access_path = "data/access.json"
    old_access = json.loads(subprocess.check_output(
        ["git", "show", f"refs/tags/{tag}:{access_path}"], cwd=catalog.ROOT)) if access_path in old_paths else {}
    for rows, offers in ((previous, old_access), (current, json.loads((catalog.ROOT / access_path).read_text()))):
        for key, plans in offers.items():
            rows[key]["access"] = plans
    facts_path = "data/profile-facts.json"
    old_facts = json.loads(subprocess.check_output(
        ["git", "show", f"refs/tags/{tag}:{facts_path}"], cwd=catalog.ROOT)) if facts_path in old_paths else {}
    for rows, facts in ((previous, old_facts), (current, json.loads((catalog.ROOT / facts_path).read_text()))):
        for key, fields in facts.items():
            for field, value in fields.items():
                rows[key]["profile." + field] = value
    def prior(path):
        if path not in old_paths:
            return []
        return json.loads(subprocess.check_output(
            ["git", "show", f"refs/tags/{tag}:{path}"], cwd=catalog.ROOT))

    for rows, releases in ((previous, prior("data/release-events.json")),
                           (current, catalog.read_yaml("data/release-events.json"))):
        for event in releases:
            rows[event["product"]]["update." + event["id"]] = event
    attach_dna(previous, prior("data/dna.json"), prior("data/dna-history.json"))
    attach_dna(current, catalog.read_yaml("data/dna.json"), catalog.read_yaml("data/dna-history.json"))
    if "data/history.json" in old_paths:
        attach_history(previous, prior("data/history.json"))
    attach_history(current, catalog.read_yaml("data/history.json"))
    ownership_path = "data/ownership.json"
    if ownership_path in old_paths:
        attach_ownership(previous, json.loads(subprocess.check_output(
            ["git", "show", f"refs/tags/{tag}:{ownership_path}"], cwd=catalog.ROOT)))
    attach_ownership(current, json.loads((catalog.ROOT / ownership_path).read_text()))
    old_icons = yaml.safe_load(subprocess.check_output(
        ["git", "show", f"refs/tags/{tag}:data/icons.yaml"], cwd=catalog.ROOT))
    for rows, registry in ((previous, old_icons), (current, catalog.read_yaml("data/icons.yaml"))):
        for key, row in rows.items():
            row["icon"] = registry["logos"].get(key, {}).get("sha256") or registry["topics"].get(key)
    return {"base": tag, "date": date.fromisoformat(day).isoformat(),
            "version": (catalog.ROOT / "VERSION").read_text().strip(),
            "before": len(previous), "after": len(current),
            "changes": changes(previous, current), "documented": dict(sorted(documented.items()))}


if __name__ == "__main__":
    tag, day = sys.argv[1:]
    value = snapshot(tag, day)
    path = catalog.ROOT / "reports" / day / ("catalog-" + value["version"] + ".json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
