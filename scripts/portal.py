"""Assemble the public Pages artifact from a clean Zensical build and reviewed data."""
import csv
from collections import Counter
from datetime import date
from html import unescape
import json
from pathlib import Path
import re
import shutil
import tempfile
from urllib.parse import unquote

from scripts import backlog, database, privacy, release_calendar, history, ownership, profiles, catalog, channels, icons, quality, public_api, release_events
from scripts.discovery import directories
from scripts.directory import publish_directory, social_preview

ROOT = catalog.ROOT
SITE = ROOT / "site"
WEB = ROOT / "web"
DIST = ROOT / "dist"
FIELDS = "id name group category summary website github publisher model license engine variants channels storage status reviewed releases guide advisory advisoryType homepage repositoryScope licenseNote quality lifecycle supportNote supportSource country countryCode countryBasis countryEntity countrySource countryReviewed extensionHosts".split() + list(catalog.IAB_FIELDS) + list(catalog.DEVICE_FIELDS) + list(catalog.CAPTURE_FIELDS) + list(catalog.EXTRACTION_FIELDS) + list(catalog.HTTP_FIELDS) + ['fieldStatus', 'access', 'extensionPackages', 'automationConfigs']


def route(article):
    stem = Path(article).relative_to("docs").with_suffix("").as_posix()
    return "guide/" if stem == "index" else f"guide/{stem}/"


def attach_packages(records, packages):
    """Bind dated package declarations only to their documented host."""
    rows = {r["id"]: r for r in records if r["group"] == "extensions"}
    seen = set()
    for key, editions in packages.items():
        catalog.require(key in rows and editions, f"Unknown or empty extension {key}")
        for host, entry in editions.items():
            tag = f"{key} {host}"
            catalog.require(host in rows[key]["details"]["extensionHosts"], tag)
            identity = entry["identifier"]
            catalog.require(identity and (host, identity) not in seen, tag)
            seen.add((host, identity))
            if host == "Chrome":
                catalog.require(re.fullmatch("[a-p]{32}", identity) and
                                entry["listing"] == "https://chromewebstore.google.com/detail/" + identity, tag)
            elif entry["distribution"] == "GitHub":
                catalog.require(entry["listing"].startswith(rows[key]["github"] + "/releases/tag/"), tag)
            else:
                catalog.require(entry["listing"] == "https://addons.mozilla.org/en-US/firefox/addon/" +
                                entry["slug"] + "/", tag)
            catalog.require(entry["policy"] is None or catalog.source_url(entry["policy"]), tag)
            catalog.require(entry["version"] and entry["manifest"] in (2, 3) and
                            re.fullmatch("[0-9a-f]{64}", entry["sha256"]) and
                            date.fromisoformat(entry["reviewed"]), tag)
            for field in ("required", "optional", "requiredHosts", "optionalHosts"):
                values = entry[field]
                catalog.require(isinstance(values, list) and all(isinstance(v, str) and v and
                                field.endswith("Hosts") == ("://" in v or v == "<all_urls>")
                                for v in values), tag)
        rows[key]["extensionPackages"] = editions


def attach_automation(records, matrix, as_of):
    """Keep interfaces and compatibility scoped to one deployment."""
    rows = {r["id"]: r for r in records if r["group"] in {"automation", "cloud-browsers"}}
    catalog.require(matrix.keys() == rows.keys(), "Check automation configuration coverage")
    for key, configs in matrix.items():
        row = rows[key]
        sources = [row["website"], *row["details"].get("sources", [])]
        catalog.require(isinstance(configs, list) and configs, key)
        for config in configs:
            catalog.require(config.keys() == {"deployment", "interfaces", "compatibility", "source", "reviewed"}
                            and config["deployment"] in {"Local", "Hosted", "Self-hosted", "Historical",
                                                         "Specification", "Reference"}
                            and config["source"] in sources and catalog.plain(config["compatibility"])
                            and date.fromisoformat(config["reviewed"]) <= as_of, key)
            tags = config["interfaces"]
            catalog.require(isinstance(tags, list) and tags and all(map(catalog.plain, tags))
                            and len(tags) == len(set(tags)), key)
        row["automationConfigs"] = configs


