"""Verify the current GitHub Pages release over HTTPS using only public files."""
import json
from pathlib import Path
import time
from urllib.request import urlopen

BASE = "https://browsers.osintech.dev/"
ROOT = Path(__file__).resolve().parents[1]


def verify(version, fetch):
    def check(condition, message):
        if not condition:
            raise ValueError(message)

    check('src="app.js"' in fetch(""), "Missing portal entry point")
    check("← Catalog" in fetch("guide/"), "Missing guide navigation")
    data = json.loads(fetch("downloads/catalog.json"))
    stats = json.loads(fetch("downloads/statistics.json"))
    check(version == data["version"] == stats["version"], "Published version mismatch")
    check(len(data["records"]) == stats["total"] > 0, "Catalog size mismatch")
    check(data["history"][0]["version"] == version, "Stale release links")
    check(len(json.loads(fetch("sections.json"))) > 0, "Missing article index")
    check(json.loads(fetch("ecosystem.json"))["family"], "Missing family graph")
    icons = json.loads(fetch("downloads/icon-coverage.json"))
    check(icons["version"] == version and icons["total"] == stats["total"], "Stale icon coverage")
    check(icons["logos"] == sum(bool(r["icon"].get("src")) for r in data["records"]), "Logo count mismatch")
    check(icons["logos"] + len(icons["topics"]) == stats["total"], "Unaccounted icons")
    if int(version.split(".")[0]) >= 2:
        manifest = json.loads(fetch("api/v2/index.json"))
        audit = json.loads(fetch("api/v2/audit.json"))
        check(manifest["schema"] == 2 and manifest["version"] == audit["version"] == version,
              "Stale database")
        check(audit["resources"] == audit["roundTrips"] == stats["total"], "Database size mismatch")
        check(version in manifest["snapshots"], "Missing database snapshot")
    if tuple(map(int, version.split("."))) >= (2, 1, 0):
        backlog = json.loads(fetch("downloads/backlog.json"))
        check(backlog == data.get("backlog") and backlog["version"] == version,
              "Stale research register")
        check(backlog["pending"] == sum(backlog["byKind"].values()) > 0, "Research totals mismatch")
    return stats["total"]


def main():
    version = (ROOT / "VERSION").read_text().strip()

    def fetch(path):
        with urlopen(BASE + path + "?release=" + version, timeout=12) as response:
            return response.read().decode("utf-8")

    for attempt in range(12):
        try:
            total = verify(version, fetch)
            print(f"Verified {BASE} v{version} with {total} records.")
            return
        except (OSError, ValueError, KeyError, IndexError) as error:
            if attempt == 11:
                raise
            print(f"Waiting for publication ({error})", flush=True)
            time.sleep(10)


if __name__ == "__main__":
    main()
