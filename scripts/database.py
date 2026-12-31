"""Static v2 database built exclusively from the public v1 projection."""
from collections import Counter
from hashlib import sha256
import json
import sqlite3
from contextlib import closing

from scripts.catalog import ROOT, require

ARCHIVE = ROOT / "reports/database"
GROUPS = {
    "identity": ["id", "name", "aliases"],
    "classification": ["group", "category", "status"],
    "links": ["website", "github", "profile", "guide"],
    "attributes": ["engine", "license", "details", "citation", "profileFacts", "alternatives"],
    "review": ["reviewed", "quality", "fieldSources"],
    "editions": ["access", "extensionPackages", "automationConfigs"],
}
MAPPING = {key: group + "." + key for group, keys in GROUPS.items() for key in keys}
MAPPING["privacyEvidence"] = "evidence[]"


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def migrate(row):
    require(row.keys() <= MAPPING.keys(), f"Unmapped field on {row['id']}")
    entry = {group: {k: row[k] for k in keys if k in row} for group, keys in GROUPS.items()}
    entry["key"] = "resource:" + row["id"]
    if "privacyEvidence" in row:
        entry["evidence"] = row["privacyEvidence"]
    return entry


def legacy(entry):
    row = {k: v for group in GROUPS for k, v in entry[group].items()}
    if "evidence" in entry:
        row["privacyEvidence"] = entry["evidence"]
    return row


def memberships(ids, changes):
    """Reverse the version chain. Never project current attributes into older releases."""
    members = set(ids)
    result = {}
    expected = changes[0]["version"]
    for change in changes:
        version = change["version"]
        require(expected == version and version not in result and len(members) == change["after"], version)
        result[version] = sorted(members)
        for key, diff in change["changes"].items():
            kind = diff["kind"]
            require(kind in {"added", "removed", "updated"} and
                    (key in members) == (kind != "removed"), f"{key} in {version}")
            if kind == "removed":
                members.add(key)
            elif kind == "added":
                members.remove(key)
        require(len(members) == change["before"], version)
        expected = change["base"].removeprefix("v")
    require(expected not in result, expected)
    result[expected] = sorted(members)
    return result


def compatibility(root, rows, data):
    contract = json.loads((ARCHIVE / "contract.json").read_text())
    raw = (ARCHIVE / "1.99.0.json").read_bytes()
    require(sha256(raw).hexdigest() == contract["sha256"], "Snapshot drift")
    require(contract["columns"] == data["columns"], "CSV column drift")
    require(contract["schema"] == json.loads((root / "schemas/product.json").read_text()), "Schema drift")
    paths = json.loads((root / "checksums.json").read_text())
    require(set(contract["paths"]) <= paths.keys(), "Lost v1 paths")
    for path, digest in paths.items():
        require(sha256((root / path).read_bytes()).hexdigest() == digest, path)
    baseline = json.loads(raw)
    for old in baseline["records"]:
        key = old["id"]
        current = rows.get(key, {})
        require(old.keys() <= current.keys() and old["profile"] == current["profile"], key)
        require(all(v is None or current[k] is None or type(current[k]) is type(v)
                    for k, v in old.items()), key)
    return baseline, len(contract["paths"])


def build_sql(path, entries, states, history):
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript("""
            PRAGMA foreign_keys=ON;
            PRAGMA user_version=2;
            CREATE TABLE resources(id TEXT PRIMARY KEY, name TEXT NOT NULL, group_id TEXT NOT NULL,
                website TEXT NOT NULL, record_json TEXT NOT NULL);
            CREATE TABLE findings(resource_id TEXT REFERENCES resources(id), ordinal INTEGER,
                topic TEXT, basis TEXT, reviewed TEXT, source TEXT, finding_json TEXT,
                PRIMARY KEY(resource_id,ordinal));
            CREATE TABLE fields(resource_id TEXT REFERENCES resources(id), field TEXT, state TEXT,
                PRIMARY KEY(resource_id,field));
            CREATE TABLE membership(version TEXT, resource_id TEXT, PRIMARY KEY(version,resource_id));
            CREATE INDEX by_product ON membership(resource_id,version);
            CREATE INDEX by_topic ON findings(topic);
        """)
        for key, item in entries.items():
            db.execute("INSERT INTO resources VALUES(?,?,?,?,?)", (
                key, item["identity"]["name"], item["classification"]["group"],
                item["links"]["website"], encode(item)))
            db.executemany("INSERT INTO findings VALUES(?,?,?,?,?,?,?)",
                           [(key, i, f["topic"], f["basis"], f["reviewed"], f["source"], encode(f))
                            for i, f in enumerate(item.get("evidence", []))])
            db.executemany("INSERT INTO fields VALUES(?,?,?)",
                           [(key, field, state) for field, state in states[key].items()])
        db.executemany("INSERT INTO membership VALUES(?,?)",
                       ((version, key) for version, ids in history.items() for key in ids))
        require(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)]
                and not db.execute("PRAGMA foreign_key_check").fetchall(), "SQLite integrity")


