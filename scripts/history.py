"""Build a dated transition register without inferring retirement from release gaps."""
from datetime import date
import re

from scripts.catalog import plain, read_yaml, require, source_url


def check_date(day, reviewed):
    require(isinstance(day, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}(-[0-9]{2})?", day),
            "Expected month or day")
    require(date.fromisoformat(day + ("-01" if len(day) == 7 else "")) <= reviewed,
            "Future transition")


def chronological_key(event):
    """Compare display dates without assigning a fictional release day."""
    label = event["date"]
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}(-[0-9]{2})?", label):
        return tuple(map(int, label.split("-")))
    months = "January February March April May June July August September October November December".split()
    year = int(re.search(r"[0-9]{4}", label).group())
    month = next((n for n, name in enumerate(months, 1) if name in label), 0)
    day = re.match(r"([0-9]{1,2}) ", label)
    return year, month, int(day[1]) if day else 0


def compile_history(data, records, timeline, organizations):
    reviewed = date.fromisoformat(data["reviewed"])
    products = {r["id"]: r for r in records if r["group"] == "browsers"}
    seen = set()
    events = [dict(row, topic="Milestones") for row in timeline]
    for item in data["entries"]:
        key, product = item["id"], item["product"]
        require(re.fullmatch("[a-z0-9-]+", key) and key not in seen, "Invalid transition ID")
        seen.add(key)
        check_date(item["date"], reviewed)
        require(all(plain(item[k]) for k in ("name", "kind", "engine", "note"))
                and source_url(item["source"]), "Invalid transition evidence")
        require(product is None or product in products, "Unknown browser")
        if product and item["kind"] != "Engine transition":
            require("Historical" in products[product]["details"].get("lifecycle", []),
                    "Product retirement without historical evidence")
        for field, size in (("version", 2), ("reason", 2), ("next", 3)):
            fact = item[field]
            if fact is not None:
                require(isinstance(fact, list) and len(fact) == size and plain(fact[-2])
                        and source_url(fact[-1]), "Invalid " + field + " evidence")
        if item["next"]:
            require(item["next"][0] in products and
                    (item["next"][0] != product or item["kind"] == "Engine transition"),
                    "Invalid successor")
        events.append(dict(date=item["date"], event=item["name"] + " · " + item["kind"],
                           note=item["note"], url=item["source"], entry=key,
                           topic="Engines" if item["kind"] == "Engine transition" else "Retirements"))
    for event in data["events"]:
        check_date(event["date"], reviewed)
        require(event["entry"] in seen and source_url(event["url"]) and
                all(plain(event[k]) for k in ("topic", "event", "note")), "Invalid history event")
        events.append(event)
    for relation in organizations["relationships"]:
        for day, stage, note, url in relation["events"]:
            check_date(day, reviewed)
            company = relation["child"]
            event = dict(date=day, event=stage, note=note, url=url,
                         topic="Corporate history", company=company)
            links = [row["id"] for row in data["entries"]
                     if row["product"] in organizations["entities"][company]["products"]]
            if links:
                event["related"] = links
            events.append(event)
    return {"reviewed": data["reviewed"], "entries": data["entries"],
            "timeline": sorted(events, key=chronological_key)}


def load(records, timeline, organizations):
    return compile_history(read_yaml("data/history.json"), records, timeline, organizations)
