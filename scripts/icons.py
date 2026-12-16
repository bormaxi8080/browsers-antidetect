"""Build a local icon reference for every catalog ID. Never fetch assets at runtime."""
from datetime import date, datetime
from hashlib import sha256
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

from scripts.catalog import GROUPS, ROOT, read_yaml, require, source_url

ASSETS = ROOT / "web/assets"
MARKS = ASSETS / "marks"
FIELDS = {"format", "source", "reviewed", "sha256", "usage"}
FORMATS = {"png", "svg", "ico", "webp"}


def check_svg(raw, key):
    """Keep local brand artwork static, with paints and masks internal to the file."""
    require(re.search(rb"<!DOCTYPE|<!ENTITY|<\?xml-stylesheet", raw, re.I) is None, f"{key} external XML")
    document = ET.fromstring(raw)
    allowed = {"svg", "g", "defs", "title", "desc", "style", "path", "circle", "ellipse",
               "rect", "polygon", "polyline", "line", "linearGradient", "radialGradient",
               "stop", "mask", "clipPath", "text", "filter", "feDropShadow"}
    require(document.tag == "{http://www.w3.org/2000/svg}svg" and document.get("viewBox"),
            f"{key} requires an SVG viewBox")
    for node in document.iter():
        require(node.tag.split("}")[-1] in allowed, f"{key} unsupported SVG element")
        for attr in node.attrib:
            name = attr.split("}")[-1].lower()
            require(not name.startswith("on") and name not in {"href", "src", "base"},
                    f"{key} active SVG attribute")
        for value in [node.text or "", *node.attrib.values()]:
            external = re.search(r"url\s*\(\s*(?!#)|@import|javascript:|data:|https?:|\\|/\*", value, re.I)
            require(not external, f"{key} external SVG content")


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
    if info["format"] == "svg":
        check_svg(raw, key)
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
