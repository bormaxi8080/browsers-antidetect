"""Exercise the published jq expression without a network connection."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest


DOCS = Path(__file__).resolve().parents[1] / "docs"


class HttpExampleTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("jq"), "Install jq to run the JSON filter example")
    def test_documented_filter_and_output(self):
        guide = (DOCS / "extraction/http-data.md").read_text()
        expression = re.search(r"^jq -c '([^']+)' response.json$", guide, re.M).group(1)
        example = DOCS / "examples/http-records.json"
        output = subprocess.run(
            ["jq", "-c", expression, str(example)], check=True, capture_output=True,
            text=True, timeout=10,
        ).stdout
        self.assertEqual(output, guide.split("```jsonl\n")[1].split("```")[0])
        self.assertEqual([json.loads(line)["state"] for line in output.splitlines()],
                         ["true", "false", "null", "missing"])