def dataset():
    groups, _ = catalog.load_catalog()
    records = []
    for slug, label in catalog.GROUPS.items():
        for row in groups[label]:
            records.append(dict(row, group=slug, guide=route(row["article"])))
    attach_packages(records, json.loads((ROOT / "data/extension-packages.json").read_text()))
    icons.assign(records)
    for record in records:
        record["quality"] = quality.assess(record)
    evidence = json.loads((ROOT / "data/evidence.json").read_text())
    catalog.require(evidence.keys() <= {r["id"] for r in records}, "Unknown field evidence ID")
    for r in records:
        refs = {"website": r["website"], **evidence.get(r["id"], {})}
        for field, url in refs.items():
            catalog.require(r["quality"].get(field) == "Documented" and
                            url in [r["website"], *r["details"].get("sources", [])],
                            f"Check field evidence for {r['id']} {field}")
        r["fieldSources"] = refs
    log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    history = [{"version": v, "url": url, "date": day} for v, url, day in
               re.findall(r"^## \[([\d.]+)\]\((https://[^)]+)\) · ([\d-]+)", log, re.M)]
    version = (ROOT / "VERSION").read_text().strip()
    catalog.require(history and history[0]["version"] == version, "Missing release history")
    as_of = date.fromisoformat(history[0]["date"])
    attach_automation(records, json.loads((ROOT / "data/automation-configs.json").read_text()), as_of)
    profiles.attach_access(records, json.loads((ROOT / "data/access.json").read_text()), as_of)
    privacy.attach(records, as_of)
    profiles.attach(records, json.loads((ROOT / "data/profile-facts.json").read_text()), as_of)
    conflicts = json.loads((ROOT / "data/field-conflicts.json").read_text())
    catalog.require(conflicts.keys() <= {r["id"] for r in records}, "Unknown conflict ID")
    for row in records:
        refs = conflicts.get(row["id"], {})
        row["fieldStatus"] = quality.field_status(row, as_of, refs)
        if refs:
            row["conflictSources"] = refs
    baseline = None
    trend = []
    changes = []
    for path in sorted((ROOT / "reports").glob("*/catalog-*.json"), reverse=True):
        snapshot = json.loads(path.read_text())
        if snapshot["version"] == history[1]["version"]:
            baseline = snapshot.copy()
        trend.append(dict(version=snapshot["version"], date=snapshot["date"],
                          resources=snapshot["after"], documented=sum(map(len, snapshot.pop("documented").values()))))
        changes.append(snapshot)
    changes.sort(key=lambda item: tuple(map(int, item["version"].split("."))), reverse=True)
    catalog.require(baseline is not None, "Missing previous release coverage snapshot")
    return {"backlog": backlog.compile_register(records, version, as_of, trend),
            "audit": quality.audit(records, baseline, version, as_of), "changes": changes, "schema": 1, "version": version, "groups": catalog.GROUPS, "history": history,
            "columns": FIELDS, "records": records, "directories": directories.load({r["id"]: r for r in records})}


def statistics(data):
    records = data["records"]
    return {"version": data["version"], "total": len(records),
            "repositories": sum(bool(r["github"]) for r in records),
            "variants": sum(bool(r["details"].get("variants")) for r in records),
            "groups": Counter(r["group"] for r in records),
            "status": Counter(r["status"] for r in records)}


def cell(value):
    if value is None:
        return ""
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) else value


def write_csv(records, stream):
    writer = csv.writer(stream, quoting=csv.QUOTE_ALL)
    writer.writerow(FIELDS)
    for row in records:
        values = row | row["details"]
        writer.writerow([cell(values.get(field)) for field in FIELDS])


def clean_text(markup):
    return " ".join(unescape(re.sub("<[^>]*>", " ", markup)).split())


def search_sections(items, pages):
    labels = {route(p): label for p, label in pages.items()}
    sections, found = [], set()
    for item in items:
        href = "guide/" + item["location"]
        page = href.split("#")[0]
        found.add(page)
        sections.append({"href": href, "page": labels[page], "title": clean_text(item["title"]),
                         "text": clean_text(item["text"])})
    catalog.require(found == labels.keys(), f"Unindexed pages {labels.keys() - found}")
    return sections


def write_json(target, value):
    target.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")



