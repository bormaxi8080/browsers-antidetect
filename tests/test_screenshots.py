import unittest

from scripts import catalog, portal


class ScreenshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in catalog.read_yaml("data/research-tools.yaml")
                    if r["category"] == "Screenshot API"}

    def test_output_and_scheduling_are_independent(self):
        def matching(key, value):
            return {k for k, row in self.rows.items() if row["details"][key] == value}

        self.assertEqual(matching("captureSchedule", "External"), {"screenshotapi-to", "screenshotone"})
        self.assertEqual(matching("captureSchedule", "Built-in (eligible plans)"), {"screenshotapi-net"})
        self.assertEqual(matching("pdfOutput", "Unverified"), {"apiflash", "screenshotlayer"})
        self.assertEqual(self.rows["screenshotapi-net"]["details"]["changeDetection"], "Unverified")
        self.assertEqual(self.rows["screenshotlayer"]["status"], "listed")
        self.assertTrue(catalog.CAPTURE_FIELDS.keys() <= set(portal.FIELDS))

    def test_reject_missing_or_unsupported_claims(self):
        row = self.rows["apiflash"]
        for patch in ({"sources": []}, {"pdfOutput": "No"}, {"changeDetection": "Job history"}):
            with self.subTest(patch=patch), self.assertRaisesRegex(ValueError, "invalid capture"):
                catalog.check_details({**row["details"], **patch}, "sample")
        with self.assertRaisesRegex(ValueError, "inconsistent screenshot"):
            catalog.check_record({**row, "category": "Archive"}, "sample")
