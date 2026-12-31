"""Curated lists reference canonical records without copying their descriptions."""
from datetime import date
import json
import re
from scripts.catalog import ROOT, plain, require


def load_collections(rows, as_of, entries=None):
    if entries is None:
        entries = json.loads((ROOT / "data/collections.json").read_text())
    seen = set()
    for entry in entries:
        slug = entry["slug"]
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) and slug not in seen, slug)
        seen.add(slug)
        require(all(plain(entry[k]) for k in ("title", "description", "criteria")), slug)
        require(date.fromisoformat(entry["reviewed"]) <= as_of, slug)
        ids = entry["items"]
        require(isinstance(ids, list) and len(ids) >= 2 and len(set(ids)) == len(ids)
                and set(ids) <= rows.keys(), slug)
        if "sections" in entry:
            require(all(plain(title) and members for title, members in entry["sections"].items())
                    and [k for group in entry["sections"].values() for k in group] == ids, slug)
        if slug == "historical-browsers":
            require(all("Historical" in rows[k]["details"].get("lifecycle", []) for k in ids), slug)
        if slug == "open-source-browsers":
            require(all(rows[k]["details"].get("model") == "Open source" and rows[k]["github"]
                        for k in ids), slug)
    return entries
