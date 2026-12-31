"""Build a local icon reference for every catalog ID. Never fetch assets at runtime."""
from datetime import date, datetime
from hashlib import sha256
import re
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

from scripts.catalog import GROUPS, ROOT, read_yaml, require, source_url

ASSETS = ROOT / "web/assets"
MARKS = ASSETS / "marks"
FIELDS = {"format", "source", "reviewed", "sha256", "usage"}
FORMATS = {"png", "svg", "ico", "webp", "jpg"}


def check_svg(raw, key):
    """Keep local brand artwork static, with paints and masks internal to the file."""
    require(re.search(rb"<!DOCTYPE|<!ENTITY|<\?xml-stylesheet", raw, re.I) is None, f"{key} external XML")
    document = ET.fromstring(raw)
    allowed = {"svg", "g", "defs", "title", "desc", "style", "path", "circle", "ellipse",
               "rect", "polygon", "polyline", "line", "linearGradient", "radialGradient",
               "stop", "mask", "clipPath", "text", "filter", "feDropShadow", "feGaussianBlur", "feOffset",
               "feBlend", "feFlood", "feColorMatrix", "feComposite"}
    fixed = all(re.fullmatch(r"[1-9][0-9]{0,3}(?:px)?", document.get(k, "")) for k in ("width", "height"))
    require(document.tag == "{http://www.w3.org/2000/svg}svg" and (document.get("viewBox") or fixed),
            f"{key} requires an SVG viewBox or explicit dimensions")
    gradients = {n.get("id") for n in document.iter()
                 if n.tag.split("}")[-1] in {"linearGradient", "radialGradient"}}
    for node in document.iter():
        require(node.tag.split("}")[-1] in allowed, f"{key} unsupported SVG element")
        for attr in node.attrib:
            name = attr.split("}")[-1].lower()
            if name == "href" and node.tag.split("}")[-1] in {"linearGradient", "radialGradient"}:
                ref = node.attrib[attr]
                require(re.fullmatch(r"#[A-Za-z][a-zA-Z0-9_-]*", ref) and ref[1:] in gradients,
                        f"{key} invalid gradient reference")
                continue
            require(not name.startswith("on") and name not in {"href", "src", "base"},
                    f"{key} active SVG attribute")
        for value in [node.text or "", *node.attrib.values()]:
            external = re.search(r"url\s*\(\s*(?!#)|@import|javascript:|data:|https?:|\\|/\*", value, re.I)
            require(not external, f"{key} external SVG content")


