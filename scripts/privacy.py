"""Build scoped evidence from reviewed sources, without network or lab runs."""
from datetime import date
import json
from urllib.parse import urlsplit

from scripts.catalog import ROOT, plain, require
from scripts.directory import BASE

STRENGTH = {
    "Vendor bulletin": "Release-specific statement",
    "Vendor documentation": "Documented policy",
    "Independent research": "Published observation",
    "Artifact audit": "Direct file evidence",
    "Lab observation": "Controlled observation",
    "Catalog review": "Editorial summary",
    "Access terms": "Documented edition",
    "Package inventory": "Recorded artifact",
}
TOPICS = ["Notice", "Advisory", "Telemetry", "Retention", "Account", "Provenance",
          "Signature", "Updates", "Dependency", "Incident"]
REPORT = "https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/"


def attach(records, as_of, entries=None, audit=None):
    products = {r["id"]: r for r in records}
    if entries is None:
        entries = json.loads((ROOT / "data/privacy.json").read_text())
    if audit is None:
        audit = json.loads((ROOT / "reports/extension-signatures.json").read_text())
    seen = set()

    def add(product, topic, basis, title, source, reviewed, note, platform=None,
            build=None, event=None, fix=None, sha256=None):
        key = (product, topic, title, platform, build, event)
        require(product in products and key not in seen, str(key))
        seen.add(key)
        require(topic in TOPICS and basis in STRENGTH, str(key))
        require(all(plain(s) for s in (title, note, source)) and
                all(s is None or plain(s) for s in (platform, build, fix)), str(key))
        url = urlsplit(source)
        require(url.scheme == "https" and url.hostname and not url.username, source)
        day = date.fromisoformat(reviewed)
        require(day <= as_of and (event is None or date.fromisoformat(event) <= day), str(key))
        require(topic != "Advisory" or (event and platform and fix), str(key))
        products[product].setdefault("privacyEvidence", []).append(dict(
            topic=topic, basis=basis, strength=STRENGTH[basis], title=title, source=source,
            reviewed=reviewed, note=note, platform=platform, build=build, event=event,
            fix=fix, sha256=sha256))

    for row in entries:
        add(**row)
    for product, record in products.items():
        details = record["details"]
        if details.get("advisory"):
            add(product, "Notice", "Catalog review", details["advisoryType"],
                BASE + "guide/research/privacy-advisories/#" + product, record["reviewed"],
                details["advisory"])
        for plan in record.get("access", []):
            if plan["account"]:
                add(product, "Account", "Access terms", plan["edition"], plan["source"],
                    plan["reviewed"], f'Account · {plan["account"]}. {plan["scope"]}')
        for host, package in record.get("extensionPackages", {}).items():
            add(product, "Provenance", "Package inventory", package["distribution"],
                package["listing"], package["reviewed"], "Recorded package digest and distribution channel.",
                host, package["version"], sha256=package["sha256"])
    for product, builds in audit["packages"].items():
        for key, proof in builds.items():
            host = key.title()
            package = products[product]["extensionPackages"][host]
            require(all(proof[f] == package[f] for f in ("version", "sha256")), product)
            if host == "Chrome":
                require(audit["chrome_store_spki"] in proof["verified_spki_sha256"], product)
                note = "The archived audit verified the Chrome Web Store proof."
            else:
                require(host == "Firefox", host)
                note = f'CMS · {proof["cms"]}. COSE · {proof["cose"]}.'
            add(product, "Signature", "Artifact audit", "Package signature",
                REPORT + "extension-signatures.json", audit["reviewed"],
                note + " Status applies only at audit time. Revocation requires a separate check.",
                host, proof["version"], sha256=proof["sha256"])


def export(records):
    return [dict(product=r["id"], **item) for r in records for item in r.get("privacyEvidence", [])]
