"""Join dated profile facts and suggest comparable catalog entries offline."""
from datetime import date
from scripts.catalog import plain, require, source_url

FIELDS = ("Developer", "Legal entity", "Owner", "Parent company", "Jurisdiction",
          "Launch year", "Retirement year", "Documentation")


def validate(registry, ids, as_of):
    require(registry.keys() <= ids, "Unrecognized profile ID")
    for key, fields in registry.items():
        require(fields and fields.keys() <= set(FIELDS), f"Invalid profile fields for {key}")
        for name, item in fields.items():
            label = f"{key} {name}"
            require(set(item) == {"value", "source", "scope", "reviewed"} and plain(item["value"])
                    and plain(item["scope"]) and source_url(item["source"]), label)
            checked = date.fromisoformat(item["reviewed"])
            require(checked <= as_of, label)
            if name.endswith(" year"):
                require(item["value"].isdigit() and 1989 <= int(item["value"]) <= checked.year, label)
        if "Launch year" in fields and "Retirement year" in fields:
            require(fields["Launch year"]["value"] <= fields["Retirement year"]["value"], key)


def attach(rows, registry, as_of):
    validate(registry, {r["id"] for r in rows}, as_of)
    platforms = {r["id"]: {p for v in r["details"].get("variants", []) for p in v["platforms"]}
                 for r in rows}
    for row in rows:
        key = row["id"]
        row["profileFacts"] = {k: registry[key][k] for k in FIELDS if k in registry.get(key, {})}
        row["alternatives"] = []
        if row["group"] in {"publications", "research-tools"}:
            continue
        candidates = []
        for other in rows:
            oid = other["id"]
            if (key == oid or row["group"] != other["group"] or row["category"] != other["category"]
                    or other["status"] != "listed" or other["details"].get("lifecycle")
                    or other["details"].get("advisoryType") == "Sensitive use warning"):
                continue
            common = sorted(platforms[key] & platforms[oid])
            if (platforms[key] or platforms[oid]) and not common:
                continue
            candidates.append((-len(common), other["name"], oid, common))
        row["alternatives"] = [dict(id=oid, name=name, platforms=common)
                               for _, name, oid, common in sorted(candidates)[:3]]