def validate_image(raw, kind, key):
    """Check the container and length first. Playwright also decodes every image."""
    if kind == "svg":
        check_svg(raw, key)
    elif kind == "jpg":
        require(len(raw) > 32 and raw.startswith(b"\xff\xd8\xff") and raw.endswith(b"\xff\xd9"),
                f"{key} invalid JPEG")
    elif kind == "png":
        require(len(raw) > 32 and raw.startswith(b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR")
                and raw.endswith(b"IEND\xaeB\x60\x82"), f"{key} invalid PNG")
    elif kind == "webp":
        require(raw.startswith(b"RIFF") and raw[8:12] == b"WEBP"
                and int.from_bytes(raw[4:8], "little") + 8 == len(raw), f"{key} invalid WebP")
    elif kind == "ico":
        count = int.from_bytes(raw[4:6], "little")
        end = 6 + 16 * count
        require(raw.startswith(b"\0\0\1\0") and 0 < count and end < len(raw), f"{key} invalid ICO")
        for offset in range(6, end, 16):
            size = int.from_bytes(raw[offset+8:offset+12], "little")
            start = int.from_bytes(raw[offset+12:offset+16], "little")
            require(start >= end and size > 0 and start + size <= len(raw), f"{key} truncated ICO")
    else:
        raise ValueError(f"{key} unsupported image format")


def check_logo(key, info, path):
    require(isinstance(info, dict) and FIELDS <= info.keys() <= FIELDS | {"plate", "note", "artwork", "asset"},
            f"{key} invalid logo metadata")
    require(info["format"] in FORMATS, f"{key} invalid format")
    require(info["usage"] == "identification" and source_url(info["source"]), f"{key} invalid source or usage")
    require(info.get("plate", "none") in {"none", "light", "dark"}, f"{key} invalid plate")
    if "artwork" in info:
        require(info["artwork"] in {"readme", "host", "provider", "venue"} and info.get("note"), f"{key} invalid artwork evidence")
    reviewed = date.fromisoformat(info["reviewed"])
    require(reviewed <= datetime.now(ZoneInfo("Asia/Almaty")).date(), f"{key} future review")
    require(path.is_file() and not path.is_symlink(), f"{key} missing local file")
    raw = path.read_bytes()
    validate_image(raw, info["format"], key)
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
    sprite = ET.parse(ASSETS / "icons.svg")
    glyphs = {node.get("id") for node in sprite.findall("{http://www.w3.org/2000/svg}symbol") if len(node)}
    require(set(defaults.values()) | set(topics.values()) <= glyphs, "Unknown pictogram")
    missing = ids - logos.keys() - topics.keys()
    require(not missing, f"Choose a reviewed logo or topic for {sorted(missing)}")
    used = set()
    for record in records:
        key, group = record["id"], record["group"]
        icon = {"symbol": topics.get(key, defaults[group])}
        if key in logos:
            meta = logos[key]
            ext = meta.get("format")
            require(ext in FORMATS, f"{key} invalid format")
            asset = meta.get("asset", key)
            if "asset" in meta or meta.get("artwork") == "venue":
                require(group == "publications" and meta.get("artwork") == "venue" and
                        re.fullmatch("[a-z0-9-]+", asset), f"{key} invalid shared venue mark")
            path = root / group / f"{asset}.{ext}"
            check_logo(key, meta, path)
            used.add(path)
            icon.update(src=f"assets/marks/{group}/{path.name}", plate=meta.get("plate", "none"))
            if "artwork" in meta:
                icon["artwork"] = meta["artwork"]
        record["icon"] = icon
    files = {path for path in root.rglob("*") if path.is_file() and not path.name.startswith(".")}
    require(files == used, f"Unregistered logo files {files - used}")


def coverage(data):
    """Count displayed artwork and list every record using a topic illustration."""
    groups = {key: {"logos": 0, "topics": 0} for key in GROUPS}
    badges = {key: {"flags": 0, "platforms": 0, "hosts": 0} for key in GROUPS}
    topics = {}
    for row in data["records"]:
        group = groups[row["group"]]
        for badge, field in (("flags", "countryCode"), ("platforms", "variants"), ("hosts", "extensionHosts")):
            badges[row["group"]][badge] += bool(row["details"].get(field))
        if "src" in row["icon"]:
            group["logos"] += 1
        else:
            group["topics"] += 1
            topics[row["id"]] = row["icon"]["symbol"]
    total = len(data["records"])
    return {"version": data["version"], "total": total, "logos": total - len(topics),
            "topics": topics, "groups": groups, "badges": badges}


def topic_review(records, decisions):
    """Keep intentional reference symbols distinct from missing product artwork."""
    topics = {row["id"] for row in records if "src" not in row["icon"]}
    require(topics == decisions.keys(), "Artwork review must cover exactly the topic records")
    for key, reason in decisions.items():
        require(isinstance(reason, str) and reason.startswith(("Reference — ", "Pending — "))
                and reason.split(" — ", 1)[1].strip(), f"Missing artwork decision for {key}")
    return sum(reason.startswith("Pending — ") for reason in decisions.values())


def report(data):
    stats = coverage(data)
    decisions = read_yaml("reports/artwork-review.yaml")
    pending = topic_review(data["records"], decisions)
    lines = ["# Catalog icon coverage", "",
             "<!-- Generated by python -m scripts.icons --write -->", "",
             f"Version {stats['version']} has {stats['total']} records. "
             f"{stats['logos']} use project images and {len(stats['topics'])} use topic symbols.", "",
             "See the [source registry](../data/icons.yaml) and [review notes](../web/ASSETS.md). "
             "The [research queue](../TODO.md) tracks identity and resolution questions.", "",
             "| Group | Product or project images | Topic symbols | Total |", "| --- | ---: | ---: | ---: |"]
    for slug, counts in stats["groups"].items():
        lines.append(f"| {GROUPS[slug]} | {counts['logos']} | {counts['topics']} | {sum(counts.values())} |")
    lines += ["", "## Badge coverage", "",
              "Counts are records with evidence. A record may have several badges. "
              "Only some resources have applicable platforms or extension hosts.", "",
              "| Group | Country flags | Platform badges | Extension hosts |", "| --- | ---: | ---: | ---: |"]
    for slug, counts in stats["badges"].items():
        lines.append(f"| {GROUPS[slug]} | {counts['flags']} | {counts['platforms']} | {counts['hosts']} |")
    hosts = [r for r in data["records"] if r["icon"].get("artwork") == "host"]
    if hosts:
        lines += ["", f"{len(hosts)} in-app browser images identify the host application."]
    covers = [r["name"] for r in data["records"] if r["icon"].get("artwork") == "readme"]
    if covers:
        lines += ["", f"Project images include {len(covers)} README illustrations for "
                  + ", ".join(covers) + ". Separate logos remain unverified."]
    lines += ["", "## Records using symbols", "",
              f"{pending} await project artwork. {len(decisions) - pending} use reference symbols by design. "
              "Each source link opens the catalogued resource.", "",
              "| Record | Catalog type | Symbol | Decision | Source |", "| --- | --- | --- | --- | --- |"]
    for row in data["records"]:
        if row["id"] in stats["topics"]:
            link = f"https://browsers.osintech.dev/#resource/{row['id']}"
            lines.append(f"| [{row['name']}]({link}) | {row['category']} | `{row['icon']['symbol']}` "
                         f"| {decisions[row['id']]} | [Source]({row['website']}) |")
    return "\n".join(lines) + "\n"


def main():
    import argparse
    from scripts.portal import dataset

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the Markdown report")
    args = parser.parse_args()
    path = ROOT / "reports/icon-coverage.md"
    data = dataset()
    body = report(data)
    if args.write:
        path.write_text(body, encoding="utf-8")
    require(path.read_text(encoding="utf-8") == body, "Run python -m scripts.icons --write")
    print(body.splitlines()[4])


if __name__ == "__main__":
    main()
