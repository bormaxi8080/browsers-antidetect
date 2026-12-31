"""Generate crawlable catalog pages from the same data as the interactive view."""
from collections import defaultdict
from datetime import date
from scripts.curated_lists import load_collections
from scripts.catalog import CAPTURE_FIELDS, DEVICE_FIELDS, EXTRACTION_FIELDS, HTTP_FIELDS, IAB_FIELDS
from html import escape as esc
import json
import re
from xml.etree import ElementTree as ET


def link(path, name):
    return f'<a href="{esc(path)}">{esc(name)}</a>'


def facts(fields):
    rows = []
    for label, value in fields:
        if value:
            text = ", ".join(value) if isinstance(value, list) else value
            rows.append(f"<dt>{esc(label)}</dt><dd>{esc(text)}</dd>")
    return "<dl>" + "".join(rows) + "</dl>"


def social_preview(home):
    """Reuse the static catalog metadata for crawlers that do not run JavaScript."""
    return home.split("<!-- social preview -->", 1)[1].split("<!-- end social preview -->", 1)[0].strip()


def publish_directory(out, data):
    home = (out / "index.html").read_text(encoding="utf-8")
    preview = social_preview(home)
    network = re.search(r'<div class="os-network".*?</div>', home, re.S).group()
    beacon = re.search(r"<script>\s*if \(location.origin.*?</script>", home, re.S).group()
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", ns)
    tree = ET.parse(out / "sitemap.xml")
    seen = {node.text for node in tree.iter(f"{{{ns}}}loc")}

    def page(path, name, summary, body, category=None, record=False, collection=None):
        url = BASE + path
        if url in seen or not re.fullmatch(r"[a-z0-9/-]+/", path):
            raise ValueError(path)
        seen.add(url)
        folder = out / path
        folder.mkdir(parents=True, exist_ok=True)
        root = "../" * path.count("/")
        section = path.split("/")[0]
        section = "categories" if section == "resources" else section
        label = "Comparisons" if section == "compare" else section.title()
        trail = [(BRAND, ""), (label, section + "/")]
        if category:
            trail.append(category)
        if path == section + "/":
            trail.pop()
        nav = " / ".join(link(root + p, label) for label, p in trail)
        title = name + " · " + BRAND
        schema = {"@context": "https://schema.org", "@type": "WebPage" if record else "CollectionPage",
                  "name": name, "description": summary, "url": url, "inLanguage": "en",
                  "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": i, "name": label, "item": BASE + p}
                      for i, (label, p) in enumerate(trail + [(name, path)], 1)]}}
        if collection:
            schema["dateModified"] = collection["reviewed"]
            schema["mainEntity"] = {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i, "url": BASE + "resources/" + key + "/"}
                for i, key in enumerate(collection["items"], 1)]}
        metadata = json.dumps(schema).replace("<", "\\u003c")
        html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="no-referrer">
