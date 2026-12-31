from contextlib import closing
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

from scripts import database, portal, public_api


class DatabaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = portal.dataset()

    def test_round_trip_and_contract(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            graph = portal.ecosystem()
            graph["releases"] = json.loads((portal.ROOT / "data/channels.json").read_text())
            public_api.publish(out, self.data, graph, portal.statistics(self.data))
            database.publish(out, self.data)
            root = out / "api/v2"

            def read(name):
                return json.loads((root / name).read_text())

            checks = read("checksums.json")
            self.assertEqual(set(checks), {p.relative_to(root).as_posix() for p in root.rglob("*")
                                           if p.is_file() and p.name != "checksums.json"})
            for name, digest in checks.items():
                self.assertEqual(sha256((root / name).read_bytes()).hexdigest(), digest)
            self.assertEqual(read("snapshots/1.99.0.json")["records"],
                             read("snapshots/2.0.0.json")["records"])
            self.assertEqual(read("snapshots/2.1.0.json")["records"],
                             read("snapshots/2.0.0.json")["records"])
            self.assertEqual(read("snapshots/2.2.0.json"),
                             json.loads((database.ARCHIVE / "2.2.0.json").read_text()))
            self.assertEqual(read("snapshots/2.3.0.json")["records"],
                             read("snapshots/2.2.0.json")["records"])
            self.assertEqual(read("snapshots/2.4.0.json")["records"],
                             read("snapshots/2.3.0.json")["records"])
            self.assertEqual(read("snapshots/2.5.0.json")["records"],
                             read("snapshots/2.4.0.json")["records"])
            self.assertEqual(read("snapshots/2.6.0.json")["records"],
                             read("snapshots/2.5.0.json")["records"])
            self.assertEqual(read("snapshots/2.7.0.json")["records"],
                             read("snapshots/2.6.0.json")["records"])
            self.assertEqual(read("snapshots/2.8.0.json")["records"],
                             read("snapshots/2.7.0.json")["records"])
            rows = read("database.json")["resources"]
            audit = read("audit.json")
            self.assertEqual(audit["roundTrips"], len(rows))
            self.assertEqual(read("mapping.json"), database.MAPPING)
            self.assertEqual(read("membership.json")["1.99.0"],
                             sorted(x["id"] for x in read("snapshots/1.99.0.json")["records"]))
            with closing(sqlite3.connect(root / "catalog.sqlite")) as db:
                for table, field in [("findings","evidence"), ("resources","resources"), ("fields","fields")]:
                    self.assertEqual(db.execute("SELECT count(*) FROM " + table).fetchone()[0], audit[field])
                self.assertEqual(db.execute("PRAGMA user_version").fetchone()[0], 2)
                self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])
                self.assertEqual(dict(db.execute("SELECT version,count(*) FROM membership GROUP BY version")),
                                 {v:len(keys) for v, keys in read("membership.json").items()})
                for key, raw in db.execute("SELECT id,record_json FROM resources"):
                    self.assertEqual(json.loads(raw), rows[key])
                    self.assertEqual(rows[key]["key"], "resource:" + key)
                    self.assertEqual(rows[key], read(f"resources/{key}.json"))
                    self.assertEqual(database.legacy(rows[key]), read(f"../v1/products/{key}.json"))
            with self.assertRaises(ValueError):
                database.compatibility(out / "api/v1", {}, self.data)
            (out / "api/v1/products/brave.json").write_text("{}")
            with self.assertRaises(ValueError):
                database.compatibility(out / "api/v1", {}, self.data)

    def test_chain_and_removals(self):
        change = dict(version="2.0.0", base="v1.99.0", before=1, after=1,
                      changes={"old":{"kind":"removed"}, "new":{"kind":"added"}})
        self.assertEqual(database.memberships(["new"], [change])["1.99.0"], ["old"])
        for patch in ({"after":2}, {"before":3}, {"base":"v2.0.0"}, {"changes":{"bogus":{"kind":"added"}}}):
            with self.assertRaises(ValueError):
                database.memberships(["new"], [change | patch])
        broken = deepcopy(self.data["changes"])
        broken[0]["base"] = "v0.0.1"
        with self.assertRaises(ValueError):
            database.memberships([r["id"] for r in self.data["records"]], broken)

    def test_null_and_absent_are_distinct(self):
        row = {"id":"demo","github":None,"access":[]}
        self.assertEqual(database.legacy(database.migrate(row)), row)
        with self.assertRaises(ValueError):
            database.migrate(row | {"unmapped":True})