def publish(out, data):
    v1, root = out / "api/v1", out / "api/v2"
    catalog = json.loads((v1 / "catalog.json").read_text())
    version = catalog["version"]
    rows = {r["id"]: r for r in catalog["records"]}
    states = {r["id"]: r["fieldStatus"] for r in data["records"]}
    require(catalog["schema"] == 1 and version == data["version"] and rows.keys() == states.keys()
            and len(rows) == len(catalog["records"]) == len(states) == len(data["records"]), "ID mismatch")
    baseline, paths = compatibility(v1, rows, data)
    history = memberships(rows, data["changes"])
    require(next(iter(history)) == version and
            sorted(r["id"] for r in baseline["records"]) == history["1.99.0"], "History mismatch")
    entries = {}
    for key, row in rows.items():
        entry = migrate(row)
        require(legacy(entry) == row == json.loads((v1 / "products" / (key + ".json")).read_text()), key)
        entries[key] = entry
    counts = Counter(value for fields in states.values() for value in fields.values())
    require(counts == Counter(data["audit"]["states"]), "Field state drift")
    audit = dict(version=version, resources=len(entries), roundTrips=len(entries), baseline="1.99.0",
                 retainedPaths=paths, membershipSnapshots=len(history), fieldStates=counts,
                 fields=sum(counts.values()), byGroup=data["audit"]["byGroup"],
                 evidence=sum(len(r.get("evidence", [])) for r in entries.values()))
    root.mkdir(parents=True)
    hashes = {}

    def emit(name, obj):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(encode(obj) + "\n", encoding="utf-8")
        hashes[name] = sha256(path.read_bytes()).hexdigest()

    for key, entry in entries.items():
        emit("resources/" + key + ".json", entry)
    emit("database.json", dict(schema=2, version=version, resources=entries))
    emit("mapping.json", MAPPING)
    emit("schema.json", json.loads((ROOT / "schemas/database.json").read_text()))
    emit("audit.json", audit)
    emit("membership.json", history)
    # Versions 2.0 and 2.1 retained the same product records. Keep both snapshots
    # reproducible after later releases without duplicating the baseline file.
    snapshots = {"1.99.0": baseline, **{v: dict(baseline, version=v) for v in ("2.0.0", "2.1.0")}}
    snapshots["2.2.0"] = json.loads((ARCHIVE / "2.2.0.json").read_text())
    snapshots["2.3.0"] = dict(snapshots["2.2.0"], version="2.3.0")
    snapshots["2.4.0"] = dict(snapshots["2.2.0"], version="2.4.0")
    snapshots["2.5.0"] = dict(snapshots["2.2.0"], version="2.5.0")
    snapshots["2.6.0"] = dict(snapshots["2.2.0"], version="2.6.0")
    snapshots["2.7.0"] = dict(snapshots["2.2.0"], version="2.7.0")
    snapshots["2.8.0"] = dict(snapshots["2.2.0"], version="2.8.0")
    if version in snapshots:
        require(catalog == snapshots[version], "Frozen product snapshot changed")
    snapshots[version] = catalog
    for tag, snapshot in snapshots.items():
        emit("snapshots/" + tag + ".json", snapshot)
    build_sql(root / "catalog.sqlite", entries, states, history)
    hashes["catalog.sqlite"] = sha256((root / "catalog.sqlite").read_bytes()).hexdigest()
    emit("index.json", dict(schema=2, version=version, resource="resources/{id}.json",
                            snapshots=list(snapshots),
                            files=["database.json", "membership.json", "audit.json", "mapping.json",
                                   "schema.json", "catalog.sqlite", "checksums.json"]))
    emit("checksums.json", dict(sorted(hashes.items())))