def graph(markdown):
    """Read the named edges in our documented Mermaid subset. Fail on new syntax."""
    block = markdown.split("```mermaid\nflowchart LR\n", 1)[1].split("```", 1)[0]
    names, edges = {}, []
    node = r"(\w+)(?:\[([^\]]+)\])?"
    for line in block.strip().splitlines():
        match = re.fullmatch(node + r" -->\|([^|]+)\| " + node, line.strip())
        catalog.require(match, f"Unsupported diagram edge {line}")
        left, first, verb, right, second = match.groups()
        if first:
            names[left] = first
        if second:
            names[right] = second
        edges.append((left, verb, right))
    return [[names.get(a, a), verb, names.get(b, b)] for a, verb, b in edges]


def events(markdown):
    items = []
    for line in markdown.splitlines():
        if not line.startswith("| ") or line.startswith(("| Date ", "| ---")):
            continue
        day, event, meaning = (c.strip() for c in line.strip("|").split("|"))
        link = re.search(r"\[([^\]]+)\]\(([^)]+)\)", event)
        catalog.require(link, f"Missing timeline citation {day}")
        title, url = link.groups()
        if not url.startswith("https://"):
            catalog.require(url in {"graveyard.md", "ownership.md"}, f"Invalid timeline source {url}")
            url = route("docs/browsers/" + url)
        items.append({"date": day, "event": event.replace(link.group(), title), "url": url, "note": meaning})
    catalog.require(items, "Missing timeline")
    return items


def validate_dna(edges, records):
    groups = {r["id"]: r["group"] for r in records}
    seen = set()
    for edge in edges:
        pair = parent, child = edge["parent"], edge["child"]
        kind = edge["kind"]
        if kind == "fork" and parent == "webkit":
            valid = child == "blink" and {parent, child} <= groups.keys()
        elif kind in {"base", "fork", "edition", "successor", "replacement"}:
            valid = groups.get(parent) == groups.get(child) == "browsers"
        elif kind in {"engine", "runtime"}:
            components = {"engine": {"webkit", "blink", "gecko"},
                          "runtime": {"spidermonkey", "javascriptcore", "v8"}}
            valid = parent in components[kind] and parent in groups and groups.get(child) == "browsers"
        elif kind == "integration":
            valid = groups.get(parent) in {"automation", "cloud-browsers"} and groups.get(child) == "automation"
        elif kind == "migration":
            valid = groups.get(parent) == groups.get(child) == "automation"
        elif kind == "target":
            valid = groups.get(parent) == "browsers" and groups.get(child) == "automation"
        else:
            valid = False
        catalog.require(valid and parent != child and pair not in seen,
                        f"Invalid browser relationship {pair}")
        catalog.require(catalog.plain(edge["scope"]) and catalog.source_url(edge["source"]),
                        f"Invalid evidence for {pair}")
        date.fromisoformat(edge["reviewed"])
        seen.add(pair)
    return edges


def tv_engines(records):
    rows = json.loads((ROOT / "data/tv-engines.json").read_text(encoding="utf-8"))
    profiles = {r["id"]: r["details"] for r in records if r["group"] == "device-browsers"}
    seen = set()
    for row in rows:
        d = profiles.get(row["profile"], {})
        key = row["platform"], row["version"]
        catalog.require(key not in seen and row["source"] in d.get("sources", [])
                        and any(row["platform"] in v["platforms"] for v in d["variants"])
                        and re.fullmatch(r"20[0-9]{2}(?:–20[0-9]{2})?", row["year"])
                        and catalog.plain(row["version"]) and catalog.plain(row["webEngine"])
                        and (row["browserException"] is None or catalog.plain(row["browserException"])),
                        f"Check TV engine scope for {key}")
        date.fromisoformat(row["reviewed"])
        seen.add(key)
    return sorted(rows, key=lambda row: (-int(row["year"][:4]), row["platform"]))


