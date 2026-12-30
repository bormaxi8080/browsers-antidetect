"""Read public English directory metadata only. No redirects or asset requests."""
from datetime import date
from html.parser import HTMLParser
import json
import re
import subprocess
import time
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

BASE = "https://crawlroute.com/"
AGENT = "BrowsersCatalogDiscovery/1.0"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class Directory(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards = {}
        self.active = None
        self.domain = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").split()
        if tag == "article" and "tool-card" in classes:
            key = a["data-id"]
            if self.active or key in self.cards or not SLUG.fullmatch(key):
                raise ValueError(f"Unexpected or repeated card: {key}")
            if a["data-open"] not in ("true", "false") or not a["data-name"].strip():
                raise ValueError(f"Incomplete card: {key}")
            self.active = key
            self.cards[key] = dict(id=key, name=a["data-name"].strip(),
                                   category=a["data-category"], domain="",
                                   open_source_claim=a["data-open"] == "true")
        if self.active and tag == "span" and "tool-domain" in classes:
            self.domain = True

    def handle_data(self, text):
        if self.domain:
            self.cards[self.active]["domain"] += text.strip()

    def handle_endtag(self, tag):
        if tag == "span":
            self.domain = False
        if tag == "article" and self.active:
            if not self.cards[self.active]["domain"]:
                raise ValueError(f"Missing domain: {self.active}")
            self.active = None


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.main = False
        self.links = set()

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.main = True
        if tag == "footer":
            self.main = False
        if self.main and tag == "a":
            link = dict(attrs).get("href") or ""
            url = urlsplit(link)
            if (url.scheme == "https" and url.hostname and not url.username
                    and url.hostname != "crawlroute.com" and not url.hostname.endswith(".crawlroute.com")):
                self.links.add(link)

    def handle_endtag(self, tag):
        if tag == "main":
            self.main = False


def download(path):
    # curl does not follow redirects. Check status before interpreting the body.
    result = subprocess.check_output([
        "curl", "-q", "-sS", "--max-time", "25", "--max-filesize", "2000000",
        "--proto", "=https", "-A", AGENT, "-w", "%{http_code}", BASE + path])
    if result[-3:] != b"200":
        raise ValueError(f"HTTP {result[-3:].decode()} on {path}. Stopping refresh.")
    return result[:-3].decode("utf-8")


def collect(fetch=download, pause=time.sleep):
    robots = RobotFileParser()
    robots.parse(fetch("robots.txt").splitlines())
    interval = max(2, robots.crawl_delay(AGENT) or 0)
    rate = robots.request_rate(AGENT)
    if rate:
        interval = max(interval, rate.seconds / rate.requests)

    def read(path):
        if not robots.can_fetch(AGENT, BASE + path):
            raise ValueError(f"Disallowed path: {path}")
        pause(interval)
        return fetch(path)

    directory = Directory()
    directory.feed(read(""))
    directory.close()
    if not directory.cards or directory.active:
        raise ValueError("Incomplete directory")
    sitemap = ElementTree.fromstring(read("sitemap.xml"))
    paths = set()
    for loc in sitemap.findall(".//{*}loc"):
        match = re.fullmatch(re.escape(BASE) + r"tools/([a-z0-9-]+)/", loc.text or "")
        if match:
            paths.add(match[1])
    if not paths or paths - directory.cards.keys():
        raise ValueError("Reconcile sitemap and directory before refreshing")
    for key in sorted(paths):
        path = f"tools/{key}/"
        refs = References()
        refs.feed(read(path))
        refs.close()
        if not refs.links:
            raise ValueError(f"No external references for {key}")
        directory.cards[key].update(detail=BASE + path, references=sorted(refs.links))
    return dict(source=BASE, observed=date.today().isoformat(),
                cards=sorted(directory.cards.values(), key=lambda card: card["id"]))


if __name__ == "__main__":
    from pathlib import Path
    target = Path(__file__).resolve().parents[2] / "data/discovery/crawlroute.json"
    snapshot = collect()
    if target.exists():
        before = {c["id"] for c in json.loads(target.read_text())["cards"]}
        missing = before - {c["id"] for c in snapshot["cards"]}
        if missing:
            raise SystemExit(f"Review missing cards before replacing snapshot: {sorted(missing)}")
    temp = target.with_suffix(".tmp")
    temp.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n")
    temp.replace(target)
    print(f"Collected {len(snapshot['cards'])} entries")