<title>{esc(title)}</title><link rel="canonical" href="{url}">
<meta name="description" content="{esc(summary)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(summary)}">
{preview}
<script type="application/ld+json">{metadata}</script>
<link rel="icon" href="{root}{ICON}"><link rel="stylesheet" href="{root}{CSS}">
{beacon}</head><body>{network}<main id="{MAIN}" class="directory">
<nav aria-label="Breadcrumb">{nav}</nav><h1>{esc(name)}</h1><p>{esc(summary)}</p>
{body}</main></body></html>"""
        (folder / "index.html").write_text(html, encoding="utf-8")
        entry = ET.SubElement(tree.getroot(), f"{{{ns}}}url")
        ET.SubElement(entry, f"{{{ns}}}loc").text = url

    rows_by_id = {r["id"]: r for r in data[ROWS]}
    collections = load_collections(rows_by_id, date.fromisoformat(data["history"][0]["date"]))
    memberships = defaultdict(list)
    resource_cards = {}
    for entry in collections:
        for key in entry["items"]:
            memberships[key].append(link("../../collections/" + entry["slug"] + "/", entry["title"]))
    related = comparisons(page, data)
    groups = defaultdict(list)
    for row in data[ROWS]:
        groups[row[FIELD]].append(row)
    cards = []
    for key in sorted(groups):
        rows = sorted(groups[key], key=lambda r: r["name"].casefold())
        label, slug, about, interactive = category_info(data, key)
        path = f"categories/{slug}/"
        cards.append(f'<article><h2>{link(slug + "/", label)} · {len(rows)}</h2><p>{esc(about)}</p></article>')
        entries = []
        for row in rows:
            rid = row["id"]
            summary, details = profile(data, row)
            details += profile_context(data, row)
            if related[rid]:
                details += "<h2>Comparisons</h2>" + " · ".join(related[rid])
            if memberships[rid]:
                details += "<h2>Collections</h2>" + " · ".join(memberships[rid])
            resource_cards[rid] = resource_card(data, row, summary)
            entries.append(resource_cards[rid])
            page(f"resources/{rid}/", row["name"], summary, details, (label, path), True)
        page(path, label, f"{len(rows)} entries. {about}",
             link("../../" + interactive, "Filter in the interactive catalog →") +
             '<div class="entries">' + "".join(entries) + '</div>')
    page("categories/", "Categories", INTRO,
         link('../compare/', 'Comparisons →') +
         '<div class="entries">' + "".join(cards) + '</div>')
    publish_collections(page, collections, rows_by_id, resource_cards, out)
    tree.write(out / "sitemap.xml", encoding="utf-8", xml_declaration=True)


BASE = "https://browsers.osintech.dev/"
BRAND = "Browser Catalog"
ICON, CSS, MAIN = "brand.svg", "styles.css", "main"
ROWS, FIELD = "records", "group"
INTRO = "Explore browser engines, profile management, automation, extensions and research publications."
NOTES = {
    "browsers": "Compare engines, platform editions and release channels for desktop and mobile browsers.",
    "automation": "Browse automation libraries and agents by supported browsers and source model.",
    "device-browsers": "Compare device browsers by platform, integration and model.",
    "in-app-browsers": "Explore how social and messaging apps open web links.",
    "cloud-browsers": "Explore hosted browsing environments and remote browser services.",
    "research-tools": "Find browser testing utilities, technical references and measurement projects.",
    "publications": "Browse papers and original research on browser privacy and measurement.",
    "extensions": "Find browser add-ons for collecting and organizing research.",
    "scraping": "Compare web data extraction frameworks, libraries and services.",
    "antidetect": "Review browser profile products, publishers and documented storage options.",
}


def category_info(data, key):
    return data["groups"][key], key, NOTES[key], "#catalog?group=" + key


def country(row, compact=False):
    d = row["details"]
    if not d.get("countryCode"):
        return ""
    label = esc(" · ".join([d["countryBasis"], d["countryEntity"], d["country"]]))
    alt = label if compact else ""
    flag = (f'<img class="country-flag" src="../../assets/flags/{esc(d["countryCode"])}.svg" '
            f'width="20" height="15" title="{label}" alt="{alt}">')
    if compact:
        return flag
    return (f'<p class="country-note">{flag} {label} · ' + link(d["countrySource"], "Source")
            + f' · Reviewed {esc(d["countryReviewed"])}</p>')


def extension_hosts(data, row, compact=False):
    hosts = row["details"].get("extensionHosts", [])
    if not hosts:
        return ""
    ids = {"Chrome": "google-chrome", "Firefox": "mozilla-firefox"}
    marks = {r["id"]: r["icon"].get("src") for r in data[ROWS]}
    title = "" if compact else "<strong>Extension browsers</strong>"
    parts = []
    for name in hosts:
        src = marks.get(ids[name])
        alt = name + " extension" if compact else ""
        icon = f'<img width="17" height="17" alt="{alt}" src="../../{esc(src)}">' if src else ""
        parts.append(f'<span title="{name} extension">{icon}{"" if compact and icon else name}</span>')
    return f'<div class="platforms hosts" role="group" aria-label="Extension browsers">{title}{"".join(parts)}</div>'


def platforms(row, compact=False):
    names = dict.fromkeys(name for v in row["details"].get("variants", []) for name in v["platforms"])
    if not names:
        return ""
    title = "" if compact else "<strong>Documented platforms</strong>"
    icons = []
    for name in names:
        label = esc(name)
        attrs = f'role="img" aria-label="{label}"' if compact else ""
        icons.append(f'<span title="{label}" {attrs}><svg aria-hidden="true">'
                     f'<use href="../../assets/platforms.svg#{label.replace(" ", "-")}"></use></svg>'
                     f'{" " if compact else label}</span>')
    return f'<div class="platforms" role="group" aria-label="Documented platforms">{title}{"".join(icons)}</div>'


def lifecycle(row):
    d = row["details"]
    if not d.get("lifecycle"):
        return ""
    badges = "".join(f'<span class="life-label" data-life="{esc(v)}">{esc(v)}</span>' for v in d["lifecycle"])
    return (f'<div class="life">{badges}</div><p class="life-note">{esc(d["supportNote"])} '
            + link(d["supportSource"], "Support evidence") + "</p>")


def advisory(row):
    note = row["details"].get("advisory")
    if not note:
        return ""
    ref = link("../../guide/research/privacy-advisories/#" + row["id"], "Evidence and scope")
    kind = esc(row["details"]["advisoryType"])
    return f'<div class="advisory" data-kind="{kind}"><strong>{kind}</strong> {esc(note)} {ref}</div>'


def profile_context(data, row):
    parts = []
    if row.get("access"):
        parts.append("<h2>Pricing &amp; access</h2><p>Selected offers. Check current terms with the provider.</p>")
        for plan in row["access"]:
            price = "Price unverified"
            if plan["amount"] == "0":
                price = "No charge"
            elif plan["amount"]:
                price = f'{plan["currency"]} {plan["amount"]} / {plan["unit"]}'
            parts.append("<h3>" + esc(plan["edition"]) + "</h3>")
            parts.append(facts([("Pricing", plan["pricing"]), ("Price", price), ("Billing", plan["billing"]),
                                ("Deployment", plan["deployment"]), ("Registration", plan["account"] or "Unverified"),
                                ("Payment card", plan["card"] or "Unverified"), ("Scope", plan["scope"])]))
            if "accountSource" in plan:
                parts.append(link(plan["accountSource"], "Account policy") + " · ")
            parts.append(link(plan["source"], "Provider terms") + " · Reviewed " + esc(plan["reviewed"]))
    if row.get("profileFacts"):
        states = [s for s in row.get("quality", {}).values() if s != "Not applicable"]
        if states:
            count = states.count("Documented")
            parts.append(f'<p><meter aria-label="Documented catalog fields" max="{len(states)}" '
                         f'value="{count}"></meter> {count}/{len(states)} fields documented</p>')
        parts.append("<h2>Product background</h2><dl>")
        for field, fact in row["profileFacts"].items():
            parts.append(f'<dt>{esc(field)}</dt><dd><strong>{esc(fact["value"])}</strong> · '
                         f'{esc(fact["scope"])} · {link(fact["source"], "Source")} · '
                         f'Reviewed {esc(fact["reviewed"])}</dd>')
        parts.append("</dl>")
    if row.get("alternatives"):
        parts.append(f'<h2>Alternatives to compare</h2><p>Same specialty · {esc(row["category"])}. '
                     'Check features and notices before choosing.</p><ul>')
        for item in row["alternatives"]:
            label = ", ".join(item["platforms"]) or "Specialty match only"
            parts.append("<li>" + link("../../resources/" + item["id"] + "/", item["name"])
                         + " · " + esc(label) + "</li>")
        parts.append("</ul>")
    history = [s for s in data.get("changes", []) if row["id"] in s["changes"]]
    if history:
        parts.append("<h2>Profile history</h2><p>Catalog edits by guide release date.</p><ul>")
        for s in history:
            change = s["changes"][row["id"]]
            label = " · ".join(filter(None, (s["date"], change["kind"], ", ".join(change["fields"]))))
            parts.append("<li>" + link("../../#changes", "v" + s["version"]) + " · " + esc(label) + "</li>")
        parts.append("</ul>")
    return "".join(parts)


def profile(data, row):
    d = row["details"]
    body = facts([("Category", row["category"]), ("Publisher", d.get("publisher")),
                  ("Engine", row["engine"]), ("Source model", d.get("model")),
                  ("Repository scope", d.get("repositoryScope")), ("Repository license", row["license"]),
                  ("License notes", d.get("licenseNote")), ("Channels", d.get("channels")),
                  ("Profile storage", d.get("storage")), ("Status", row["status"]),
                  ("Reviewed", row["reviewed"])])
    if row.get("citation"):
        c = row["citation"]
        people = [name + (" · " + org if org else "") for name, org in zip(c["authors"], c["affiliations"])]
        body += f"<h2>{esc(c['title'])}</h2>" + facts([
            ("Editors" if row["category"] == "Guidance" else "Authors", people),
            ("Venue", c["venue"]), ("Year", str(c["year"])), ("Editorial abstract", c["abstract"]),
            ("Methods", c["methods"]), ("Limitations", c["limitation"])])
        body += "<p>" + " · ".join(link(url, label) for url, label in [
            ("https://doi.org/" + c["doi"] if c["doi"] else None, c["doi"]),
            (c["fullText"], "Full text"), (c["code"], "Code"), (c["dataset"], "Dataset"),
            (c["artifact"] if c["artifact"] not in (c["code"], c["dataset"]) else None, "Materials")] if url) + "</p>"
        body += "<p>Related products for context · " + " · ".join(link("../" + k + "/", k) for k in c["related"]) + "</p>"
    if row.get("automationConfigs"):
        body += "<h2>Automation compatibility</h2>"
        for config in row["automationConfigs"]:
            body += facts([("Execution", config["deployment"]), ("Compatibility", config["compatibility"]),
                           ("Interfaces", config["interfaces"])])
            body += link(config["source"], "Source · " + config["reviewed"])
    if row.get("extensionPackages"):
        body += "<h2>Extension packages</h2><p>Declared permissions only. Actual use is unverified.</p>"
        for host, e in row["extensionPackages"].items():
            body += f"<h3>{esc(host)} · {esc(e['version'])} · MV{e['manifest']}</h3>"
            body += link(e["listing"], e["distribution"]) + " · "
            body += link(e["policy"], "Privacy policy") if e["policy"] else "Policy not verified"
            body += facts([("Identifier", e["identifier"]), ("Store slug", e.get("slug")),
                           ("Publisher", e["publisher"] or "Not verified"),
                           ("Required APIs", e["required"] or "None declared"),
                           ("Required hosts", e["requiredHosts"] or "None declared"),
                           ("Optional APIs", e["optional"] or "None declared"),
                           ("Optional hosts", e["optionalHosts"] or "None declared"),
                           ("Reviewed", e["reviewed"]), ("SHA-256", e["sha256"])])
    if d.get("getRedirects"):
        body += "<h2>HTTP client defaults</h2>" + facts([(label, d[k]) for k, label in HTTP_FIELDS.items()])
    if d.get("extractionWorkflow"):
        body += "<h2>Web extraction</h2>" + facts([(label, d[k]) for k, label in EXTRACTION_FIELDS.items()])
    if d.get("fullPage"):
        body += "<h2>Screenshot capabilities</h2>" + facts([(label, d.get(k)) for k, label in CAPTURE_FIELDS.items()])
    if d.get("deviceFamily"):
        body += "<h2>Device support</h2>" + facts([(label, d.get(k)) for k, label in DEVICE_FIELDS.items()])
    if d.get("hostApp"):
        body += "<h2>In-app browsing</h2>" + facts([(label, d.get(k)) for k, label in IAB_FIELDS.items()])
    links = [(d.get("homepage"), "Website ↗"), (row["website"], "Primary source · GitHub ↗" if row["github"] == row["website"] else "Primary source ↗"),
             (row["github"] if row["github"] != row["website"] else None, "GitHub ↗"),
             (d.get("releases") if d.get("releases") != row["website"] else None, "Releases ↗"), ("../../" + row["guide"], "Field guide"),
             ("../../#resource/" + row["id"], "Open and compare →")]
    body += " · ".join(link(path, label) for path, label in links if path)
    primary = {path for path, _ in links}
    sources = [url for url in d.get("sources", []) if url not in primary]
    if sources:
        body += "<h2>Supporting sources</h2><ol>" + "".join(
            f"<li>{link(url, url)}</li>" for url in sources) + "</ol>"
    if d.get("variants"):
        body += "<h2>Documented editions</h2>"
        for edition in d["variants"]:
            body += facts([("Platforms", edition["platforms"]), ("Engine", edition.get("engine")),
                           ("Runtime", edition.get("javascript"))])
    return d["summary"], country(row) + platforms(row) + extension_hosts(data, row) + lifecycle(row) + advisory(row) + body


def comparisons(page, data):
    records = {row["id"]: row for row in data[ROWS]}
    related = defaultdict(list)
    index = []
    for slug, (question, check, ids) in COMPARISONS.items():
        rows = [records[key] for key in ids]
        title = " vs ".join(row["name"] for row in rows)
        index.append(f'<article><h2>{link(slug + "/", title)}</h2><p>{esc(question)}</p></article>')
        cards = []
        for row in rows:
            rid = row["id"]
            related[rid].append(link("../../compare/" + slug + "/", title))
            summary, detail = profile(data, row)
            cards.append(f'<article><h2>{link("../../resources/" + rid + "/", row["name"])}</h2>'
                         f'<p>{esc(summary)}</p>{detail}</article>')
        page("compare/" + slug + "/", title, question,
             '<div class="entries">' + "".join(cards) + '</div><h2>What to check</h2><p>' +
             esc(check) + '</p>')
    page("compare/", "Comparisons", PURPOSE, '<div class="entries">' + "".join(index) + '</div>')
    return related


PURPOSE = "Compare browsers, test builds and automation tools by task, engine and platform."
COMPARISONS = {
    "chrome-vs-firefox-vs-safari": (
        "Which browser engines and platform editions belong in a cross-browser test?",
        "Pick the target operating systems first. Run the same page in each engine and record the browser version alongside any rendering difference.",
        ["google-chrome", "mozilla-firefox", "apple-safari"]),
    "playwright-vs-puppeteer-vs-selenium": (
        "Do you need WebKit coverage, a JavaScript integration or drivers for an existing test suite?",
        "For WebKit coverage, start with Playwright. Try Puppeteer for a JavaScript suite targeting Chrome and Firefox. Check Selenium against the drivers and language bindings already used in your project.",
        ["playwright", "puppeteer", "selenium-webdriver"]),
    "chrome-vs-chromium-vs-chrome-for-testing": (
        "Are you reproducing a bug in a fixed version, inspecting upstream code or testing the everyday browser?",
        "Use a versioned test build to reproduce a failure. Record the exact version and repeat on the target release before attributing the behavior to the upstream project.",
        ["google-chrome", "chromium", "chrome-for-testing"]),
    "brave-vs-librewolf": (
        "How do the browser base and privacy defaults differ?",
        "Compare the default settings in clean profiles. Record blocked requests and any broken page features before changing individual controls.",
        ["brave", "librewolf"]),
}

def mark(row, root):
    icon = row["icon"]
    if not icon.get("src"):
        return f'<svg class="mark" aria-hidden="true"><use href="{root}assets/icons.svg#{esc(icon["symbol"])}"></use></svg>'
    credit = {"venue": "Publication venue", "provider": "Provider", "host": "Host application",
              "readme": "Project README illustration"}.get(icon.get("artwork"), "")
    return (f'<img class="mark plate-{esc(icon.get("plate", ""))}" width="44" height="44" '
            f'alt="{credit}" src="{root}{esc(icon["src"])}">')


def resource_card(data, row, summary):
    ref = link("../../resources/" + row["id"] + "/", row["name"])
    return (f'<article><h2>{mark(row, "../../")}{ref}</h2>'
            f'<p>{esc(summary)}</p>{country(row, True)}{platforms(row, True)}'
            f'{extension_hosts(data, row, True)}{lifecycle(row)}{advisory(row)}</article>')


def publish_collections(page, entries, rows, cards, out):
    index = []
    for entry in entries:
        slug, title, ids = entry["slug"], entry["title"], entry["items"]
        reviewed = f'<time datetime="{entry["reviewed"]}">{entry["reviewed"]}</time>'
        count = f'{len(ids)} resources · Reviewed {reviewed}'
        marks = "".join(mark(rows[key], "../") for key in ids[:4])
        index.append(f'<article><div class="collection-marks">{marks}</div>'
                     f'<h2>{link(slug + "/", title)}</h2><p>{esc(entry["description"])}</p>'
                     f'<small>{count}</small></article>')
        body = f'<p>{count}</p><h2>Selection criteria</h2><p>{esc(entry["criteria"])}</p>'
        if slug == "osint-research-toolkit":
            body += link("../../guide/research/osint-browsers/", "Read the browser selection guide")
        for heading, members in entry.get("sections", {"Resources": ids}).items():
            body += f'<h2>{esc(heading)}</h2><div class="entries">'
            body += "".join(cards[key] for key in members) + "</div>"
        page("collections/" + slug + "/", title, entry["description"], body, collection=entry)
    page("collections/", "Collections", "Browse curated lists by task, engine and platform.",
         link("../downloads/collections.json", "Download collection membership (JSON)") +
         '<div class="entries">' + "".join(index) + "</div>")
    (out / "downloads/collections.json").write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")
