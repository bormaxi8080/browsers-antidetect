"""Build the offline map from reviewed evidence and Natural Earth 1:110m geography."""
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

from scripts.catalog import ROOT, COUNTRIES, require, source_url

GEOGRAPHY = ROOT / "data/world-geography.json"
DIGEST = "6866c877d39cba9c357620878839b336d569f8c662d3cfab4cb1dbe2d39c977f"


def project(lon, lat):
    return [round((lon + 180) * 3, 1), round((90 - lat) * 3, 1)]


def convert(source):
    raw = source.read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, "Unexpected Natural Earth file")
    land, countries = [], {}
    for item in json.loads(raw)["features"]:
        props, geometry = item["properties"], item["geometry"]
        code = props["ISO_A2_EH"].lower()
        polygons = geometry["coordinates"]
        if geometry["type"] == "Polygon":
            polygons = [polygons]
        paths = []
        for polygon in polygons:
            for ring in polygon:
                points = [project(*p) for p in ring]
                paths.append("M" + " ".join(f"{x:g},{y:g}" for x, y in points) + "Z")
        path = "".join(paths)
        if code in COUNTRIES:
            countries[code] = dict(path=path, point=project(props["LABEL_X"], props["LABEL_Y"]))
        else:
            land.append(path)
    require(countries.keys() == COUNTRIES.keys(), "Missing country geometry")
    return dict(land="".join(land), countries=countries)


def build(rows, organizations, as_of):
    geo = json.loads(GEOGRAPHY.read_text())
    require(geo["countries"].keys() == COUNTRIES.keys(), "Regenerate world geometry")
    for path in [geo["land"], *(e["path"] for e in geo["countries"].values())]:
        require(re.fullmatch(r"[MZ0-9., ]+", path), "Invalid SVG path data")
    entities = organizations["entities"]
    products = {r["id"]: r for r in rows}
    items = []

    def add(product, country, basis, entity, source, reviewed, company=None, relation=None):
        require(product in products and country in COUNTRIES and (not company or company in entities),
                "Invalid map reference")
        require(source_url(source) and (not relation or source_url(relation))
                and date.fromisoformat(reviewed) <= as_of, "Invalid map citation")
        items.append(dict(product=product, country=country, basis=basis, entity=entity,
                          source=source, reviewed=reviewed, company=company, relation=relation))

    for key, row in products.items():
        d = row["details"]
        if d.get("countryCode"):
            add(key, d["countryCode"], d["countryBasis"], d["countryEntity"],
                d["countrySource"], d["countryReviewed"])
        if key in {"helium", "wavebox"}:
            fact = row["profileFacts"]["Jurisdiction"]
            code = {"Wyoming, US": "us", "England and Wales": "gb"}[fact["value"]]
            add(key, code, "Registration", fact["scope"], fact["source"], fact["reviewed"])

    # Only explicitly reviewed incorporations qualify. A parent location is not inherited.
    for edge in organizations["relationships"]:
        parent = entities[edge["parent"]]
        if edge["parent"] not in {"alphabet", "atlassian", "mozilla-foundation"}:
            continue
        place, source = parent["facts"]["Incorporation"]
        require(", US" in place, "Recheck parent jurisdiction")
        for product in entities[edge["child"]]["products"]:
            add(product, "us", "Parent registration", parent["name"] + " · " + place,
                source, organizations["reviewed"], edge["parent"], edge["source"])
    org = entities["mullvad"]
    place, source = org["facts"]["Postal address"]
    require(place.endswith("Sweden"), "Recheck postal address")
    add("mullvad-browser", "se", "Distributor address", org["name"] + " · " + place,
        source, organizations["reviewed"], "mullvad", org["products"]["mullvad-browser"][1])
    add("vivaldi", "is", "Regional presence", "Vivaldi · Iceland base",
        "https://vivaldi.com/company/", "2026-12-31")
    add("google-chrome", "ie", "Regional presence", "Google · Dublin offices",
        "https://about.google/company-info/locations/", "2026-12-31", "google",
        entities["google"]["products"]["google-chrome"][1])
    return dict(geo=geo, names=COUNTRIES, items=items)


if __name__ == "__main__":
    GEOGRAPHY.write_text(json.dumps(convert(Path(sys.argv[1])), sort_keys=True, indent=2)+"\n")
