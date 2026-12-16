"""Build a local icon reference for every catalog ID. Never fetch assets at runtime."""
from datetime import date, datetime
from hashlib import sha256
from pathlib import Path
import re
from zoneinfo import ZoneInfo

from scripts.catalog import GROUPS, ROOT, read_yaml, require, source_url

ASSETS = ROOT / "web/assets"
MARKS = ASSETS / "marks"
FIELDS = {"format", "source", "reviewed", "sha256", "usage"}
FORMATS = {"png", "svg", "ico", "webp"}


def check_logo(key, info, path):
    require(isinstance(info, dict) and FIELDS <= info.keys() <= FIELDS | {"plate", "note"},
            f"{key} invalid logo metadata")
    require(info["format"] in FORMATS, f"{key} invalid format")
    require(info["usage"] == "identification" and source_url(info["source"]), f"{key} invalid source or usage")
    require(info.get("plate", "none") in {"none", "light", "dark"}, f"{key} invalid plate")
    reviewed = date.fromisoformat(info["reviewed"])
    require(reviewed <= datetime.now(ZoneInfo("Asia/Almaty")).date(), f"{key} future review")
    require(path.is_file() and not path.is_symlink(), f"{key} missing local file")
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == info["sha256"], f"{key} checksum mismatch")


def assign(records, registry=None, root=MARKS):
    registry = read_yaml("data/icons.yaml") if registry is None else registry
    require(registry.keys() == {"defaults", "logos", "topics"}, "Unexpected icon registry sections")
    defaults, logos, topics = (registry[k] for k in ("defaults", "logos", "topics"))
    require(defaults.keys() == GROUPS.keys(), "Missing or unknown category icon")
    ids = {r["id"] for r in records}
    unknown = (logos.keys() | topics.keys()) - ids
    require(not unknown, f"Unknown catalog IDs in icon registry {unknown}")
    require(not logos.keys() & topics.keys(), "Conflicting logo and topic assignment")
    glyphs = set(re.findall(r'<symbol id="([\w-]+)"', (ASSETS / "icons.svg").read_text(encoding="utf-8")))
    require(set(defaults.values()) | set(topics.values()) <= glyphs, "Unknown pictogram")
    used = set()
    for record in records:
        key, group = record["id"], record["group"]
        icon = {"symbol": topics.get(key, defaults[group])}
        if key in logos:
            meta = logos[key]
            ext = meta.get("format")
            require(ext in FORMATS, f"{key} invalid format")
            path = root / group / f"{key}.{ext}"
            check_logo(key, meta, path)
            used.add(path)
            icon.update(src=f"assets/marks/{group}/{path.name}", plate=meta.get("plate", "none"))
        record["icon"] = icon
    files = {path for path in root.rglob("*") if path.is_file() and not path.name.startswith(".")}
    require(files == used, f"Unregistered logo files {files - used}")
