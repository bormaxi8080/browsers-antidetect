import json
from pathlib import Path
import struct
import unittest


class InstallTests(unittest.TestCase):
    def test_portable_install_metadata(self):
        web = Path(__file__).resolve().parents[1] / "web"
        app = json.loads((web / "manifest.webmanifest").read_text())
        for key in ("scope", "start_url", "id"):
            self.assertEqual(app[key], "./")
        self.assertEqual(app["display"], "standalone")
        self.assertTrue(any(i.get("purpose") == "maskable" for i in app["icons"]))
        for image in app["icons"] + [{"src":"assets/apple-touch.png","sizes":"180x180"}]:
            png = (web / image["src"]).read_bytes()
            self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual("%dx%d" % struct.unpack(">II",png[16:24]), image["sizes"])
