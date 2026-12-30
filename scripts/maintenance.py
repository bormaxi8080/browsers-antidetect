"""Generate local review reports. Only an explicit network mode contacts sources."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from http.client import HTTPException, HTTPSConnection
import ipaddress
import json
import os
from pathlib import Path
import re
import socket
import ssl
import time
from urllib.parse import urldefrag, urlsplit

from scripts import catalog

ROOT = catalog.ROOT
CHROME = "https://googlechromelabs.github.io/chrome-for-testing/last-known-good-versions.json"
FIREFOX = "https://product-details.mozilla.org/1.0/firefox_versions.json"
API = "https://api.github.com"
STALE_DAYS = 180
AGENT = "BrowsersGuideLinkCheck/1.0 (+https://github.com/bormaxi8080/browsers-antidetect)"


def table(title, summary, headers, rows):
    def line(values):
        cells = [str(item).replace("|", r"\|").replace("\n", " ") for item in values]
        return "| " + " | ".join(cells) + " |"

    lines = ["# " + title, "", summary, ""]
    if rows:
        lines.extend([line(headers), line(["---"] * len(headers))])
        lines.extend(line(row) for row in rows)
    else:
        lines.append("No entries for this check.")
    return "\n".join(lines) + "\n"


def local_reports(groups, records, assignments, today):
    stats = Counter(row[0] for row in assignments.values())
    counts = [(group, len(rows), sum(bool(r["github"]) for r in rows),
               sum(len(r["inventory"]) for r in rows)) for group, rows in groups.items()]
    counts.append(("Total", len(records), sum(bool(r["github"]) for r in records.values()), stats["Published"]))
    coverage = table("Research coverage", "Direct links count bookmark occurrences. One resource can have several.",
                     ["Area", "Resources", "Repositories", "Direct links"], counts)
    coverage += "\n" + table("Bookmark review", "Partial matches remain separate from direct matches.",
                             ["Decision", "Occurrences"], sorted(stats.items())).replace("# Bookmark", "## Bookmark")
    stale, gaps, archived = [], [], []
    browsers = {row["id"] for row in groups.get(catalog.GROUPS["browsers"], [])}
    profile_tools = {row["id"] for row in groups.get(catalog.GROUPS["antidetect"], [])}
    for key, record in sorted(records.items()):
        age = (today - date.fromisoformat(record["reviewed"])).days
        if age >= STALE_DAYS:
            stale.append((key, record["reviewed"], age))
        if record["status"] == "archived":
            archived.append((key, record["github"], record["reviewed"]))
        follow_up = record.get("details", {}).get("licenseFollowUp")
        if follow_up:
            gaps.append((key, follow_up))
        elif record["github"] and not record["license"] and not record.get("details", {}).get("licenseNote"):
            gaps.append((key, "Check repository license files for the relevant revision."))
        variants = record.get("details", {}).get("variants", [])
        if key in browsers and (not record["engine"] or
                                (variants and not any(v.get("engine") for v in variants))):
            gaps.append((key, "Seek platform-specific evidence for the rendering engine."))
        if (key in browsers or key in profile_tools) and record["status"] not in {"retired", "archived"}:
            details = record.get("details", {})
            if not details.get("channels"):
                gaps.append((key, "Check release channels separately from download locations."))
            if not details.get("storage"):
                gaps.append((key, "Check documented profile storage and persistence."))
    return {
        "research-coverage": coverage,
        "missing-metadata": table("Metadata review", "These are questions. A null value can be appropriate.",
                                  ["ID", "Review"], gaps),
        "archived-projects": table("Archived repositories", "Recorded status at the last editorial review.",
                                   ["ID", "Repository", "Reviewed"], archived),
        "outdated-sources": table("Review dates", f"At least {STALE_DAYS} days since review on {today}.",
                                  ["ID", "Reviewed", "Age in days"], stale),
    }


def citations():
    pages = [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"),
             *(ROOT / "data").glob("*.md"), *(ROOT / "drafts").glob("*.md"), *(ROOT / "reports").glob("*.md")]
    sources = defaultdict(set)
    for page in pages:
        for url in re.findall(r"\]\((https://[^)\s]+)\)", page.read_text(encoding="utf-8")):
            sources[urldefrag(url).url].add(page.relative_to(ROOT).as_posix())
    for key in catalog.GROUPS:
        path = f"data/{key}.yaml"
        for record in catalog.read_yaml(path):
            details = record.get("details", {})
            for url in [*details.get("sources", []), details.get("releases"), details.get("homepage"),
                        details.get("countrySource"), details.get("supportSource")]:
                if url:
                    sources[urldefrag(url).url].add(path)
    return sources


def public_url(url):
    parts = urlsplit(url)
    if (parts.scheme != "https" or not parts.hostname or parts.username is not None or parts.password is not None
            or parts.port not in (None, 443) or parts.query or parts.fragment or "\\" in url
            or any(ord(c) < 33 for c in url)):
        raise ValueError("Unsupported link")
    return parts


def check_link(url):
    """Check the cited endpoint only. Do not follow redirects or send credentials."""
    try:
        parts = public_url(url)
        host = parts.hostname
        addresses = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
        ips = [ipaddress.ip_address(entry[4][0]) for entry in addresses]
        if not ips or any(not ip.is_global or ip.is_multicast for ip in ips):
            return "Skipped address"
        # Connect to the address just checked. Keep the original name for TLS and HTTP.
        with socket.create_connection((addresses[0][4][0], 443), timeout=8) as raw:
            with ssl.create_default_context().wrap_socket(raw, server_hostname=host) as sock:
                conn = HTTPSConnection(host, timeout=8)
                conn.sock = sock
                try:
                    conn.request("HEAD", parts.path or "/", headers={"User-Agent": AGENT, "Connection": "close"})
                    return conn.getresponse().status
                finally:
                    conn.close()
    except (ValueError, UnicodeError):
        return "Skipped URL"
    except (OSError, HTTPException) as error:
        return type(error).__name__


def by_host(urls):
    results = {}
    pause = False
    delay = 2.5 if urlsplit(urls[0]).hostname == "www.rfc-editor.org" else 0.5
    for index, url in enumerate(urls):
        if pause:
            results[url] = "Host rate limited"
            continue
        if index:
            time.sleep(delay)
        results[url] = check_link(url)
        pause = results[url] == 429
    return results


def link_report(sources):
    hosts = defaultdict(list)
    for url in sorted(sources):
        hosts[urlsplit(url).hostname].append(url)
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = {k: v for group in pool.map(by_host, hosts.values()) for k, v in group.items()}
    rows = []
    for url, code in sorted(results.items()):
        if isinstance(code, int) and 200 <= code < 300:
            continue
        if code in (404, 410):
            outcome = "Possible removal"
        elif isinstance(code, int) and 300 <= code < 400:
            outcome = "Review redirect"
        else:
            outcome = "Inconclusive"
        rows.append((outcome, code, url, ", ".join(sorted(sources[url]))))
    return table("External links", f"Reviewed {len(sources)} cited URLs. {len(rows)} require attention. "
                 "A HEAD response alone cannot confirm or disprove a claim.",
                 ["Decision", "Result", "URL", "Pages"], rows)


def read_json(url):
    parts = public_url(url)
    headers = {"User-Agent": AGENT, "Accept": "application/json"}
    if parts.hostname == "api.github.com":
        if not re.fullmatch(r"/(?:repos/[\w.-]+/[\w.-]+|repositories/\d+)", parts.path):
            raise ValueError("Unexpected repository path")
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            headers["Authorization"] = "Bearer " + token
    elif url not in (CHROME, FIREFOX):
        raise ValueError("Unexpected data source")
    conn = HTTPSConnection(parts.hostname, timeout=12)
    try:
        conn.request("GET", parts.path, headers=headers)
        response = conn.getresponse()
        if response.status in (301, 308):
            return response.status, response.getheader("Location", "")
        if response.status != 200:
            return response.status, None
        return 200, json.loads(response.read(2_000_000))
    finally:
        conn.close()


def repository_reports(records, fetch=read_json):
    errors, renames, archive, licenses = [], [], [], []
    limited = False
    checked = 0
    for key, row in sorted(records.items()):
        if not row["github"]:
            continue
        slug = row["github"].removeprefix("https://github.com/")
        if limited:
            errors.append((key, slug, "Skipped after access or rate limit response"))
            continue
        try:
            status, data = fetch(f"{API}/repos/{slug}")
            if status in (301, 308) and re.fullmatch(r"https://api\.github\.com/repositories/\d+", data):
                status, data = fetch(data)
            if status != 200:
                limited = status in (403, 429)
                errors.append((key, slug, status))
                continue
            full, archived = data["full_name"], data["archived"]
            if not isinstance(full, str) or not isinstance(archived, bool):
                raise ValueError("Incomplete response")
            current = (data.get("license") or {}).get("spdx_id")
            if current == "NOASSERTION":
                current = None
            checked += 1
            if full != slug:
                renames.append((key, slug, full))
            if archived != (row["status"] == "archived"):
                archive.append((key, slug, row["status"], archived))
            if current != row["license"]:
                licenses.append((key, full, row["license"] or "Unknown", current or "Unknown"))
        except (OSError, HTTPException, ValueError, KeyError, TypeError, AttributeError) as error:
            errors.append((key, slug, type(error).__name__))
    summary = f"{checked} repositories returned metadata. {len(errors)} unresolved. Confirm changes with the maintainer."
    return {
        "repository-status": table("Repository access", summary, ["ID", "Repository", "Result"], errors),
        "renamed-projects": table("Repository names", summary, ["ID", "Recorded", "Returned"], renames),
        "archive-changes": table("Archive flag changes", summary, ["ID", "Repository", "Recorded", "Archived now"], archive),
        "license-changes": table("Repository license metadata", summary, ["ID", "Repository", "Recorded", "Returned"], licenses),
    }


def release_report(fetch=read_json):
    rows = []
    feeds = {
        CHROME: [("Chrome for Testing stable", ["channels", "Stable", "version"])],
        FIREFOX: [("Firefox release", ["LATEST_FIREFOX_VERSION"]), ("Firefox ESR", ["FIREFOX_ESR"])],
    }
    for url, fields in feeds.items():
        try:
            status, payload = fetch(url)
            if status != 200:
                raise ValueError(f"HTTP {status}")
        except (OSError, HTTPException, ValueError) as error:
            rows.extend((name, "Review " + type(error).__name__, url) for name, _ in fields)
            continue
        for name, keys in fields:
            try:
                value = payload
                for key in keys:
                    value = value[key]
                if not isinstance(value, str) or not re.fullmatch(r"\d+(?:\.\d+)+(?:esr)?", value):
                    raise ValueError("Unexpected release version")
                rows.append((name, value, url))
            except (KeyError, TypeError, ValueError) as error:
                rows.append((name, "Review " + type(error).__name__, url))
    return table("Release source observations", "Channel snapshots at check time. Verify rollout and installed builds separately.",
                 ["Channel", "Result", "Source"], rows)


def generate(mode):
    now = datetime.now(timezone.utc)
    groups, records = catalog.load_catalog()
    entries = catalog.load_inventory()
    assignments = catalog.align(entries, records, catalog.read_yaml("drafts/review.yaml"))
    reports = local_reports(groups, records, assignments, now.date())
    if mode in {"weekly", "monthly"}:
        reports.update(repository_reports(records))
    if mode == "weekly":
        reports["browser-releases"] = release_report()
    if mode == "monthly":
        reports["broken-links"] = link_report(citations())
    stamp = now.strftime("%Y-%m-%d %H:%M UTC")
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    return {key: value + f"\n*Review started {stamp} · Guide {version} · {mode}*\n"
            for key, value in reports.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("offline", "weekly", "monthly"), default="offline")
    parser.add_argument("--out", type=Path, default=ROOT / "reports/generated")
    args = parser.parse_args()
    output = generate(args.mode)
    args.out.mkdir(parents=True, exist_ok=True)
    for name, content in output.items():
        (args.out / (name + ".md")).write_text(content, encoding="utf-8")
        print(name, content.splitlines()[2])
    print(f"Wrote {len(output)} reports to {args.out}")


if __name__ == "__main__":
    main()
