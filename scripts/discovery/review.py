"""Offline comparison. No external input becomes a catalog entry."""
import argparse
from collections import Counter
from html import escape
import json
import re
from urllib.parse import urlsplit

from scripts.catalog import ROOT, load_catalog
from .crawlroute import BASE, SLUG

DATA = ROOT / "data/discovery"
REPORT = ROOT / "reports/discovery/crawlroute.md"
SHARED = {"github.com", "gitlab.com", "pypi.org", "npmjs.com", "developer.mozilla.org"}
# Only apply a manual decision while both the source identity and target match.
COVERED = {
    "playwright": ("Playwright", "playwright.dev", "playwright", "https://playwright.dev/docs/browsers"),
    "playwright-python": ("Playwright Python documentation", "playwright.dev", "playwright-python",
                          "https://github.com/microsoft/playwright-python"),
    "context-dev": ("Context.dev", "context.dev", "context-dev", "https://www.context.dev/"),
    "scrapegraphai": ("ScrapeGraphAI", "scrapegraphai.com", "scrapegraphai-api", "https://scrapegraphai.com/"),
    "readability": ("Mozilla Readability", "github.com", "readability", "https://github.com/mozilla/readability"),
    "selenium": ("Selenium", "selenium.dev", "selenium-webdriver", "https://www.selenium.dev/documentation/webdriver/"),
}
GUIDE = {
    "mdn-http": ("MDN · HTTP Guide", "developer.mozilla.org"),
    "mdn-selectors": ("MDN · CSS selectors", "developer.mozilla.org"),
    "robots-rfc": ("Robots protocol specification", "rfc-editor.org"),
}
GUIDE_PATH = "docs/extraction/http-data.md#when-a-page-needs-more-work"
RELATED = {
    "context-dev": ("blood-browser", "Service versus browser project"),
    "scrapegraphai": ("scrapegraphai", "Hosted API versus library"),
    "scrapy-tutorial": ("scrapy", "Tutorial"),
}


def norm(value):
    return "".join(c for c in value.casefold() if c.isalnum())


def host(url):
    return (urlsplit(url or "").hostname or "").removeprefix("www.")


def repo(url):
    if host(url) == "github.com":
        parts = urlsplit(url).path.strip("/").casefold().split("/")
        if len(parts) >= 2 and all(parts[:2]):
            return "/".join(parts[:2]).removesuffix(".git")


def compare(card, records):
    key = card["id"]
    if (card.get("category") == "learn"
            and GUIDE.get(key) == (card["name"], card["domain"])):
        return "guide", [], "Field guide reference"
    if key in COVERED:
        name, domain, target, source = COVERED[key]
        if (card["name"], card["domain"]) == (name, domain) and records.get(target, {}).get("website") == source:
            scope = {"playwright": "Framework", "playwright-python": "Python binding",
                     "selenium": "WebDriver scope", "readability": "Mozilla library"}.get(key, "Hosted service")
            return "covered", [target], f"{scope} reviewed against {source}"
    if key in RELATED and (key not in COVERED or COVERED[key][2] not in records):
        target, reason = RELATED[key]
        if target not in records:
            raise ValueError(f"Missing editorial target {target}")
        return "related", [target], reason
    domain = host("https://" + card["domain"])
    names = {norm(card["name"]), norm(key)}
    repos = {repo(x) for x in card.get("references", [])} - {None}
    matches = {}
    for rid, row in records.items():
        urls = [row["website"], row.get("github"), row["details"].get("homepage")]
        signals = []
        if names & {norm(rid), norm(row["name"])}:
            signals.append("name/id")
        if domain and domain not in SHARED and domain in map(host, urls):
            signals.append("domain")
        if repos.intersection(map(repo, urls)):
            signals.append("repository")
        if signals:
            matches[rid] = signals
    if not matches:
        return "candidate", [], "No match"
    ids = sorted(matches)
    if len(ids) == 1 and len(matches[ids[0]]) >= 2:
        return "likely", ids, " + ".join(matches[ids[0]])
    return "review", ids, ", ".join(f"{i} ({' + '.join(matches[i])})" for i in ids)


def classify(snapshot, records):
    rows = []
    seen = set()
    for card in snapshot["cards"]:
        key = card["id"]
        if key in seen or not SLUG.fullmatch(key):
            raise ValueError(f"Invalid or repeated id {key}")
        seen.add(key)
        status, targets, reason = compare(card, records)
        rows.append(dict(id=key, status=status, targets=targets, reason=reason))
    return sorted(rows, key=lambda row: row["id"])


def cell(value):
    return re.sub(r"([\\|*_\[\]\x60])", r"\\\1", escape(" ".join(value.split())))


def report(snapshot, rows):
    cards = {card["id"]: card for card in snapshot["cards"]}
    counts = Counter(row["status"] for row in rows)
    lines = ["# CrawlRoute discovery", "",
             f"[Directory]({BASE}) · {snapshot['observed']} · {len(rows)} records",
             "", "See the [source metadata](../../data/discovery/crawlroute.json) and "
             "[decision rules](../../scripts/discovery/README.md). "
             "All matches require review. No products are imported.", ""]
    for status, title in [("covered", "Reviewed coverage"), ("likely", "Likely duplicates"), ("review", "Ambiguous matches"),
                          ("related", "Related resources"), ("guide", "Field guide references"),
                          ("candidate", "Unmatched candidates")]:
        lines.extend([f"## {title} ({counts[status]})", "",
                      "| Resource | Category | Display domain | Catalog IDs | Evidence |",
                      "| --- | --- | --- | --- | --- |"])
        for row in rows:
            if row["status"] == status:
                card = cards[row["id"]]
                name = cell(card["name"])
                if card.get("detail"):
                    name = f"[{name}]({BASE}tools/{card['id']}/)"
                reason = cell(row["reason"])
                if status == "guide":
                    reason = f"[{reason}](../../{GUIDE_PATH})"
                lines.append(f"| {name} | {cell(card['category'])} | {cell(card['domain'])} "
                             f"| {', '.join(row['targets']) or '—'} | {reason} |")
        lines.append("")
    return "\n".join(lines)


def outputs():
    snapshot = json.loads((DATA / "crawlroute.json").read_text())
    rows = classify(snapshot, load_catalog()[1])
    return {DATA / "candidates.json": json.dumps(rows, indent=2) + "\n",
            REPORT: report(snapshot, rows)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for path, content in outputs().items():
        if args.write:
            path.write_text(content)
        elif not path.exists() or path.read_text() != content:
            raise SystemExit(f"Refresh {path.name} with --write")
        print(path.relative_to(ROOT))
