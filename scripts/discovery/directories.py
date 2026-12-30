"""Offline review of selected leads. Never crawl directories during a build."""
import argparse
import json
import re
from datetime import date
from hashlib import sha256
from urllib.parse import urlsplit

from scripts.catalog import ROOT, load_catalog, require
from scripts.icons import validate_image

DATA = ROOT / "data/discovery/directories.json"
REPORT = ROOT / "reports/discovery/directories.md"


def load(records, rows=None):
    rows = json.loads(DATA.read_text()) if rows is None else rows
    hosts, additions = set(), set()
    for row in rows:
        base = row["url"]
        host = urlsplit(base).hostname
        require(base == f"https://{host}/" and host not in hosts, base)
        hosts.add(host)
        date.fromisoformat(row["reviewed"])
        for key in ("name", "operator", "scope", "terms", "bias", "decisions", "policies"):
            require(row[key], key)
        for link in row["policies"]:
            require(link.startswith(base) and re.fullmatch(r"[a-z-]+/?", link[len(base):]), link)
        logo = row["logo"]
        path = logo["path"]
        require(re.fullmatch(r"assets/discovery/[a-z0-9-]+\.(png|svg)", path)
                and logo["source"].startswith(base), path)
        raw = (ROOT / "web" / path).read_bytes()
        require(sha256(raw).hexdigest() == logo["sha256"], path)
        validate_image(raw, path.split(".")[-1], host)
        labels = set()
        for item in row["decisions"]:
            label, target, status = item["label"].casefold(), item["target"], item["status"]
            require(label and label not in labels and item["reason"], label)
            labels.add(label)
            require(re.fullmatch(r"/(browsers|tools|products|mcp)(/[a-z0-9-]+)?/?", item["path"]), label)
            require(status in {"existing", "added", "related", "excluded", "held"}, label)
            if status in {"held", "excluded"}:
                require(target is None, label)
                continue
            require(target in records and urlsplit(records[target]["website"]).hostname != host, label)
            if status == "added":
                require(target not in additions, label)
                additions.add(target)
    return rows


def render(records):
    lines = ["# External sources and discovery", "",
             "Selected leads only. A decision counts one listing, so the same product can appear in several directories. Shared operators do not provide independent corroboration.", "",
             "No bulk reuse permission was identified on the reviewed pages. We link to the listings, write our own notes and use official marks for identification. We do not mirror rankings, estimates or product descriptions. Robots rules govern crawling and do not establish reuse rights.", "",
             "Existing means the product already has a record. Related points to a different edition or component. Added links to the primary source used for inclusion. Held needs more evidence. Excluded falls outside scope.", ""]
    for row in load(records):
        base = row["url"]
        links = [f"[{url.strip('/').split('/')[-1]}]({url})" for url in row["policies"]]
        lines.extend([f"## [{row['name']}]({base})", "",
                      f"{row['operator']} · {row['reviewed']} · " + " · ".join(links) +
                      f" · [robots]({base}robots.txt) · [mark]({row['logo']['source']})", "",
                      row["scope"] + " " + row["bias"] + " " + row["terms"], "",
                      "| Listing | Decision | Product reference | Reason |", "| --- | --- | --- | --- |"])
        for item in row["decisions"]:
            product = records.get(item["target"])
            link = f"[{product['name']}]({product['website']})" if product else "—"
            lines.append(f"| [{item['label']}]({base[:-1]}{item['path']}) | {item['status']} | {link} | {item['reason']} |")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    output = render(load_catalog()[1])
    if parser.parse_args().write:
        REPORT.write_text(output)
    else:
        require(REPORT.read_text() == output, "Stale directory review")
