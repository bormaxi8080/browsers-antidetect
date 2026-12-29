import unittest

from scripts import catalog, portal


class InAppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.apps = {r["details"]["hostApp"]: r for r in portal.dataset()["records"]
                    if r["group"] == "in-app-browsers"}

    def test_host_sources_and_marks(self):
        self.assertTrue({"Facebook", "Instagram", "X"} <= self.apps.keys())
        for app in self.apps.values():
            self.assertEqual(app["icon"]["artwork"], "host")
            self.assertIn(app["website"], app["details"]["sources"])
            self.assertIn("implementation", app["details"])
        self.assertEqual(self.apps["Facebook"]["details"]["variants"][0]["engine"], "Chromium")
        self.assertIsNone(self.apps["X"]["engine"])

    def test_partial_implementation_is_invalid(self):
        details = self.apps["Instagram"]["details"]
        for field in ("sources", "variants", "hostApp", "implementation"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                catalog.check_details({k: v for k, v in details.items() if k != field}, "in-app")
