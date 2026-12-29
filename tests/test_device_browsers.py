import csv
import io
import unittest

from scripts import catalog, portal


class DeviceBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in portal.dataset()["records"] if r["group"] == "device-browsers"}

    def test_device_evidence_and_export(self):
        stream = io.StringIO()
        portal.write_csv(self.rows.values(), stream)
        rows = {r["id"]: r for r in csv.DictReader(io.StringIO(stream.getvalue()))}
        self.assertEqual(rows["odin-vidaa"]["firmware"], "VIDAA U8.5")
        self.assertEqual(rows["lg-web-browser"]["inputMethods"], "TV remote")
        for key, row in self.rows.items():
            self.assertTrue(row["icon"]["src"])
            self.assertEqual(rows[key]["deviceFamily"], row["details"]["deviceFamily"])
            self.assertIn(row["website"], row["details"]["sources"])

    def test_incomplete_device_profiles_fail(self):
        d = self.rows["odin-vidaa"]["details"]
        for field in ("deviceFamily", "integration", "variants", "sources"):
            with self.assertRaises(ValueError):
                catalog.check_details({k: v for k, v in d.items() if k != field}, "TV")
        with self.assertRaises(ValueError):
            catalog.check_details(dict(d, integration="Assumed"), "TV")
