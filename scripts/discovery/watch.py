"""Report discovery leads without updating any reviewed file."""
import argparse
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import time
from urllib.error import HTTPError
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

from .crawlroute import AGENT, BASE, SLUG, Directory, References

DATA = Path(__file__).resolve().parents[2] / "data/discovery"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(path):
    if path not in ("", "robots.txt", "updates/", "sitemap.xml") and not re.fullmatch(
            rf"tools/{SLUG.pattern}/", path):
        raise ValueError("Unexpected path")
    request = Request(BASE + path, headers={"User-Agent": AGENT})
    with build_opener(NoRedirect).open(request, timeout=25) as response:
        body = response.read(2_000_001)
        if response.status != 200 or len(body) > 2_000_000:
            raise ValueError("Unexpected response")
        return body.decode("utf-8")


class Feed(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = {}
        self.item = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "article" and "data-news-product" in a:
            key, tool = a.get("id") or "", a["data-news-product"] or ""
            if self.item or key in self.items or not all(SLUG.fullmatch(s) for s in (key, tool)):
                raise ValueError("Invalid or duplicate update")
            self.item = dict(id=key, tool=tool, reportedDate=None)
        if self.item and tag == "time":
            self.item["reportedDate"] = a["datetime"]
        if self.item and tag == "a" and "data-source-link" in a:
            if "source" in self.item or not a["href"].startswith("https://"):
                raise ValueError("Ambiguous update reference")
            self.item["source"] = a["href"]

    def handle_endtag(self, tag):
        if tag == "article" and self.item:
            if "source" not in self.item:
                raise ValueError("Missing update reference")
            self.items[self.item["id"]] = self.item
            self.item = None


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def diff(before, after):
    return dict(added=sorted(after.keys() - before.keys()),
                missing=sorted(before.keys() - after.keys()),
                changed=sorted(k for k in before.keys() & after.keys() if before[k] != after[k]))


def scan(mode, previous, get=fetch, pause=time.sleep, data=DATA):
    robots = RobotFileParser()
    robots.parse(get("robots.txt").splitlines())
    rate = robots.request_rate(AGENT)
    interval = max(2, robots.crawl_delay(AGENT) or 0, rate.seconds / rate.requests if rate else 0)

    def read(path):
        if not robots.can_fetch(AGENT, BASE + path):
            raise ValueError("Disallowed by robots.txt")
        pause(interval)
        return get(path)

    state = previous.copy()
    report = {"mode": mode, "reviewRequired": True}
    feed = Feed()
    feed.feed(read("updates/"))
    feed.close()
    if not feed.items or feed.item:
        raise ValueError("Incomplete updates")
    entries = json.loads((data / "updates.json").read_text())["entries"]
    baseline = {r["id"]: {k: r[k] for k in ("id", "tool", "source", "reportedDate")} for r in entries}
    report["updates"] = diff(baseline, feed.items)
    state["updates"] = {k: fingerprint(v) for k, v in feed.items.items()}
    if "updates" in previous:
        report["sinceLastFeed"] = diff(previous["updates"], state["updates"])
    if mode == "daily":
        return report, state

    directory = Directory()
    directory.feed(read(""))
    directory.close()
    cards = directory.cards
    if not cards or directory.active or len(cards) > 500:
        raise ValueError("Check directory size or markup")
    sitemap = ElementTree.fromstring(read("sitemap.xml"))
    pages = {}
    for url in sitemap.findall("{*}url"):
        match = re.fullmatch(re.escape(BASE) + rf"tools/({SLUG.pattern})/", url.findtext("{*}loc") or "")
        if match:
            key = match[1]
            if key in pages:
                raise ValueError("Duplicate sitemap entry")
            pages[key] = url.findtext("{*}lastmod")
    if not pages or pages.keys() - cards.keys():
        raise ValueError("Reconcile sitemap and directory")
    old = {r["id"]: r for r in json.loads((data / "crawlroute.json").read_text())["cards"]}
    report["directory"] = diff({k: {f: v for f, v in r.items() if f not in ("detail", "references")}
                                for k, r in old.items()}, cards)
    report["sitemap"] = diff({k: True for k, v in old.items() if v.get("detail")},
                             dict.fromkeys(pages, True))
    cache = {}
    fetched = 0
    for key, stamp in sorted(pages.items()):
        marker = fingerprint([stamp, cards[key]])
        prior = previous.get("pages", {}).get(key, {})
        if mode == "weekly" and stamp and prior.get("marker") == marker:
            cache[key] = prior
            continue
        refs = References()
        refs.feed(read(f"tools/{key}/"))
        refs.close()
        if not refs.links:
            raise ValueError("Missing detail references")
        cache[key] = dict(marker=marker, links=fingerprint(sorted(refs.links)))
        fetched += 1
    state["pages"] = cache
    report["readPages"] = fetched
    report["reusedPages"] = len(cache) - fetched
    report["references"] = diff({k: fingerprint(sorted(v["references"])) for k, v in old.items()
                                if "references" in v}, {k: v["links"] for k, v in cache.items()})
    if "pages" in previous:
        report["sinceLastSurvey"] = diff(previous["pages"], cache)
    return report, state


def retry_at(value, now):
    try:
        return now + max(3600, int(value))
    except (TypeError, ValueError):
        try:
            return max(now + 3600, parsedate_to_datetime(value).timestamp())
        except (TypeError, ValueError, OverflowError):
            return now + 3600


def run(mode, folder, output, now):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "state.json"
    state = json.loads(path.read_text()) if path.exists() else {}
    if now < state.get("retry", 0):
        print("Deferred until", datetime.fromtimestamp(state["retry"], timezone.utc))
        return
    try:
        report, updated = scan(mode, state)
    except HTTPError as error:
        state["retry"] = retry_at(error.headers.get("Retry-After"), time.time())
        path.write_text(json.dumps(state))
        raise
    report["observed"] = datetime.fromtimestamp(now, timezone.utc).isoformat()
    output.write_text(json.dumps(report, indent=2) + "\n")
    path.write_text(json.dumps(updated))
    for key, result in report.items():
        if isinstance(result, dict):
            print(key, " ".join(f"{k}={len(v)}" for k, v in result.items()))
        else:
            print(key, result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["daily", "weekly", "monthly"])
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    run(args.mode, args.cache, args.report, time.time())
