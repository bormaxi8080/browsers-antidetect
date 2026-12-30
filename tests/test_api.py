import json
import re
import tempfile
import unittest
from hashlib import sha256
from pathlib import Path

from scripts import portal, public_api


class PublicApi(unittest.TestCase):
    def test_static_api(self):
        data = portal.dataset()
        graph = portal.ecosystem()
        graph["releases"] = json.loads((portal.ROOT / "data/channels.json").read_text())
        with tempfile.TemporaryDirectory() as folder:
            public_api.publish(folder, data, graph, portal.statistics(data))
            root = Path(folder) / "api/v1"

            def load(path):
                return json.loads((root / path).read_text())

            hashes = load("checksums.json")
            self.assertEqual(set(hashes), {p.relative_to(root).as_posix() for p in root.rglob("*.json")
                                          if p.name != "checksums.json"})
            for path, digest in hashes.items():
                self.assertEqual(sha256((root / path).read_bytes()).hexdigest(), digest)
            for directory in load("index.json")["directories"].values():
                for item in load(directory):
                    self.assertEqual(load(item["path"])["id"], item["id"])
            schema = load("schemas/product.json")
            rows = load("catalog.json")["records"]
            self.assertEqual(len(rows), len(data["records"]))
            for r, original in zip(rows, data["records"]):
                self.assertTrue(set(schema["required"]) <= r.keys())
                self.assertRegex(r["id"], schema["properties"]["id"]["pattern"])
                self.assertEqual(load("products/" + r["id"] + ".json"), r)
                self.assertFalse({"inventory", "icon", "article"} & r.keys())
                self.assertNotIn("licenseFollowUp", r["details"])
                for k in ("id", "group", "quality", "website", "reviewed", "access"):
                    self.assertEqual(r[k], original[k])
