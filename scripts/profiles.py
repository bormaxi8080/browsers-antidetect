"""Join dated profile facts and suggest comparable catalog entries offline."""
from datetime import date
import re
from scripts.catalog import plain, require, source_url

FIELDS = ("Developer", "Legal entity", "Owner", "Parent company", "Jurisdiction",
          "Publisher or project", "Store seller", "Project origin", "Headquarters",
          "Publisher address", "Developer base", "Registration", "Contributor address",
          "Organization founding year", "Launch year", "Former name", "Acquisition",
          "Retirement year", "Documentation", "GitLab", "Repository", "Repository license",
          "Privacy notice", "Release tag")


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
                require(item["value"].isdigit() and (1000 if name == "Organization founding year" else 1989) <= int(item["value"]) <= checked.year, label)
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


def attach_access(rows, registry, as_of):
    """Keep price and eligibility scoped to the same offer."""
    require(registry.keys() <= {r["id"] for r in rows}, "Unknown access ID")
    expected = {"edition", "pricing", "billing", "deployment", "account", "card",
                "amount", "currency", "unit", "scope", "source", "reviewed"}
    for row in rows:
        key = row["id"]
        plans = registry.get(key, [])
        require(isinstance(plans, list) and (plans or key not in registry), key)
        seen = set()
        for p in plans:
            require(isinstance(p, dict) and set(p) - {"accountSource"} == expected, key)
            if "accountSource" in p:
                require(p["account"] and source_url(p["accountSource"]), key)
            require(plain(p["edition"]) and p["edition"].casefold() not in seen and plain(p["scope"])
                    and source_url(p["source"]) and date.fromisoformat(p["reviewed"]) <= as_of, key)
            seen.add(p["edition"].casefold())
            require(p["deployment"] in {"Local", "Hosted", "Self-hosted", "Unverified"}, key)
            for name in ("account", "card"):
                require(p[name] in {None, "Required", "Optional", "Not required"}, key)
            if p["pricing"] == "Paid":
                require(p["billing"] in {"Subscription", "Pay as you go"} and plain(p["unit"])
                        and p["currency"] in {"USD", "EUR"} and isinstance(p["amount"], str)
                        and re.fullmatch(r"(?:0|[1-9][0-9]*)(?:[.][0-9]+)?", p["amount"])
                        and any(c in "123456789" for c in p["amount"]), key)
            else:
                require(p["currency"] is None and p["unit"] is None, key)
                if p["pricing"] == "Unverified":
                    require(p["amount"] is None and p["billing"] == "Unverified", key)
                else:
                    require(p["pricing"] in {"Free", "Freemium", "Free trial", "Intro credits"}
                            and p["amount"] == "0" and p["billing"] == "No charge", key)
        row["access"] = plans