def dna_history(events, records, edges, organizations):
    """Keep date precision and attach corporate events only to reviewed product roles."""
    linked = {e[k] for e in edges for k in ("parent", "child")}
    ids = linked | {r["id"] for r in records if r["group"] == "browsers"}
    history = list(events)
    for row in records:
        launch = row.get("profileFacts", {}).get("Launch year")
        if row["id"] in ids and launch:
            history.append(dict(products=[row["id"]], date=launch["value"], kind="Launch milestone",
                                note=launch["scope"], source=launch["source"], reviewed=launch["reviewed"]))
    for rel in organizations["relationships"]:
        entity = organizations["entities"][rel["child"]]
        products = sorted(ids.intersection(entity["products"]))
        if products:
            for day, stage, text, source in rel["events"]:
                history.append(dict(products=products, date=day, kind=stage, note=text,
                                    source=source, reviewed=organizations["reviewed"], company=rel["child"]))
    seen = set()
    for item in history:
        day, products = item["date"], item["products"]
        catalog.require(isinstance(products, list) and products and len(set(products)) == len(products)
                        and set(products) <= ids, "Invalid DNA event products")
        catalog.require(re.fullmatch(r"[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?", day)
                        and date.fromisoformat(day + {4: "-01-01", 7: "-01", 10: ""}[len(day)])
                        <= date.fromisoformat(item["reviewed"]), "Invalid DNA event date")
        catalog.require(catalog.source_url(item["source"]) and catalog.plain(item["kind"])
                        and catalog.plain(item["note"]), "Invalid DNA event evidence")
        for product in products:
            key = product, day, item["kind"]
            catalog.require(key not in seen, "Duplicate DNA event")
            seen.add(key)
    return sorted(history, key=lambda e: e["date"])


def ecosystem(records=None):
    def article(slug):
        return (ROOT / "docs/browsers" / (slug + ".md")).read_text(encoding="utf-8")

    edges = json.loads((ROOT / "data/dna.json").read_text(encoding="utf-8"))
    if records is None:
        records = dataset()["records"]
    organizations = ownership.load(records)
    archive = history.load(records, events(article("timeline")), organizations)
    return {"organizations": organizations, "graveyard": archive["entries"], "historyReviewed": archive["reviewed"],
            "dnaHistory": dna_history(catalog.read_yaml("data/dna-history.json"), records, edges, organizations),
            "releaseEvents": release_events.load(records), "dna": validate_dna(edges, records), "tv": tv_engines(records),
            "family": graph(article("family-tree")), "ownership": graph(article("ownership")),
            "timeline": archive["timeline"]}


