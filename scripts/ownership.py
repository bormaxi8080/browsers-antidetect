"""Evidence for organizations, product roles and control events."""
import re
from datetime import date

from scripts.catalog import plain, read_yaml, require, source_url


def valid_date(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except (TypeError, ValueError):
        return False


def validate(data, records):
    require(set(data) == {"reviewed", "entities", "relationships"} and valid_date(data["reviewed"]),
            "Invalid organization review date or fields")
    ids = {r["id"] for r in records}
    entities = data["entities"]
    require(isinstance(entities, dict) and entities, "Missing organizations")
    for key, org in entities.items():
        require(re.fullmatch("[a-z0-9-]+", key) and
                set(org) == {"name", "source", "website", "links", "facts", "products"} and
                plain(org["name"]) and source_url(org["source"]) and source_url(org["website"]),
                f"Invalid organization {key}")
        for field in ("facts", "products", "links"):
            require(isinstance(org[field], dict), f"Invalid {key} {field}")
        require(org["products"].keys() <= ids, f"Unknown product at {key}")
        for label, url in org["links"].items():
            require(plain(label) and source_url(url) and
                    (label != "GitHub" or re.fullmatch(r"https://github\.com/[\w-]+", url)),
                    f"Invalid organization link at {key}")
        for field in ("facts", "products"):
            for name, pair in org[field].items():
                require(plain(name) and isinstance(pair, list) and len(pair) == 2 and
                        plain(pair[0]) and source_url(pair[1]), f"Missing evidence at {key}")
    parents = {}
    for rel in data["relationships"]:
        require(set(rel) == {"parent", "child", "basis", "source", "events"} and
                plain(rel["basis"]) and source_url(rel["source"]), "Invalid control evidence")
        child, parent = rel["child"], rel["parent"]
        require(child in entities and parent in entities and child not in parents,
                "Unknown entity or conflicting group parent")
        parents[child] = parent
        require(isinstance(rel["events"], list), "Expected dated events")
        previous = ""
        for event in rel["events"]:
            require(isinstance(event, list) and len(event) == 4 and valid_date(event[0]) and
                    previous < event[0] <= data["reviewed"] and plain(event[1]) and
                    plain(event[2]) and source_url(event[3]), "Invalid control event or order")
            previous = event[0]
    for key in parents:
        seen = set()
        while key in parents:
            require(key not in seen, "Corporate control cycle")
            seen.add(key)
            key = parents[key]
    require(set(entities) == set(parents.values()) | {k for k, e in entities.items() if e["products"]},
            "Each organization needs a product or a subsidiary")
    return data


def load(records):
    return validate(read_yaml("data/ownership.json"), records)