def assemble(out):
    data = dataset()
    pages = catalog.navigation()
    shutil.copytree(SITE, out / "guide", ignore=shutil.ignore_patterns("*.pyc", "__pycache__", ".*"))
    # Reuse the catalog switcher on every generated guide page.
    home = (WEB / "index.html").read_text(encoding="utf-8")
    preview = social_preview(home)
    switcher = re.search(r'<div class="os-network".*?</div>', home, re.S).group()
    styles = (WEB / "styles.css").read_text(encoding="utf-8")
    (out / "network.css").write_text(styles[styles.index("/* OSINTech project navigation"):], encoding="utf-8")
    # Keep the published catalog and guide in a single root sitemap.
    from xml.etree import ElementTree as ET
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", ns)
    tree = ET.parse(out / "guide/sitemap.xml")
    entry = ET.SubElement(tree.getroot(), f"{{{ns}}}url")
    ET.SubElement(entry, f"{{{ns}}}loc").text = "https://browsers.osintech.dev/"
    tree.write(out / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    shutil.copyfile(WEB / "robots.txt", out / "robots.txt")
    beacon = re.search(r"<script>\s*if \(location.origin.*?</script>", home, re.S).group()
    anchors = {}
    for path in pages:
        page = out / route(path) / "index.html"
        html = page.read_text(encoding="utf-8")
        html = html.replace("</head>", preview + "\n" + beacon + "</head>", 1)
        # Preserve repository links without the theme's live stars/releases API calls.
        html = html.replace(' data-md-component="source"', "")
        anchors[route(path)] = set(re.findall(r' id="([^"]+)"', html))
        marker = '<div class="md-header__title"'
        catalog.require(marker in html, f"Missing guide header in {path}")
        back = "../" * len(page.parent.relative_to(out).parts)
        html = html.replace("</head>", f'<link rel="stylesheet" href="{back}network.css"></head>', 1)
        if path == "docs/research/glossary.md":
            for asset in ("glossary.js", "glossary.css"):
                shutil.copyfile(WEB / asset, page.parent / asset)
            html = html.replace("</head>", '<link rel="stylesheet" href="glossary.css">'
                                '<script type="module" src="glossary.js"></script></head>', 1)
        html = html.replace("</main>", "</main>" + switcher, 1)
        link = f'<a class="md-header__button" style="font-size:.72rem" href="{back}">← Catalog</a>'
        badge = (f'<a class="os-coffee" href="https://buymeacoffee.com/osintech" target="_blank" '
                 f'rel="noopener noreferrer" style="display:flex;align-items:center;justify-content:center;min-height:44px">'
                 f'<img src="{back}assets/buy-me-a-coffee.svg" width="150" height="36" alt="Buy Me a Coffee"></a>')
        html = html.replace("</header>", badge + "</header>", 1)
        page.write_text(html.replace(marker, link + marker, 1), encoding="utf-8")

    downloads = out / "downloads"
    downloads.mkdir()
    write_json(downloads / "catalog.json", data)
    write_json(downloads / "backlog.json", data["backlog"])
    write_json(downloads / "privacy.json", privacy.export(data["records"]))
    write_json(downloads / "directories.json", data["directories"])
    write_json(downloads / "changes.json", data["changes"])
    write_json(downloads / "quality.json", quality.summary(data["records"]) | {"audit": data["audit"]})
    write_json(downloads / "statistics.json", statistics(data))
    write_json(downloads / "icon-coverage.json", icons.coverage(data))
    with (downloads / "catalog.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        write_csv(data["records"], stream)
    for slug in data["groups"]:
        shutil.copyfile(ROOT / "data" / f"{slug}.yaml", downloads / f"{slug}.yaml")
    for name in ("references.bib", "references.ris", "references.csl.json"):
        shutil.copyfile(ROOT / "docs/research" / name, downloads / name)
    index = json.loads((SITE / "search.json").read_text(encoding="utf-8"))
    sections = search_sections(index["items"], pages)
    for section in sections:
        path, _, fragment = section["href"].partition("#")
        catalog.require(not fragment or unquote(fragment) in anchors[path], f"Missing anchor {section['href']}")
    write_json(out / "sections.json", sections)
    network = ecosystem(data["records"])
    from scripts.family_tree import build as build_family
    network["tree"] = build_family(network, data["records"], date.fromisoformat(data["history"][0]["date"]))
    write_json(downloads / "family-tree.json", dict(version=data["version"], **network["tree"]))
    from scripts.world_map import build as build_map
    network["world"] = build_map(data["records"], network["organizations"], date.fromisoformat(data["history"][0]["date"]))
    write_json(downloads / "world-map.json", dict(version=data["version"], items=network["world"]["items"]))
    network["releases"] = json.loads((ROOT / "data/channels.json").read_text())
    write_json(downloads / "history.json", {k: network[k] for k in ("timeline", "graveyard", "historyReviewed")})
    write_json(downloads / "dna.json", {key: network[key] for key in ("dna", "dnaHistory")})
    write_json(downloads / "ownership.json", network["organizations"])
    write_json(downloads / "tv-engines.json", network["tv"])
    write_json(downloads / "release-events.json", network["releaseEvents"])
    write_json(downloads / "releases.json", network["releases"])
    channels.syndicate(network["releases"], downloads)
    network["releaseCalendar"] = release_calendar.publish(downloads, data["records"], network)
    write_json(downloads / "release-calendar.json", network["releaseCalendar"])
    write_json(out / "ecosystem.json", network)
    public_api.publish(out, data, network, statistics(data))
    for name in ("index.html", "manifest.webmanifest", "sw.js", "offline.js", "brand.svg", "styles.css", "catalog.js", "compare.js", "workspace.js", "workspace-view.js", "world.js", "family.js", "app.js", "ecosystem.js"):
        shutil.copyfile(WEB / name, out / name)
    shutil.copytree(WEB / "assets", out / "assets")
    database.publish(out, data)
    publish_directory(out, data)
    from scripts.offline import publish as publish_offline
    publish_offline(out, data["version"])
    (out / ".nojekyll").touch()
    from scripts.verify_pages import verify

    def local(path):
        target = out / path
        if target.is_dir():
            target /= "index.html"
        return target.read_text(encoding="utf-8")

    verify(data["version"], local)
    print(f"Prepared {len(data['records'])} resources and {len(sections)} sections across {len(pages)} pages.")


def main():
    # A failed build must leave a previous usable preview intact.
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        out = Path(tmp)
        assemble(out)
        if DIST.exists():
            catalog.require((DIST / ".nojekyll").is_file(), "Refusing to overwrite unrelated dist/")
            shutil.rmtree(DIST)
        out.rename(DIST)


if __name__ == "__main__":
    main()
