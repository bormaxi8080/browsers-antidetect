import csv
import io
import json
import unittest

from scripts import portal


class PortalTests(unittest.TestCase):
    def test_dataset_joins_and_denominators(self):
        data = portal.dataset()
        stats = portal.statistics(data)
        pages = {portal.route(path) for path in portal.catalog.navigation()}
        self.assertEqual(stats["total"], sum(stats["groups"].values()))
        self.assertEqual(stats["total"], sum(stats["status"].values()))
        self.assertEqual(stats["total"], len({r["id"] for r in data["records"]}))
        self.assertTrue(all(r["guide"] in pages for r in data["records"]))
        self.assertEqual(data["version"], data["history"][0]["version"])

    def test_project_and_repository_evidence_in_exports(self):
        rows = portal.dataset()["records"]
        stream = io.StringIO()
        portal.write_csv(rows, stream)
        exported = {row["id"]: row for row in csv.DictReader(io.StringIO(stream.getvalue()))}
        for row in rows:
            for field in ("homepage", "repositoryScope", "licenseNote"):
                self.assertEqual(exported[row["id"]][field], row["details"].get(field, ""))
        self.assertEqual(exported["apify"]["homepage"], "https://apify.com/")
        self.assertEqual(exported["apify"]["website"], "https://docs.apify.com/")

    def test_csv_round_trip_and_spreadsheet_safety(self):
        stream = io.StringIO()
        variants = [{"platforms": ["macOS", "Windows"], "engine": None}]
        portal.write_csv([{"name": 'A, "B"', "details": {"variants": variants}}], stream)
        row, = csv.DictReader(io.StringIO(stream.getvalue()))
        self.assertEqual(row["name"], 'A, "B"')
        self.assertEqual(json.loads(row["variants"]), variants)
        self.assertEqual(row["github"], "")
        for formula in ("+2", " @test", "=3", "\t-1"):
            self.assertEqual(portal.cell(formula), "'" + formula)

    def test_sections_preserve_anchors_and_require_full_coverage(self):
        items = [{"location": "#abc", "title": "A &amp; B", "text": "<p>Two</p> words."}]
        pages = {"docs/index.md": "Home"}
        entry, = portal.search_sections(items, pages)
        self.assertEqual(entry, {"page": "Home", "title": "A & B", "href": "guide/#abc", "text": "Two words."})
        with self.assertRaises(ValueError):
            portal.search_sections([], pages)

    def test_graph_aliases_and_timeline_sources(self):
        data = portal.ecosystem()
        self.assertIn(["Mozilla Foundation", "owns", "Mozilla Corporation"], data["ownership"])
        self.assertIn(["WebKit", "fork in 2013", "Blink"], data["family"])
        self.assertTrue(any("2004" in e["date"] for e in data["timeline"]))
        for event in data["timeline"]:
            self.assertTrue(event["url"].startswith(("https://", "guide/")))

    def test_dna_evidence(self):
        records = portal.dataset()["records"]
        edges = portal.ecosystem(records)["dna"]
        self.assertEqual({e["kind"] for e in edges}, {"base", "fork", "edition", "engine", "successor", "replacement", "runtime", "integration", "target", "migration"})
        edge = edges[0]
        for patch in ({}, {"parent": "missing"}, {"child": edge["parent"]},
                      {"source": "http://example.org"}, {"kind": "owns"}, {"reviewed": "unknown"}):
            with self.assertRaises(ValueError):
                portal.validate_dna([edge, dict(edge, **patch)] if not patch else [dict(edge, **patch)], records)

    def test_dna_milestones_and_roles(self):
        rows = portal.dataset()["records"]
        graph = portal.ecosystem(rows)
        history = graph["dnaHistory"]
        self.assertEqual([x["date"] for x in history], sorted(x["date"] for x in history))
        self.assertEqual([x["date"] for x in history if "arc" in x["products"]],
                         ["2025-09-04", "2025-10-20", "2026-12-22"])
        self.assertTrue(any(e["date"] == "2013-04" and "blink" in e["products"] for e in history))
        self.assertFalse(any("mullvad-browser" in e["products"] and "company" in e for e in history))
        for patch in ({"products": ["missing"]}, {"date": "2001-02-29"}, {"date": "2099"},
                      {"source": "http://example.org"}, {"products": []}, {}):
            with self.assertRaises(ValueError):
                portal.dna_history([history[0], dict(history[0], **patch)], rows, graph["dna"], graph["organizations"])
        for edge in graph["dna"]:
            if edge["kind"] == "runtime":
                with self.assertRaises(ValueError):
                    portal.validate_dna([dict(edge, kind="engine")], rows)

    def test_dna_diffs_include_both_endpoints(self):
        from scripts.release_diff import attach_dna, changes
        rows = {key: {"id": key} for key in ("webkit", "blink", "chromium")}
        edges = [{"parent": "webkit", "child": "blink", "kind": "fork"}]
        events = [{"products": ["blink", "chromium"], "date": "2013-04"}]
        before = {key: row.copy() for key, row in rows.items()}
        attach_dna(rows, edges, events)
        diff = changes(before, rows)
        self.assertEqual(diff["webkit"]["fields"], ["dna.fork"])
        self.assertEqual(diff["blink"]["fields"], ["dna.fork", "dna.history"])
        self.assertEqual(diff["chromium"]["fields"], ["dna.history"])

    def test_dna_separates_integrations_from_lineage(self):
        records = portal.dataset()["records"]
        edges = portal.ecosystem(records)["dna"]
        example = next(e for e in edges if e["child"] == "browserbase-mcp-example")
        self.assertEqual((example["parent"], example["kind"]), ("browserbase", "integration"))
        for patch in (dict(kind="fork"), dict(kind="target"), dict(parent="unknown"),
                      dict(child="browserbase"), dict(scope=" ")):
            with self.assertRaises(ValueError):
                portal.validate_dna([dict(example, **patch)], records)

    def test_agent_dna_and_component_scope(self):
        records = portal.dataset()["records"]
        by_id = {r["id"]: r for r in records}
        edges = portal.ecosystem(records)["dna"]
        indexed = {(e["parent"], e["child"]): e for e in edges}
        for parent, child, kind in [
            ("browser-harness-js", "browser-use", "migration"),
            ("browser-harness", "browser-use", "integration"),
            ("browser-use-cloud", "browser-use", "integration"),
            ("browserbase", "stagehand", "integration"),
            ("stagehand", "browserbase-mcp-example", "integration"),
            ("playwright", "notte", "integration"),
            ("chromium", "clawengine", "target"),
        ]:
            edge = indexed[parent, child]
            self.assertEqual(edge["kind"], kind)
            self.assertIn(edge["source"], [by_id[parent]["github"], by_id[child]["website"], by_id[child]["github"],
                                           *by_id[child]["details"]["sources"]])
        self.assertEqual(by_id["notte"]["license"], "SSPL-1.0")
        self.assertEqual(by_id["notte"]["details"]["model"], "Source available")
        self.assertIsNone(by_id["browser-use-cloud"]["license"])
        self.assertNotEqual(by_id["browser-use-cloud"]["github"], by_id["browser-use"]["github"])
        self.assertEqual(by_id["browserbase-mcp-example"]["status"], "archived")

    def test_reject_unparsed_new_relationships(self):
        with self.assertRaises(ValueError):
            portal.graph("```mermaid\nflowchart LR\n  A --- B\n```")

    def test_public_release_rejects_partial_or_stale_data(self):
        from scripts.verify_pages import verify

        files = {
            "": '<script type="module" src="app.js"></script>', "guide/": "← Catalog",
            "downloads/catalog.json": json.dumps({"version": "1.0.0", "records": [{"icon": {"src": "logo.png"}}],
                                                  "history": [{"version": "1.0.0"}]}),
            "downloads/statistics.json": '{"version":"1.0.0","total":1}',
            "downloads/icon-coverage.json": '{"version":"1.0.0","total":1,"logos":1,"topics":{}}',
            "sections.json": "[{}]", "ecosystem.json": '{"family":[{}]}'
        }
        self.assertEqual(verify("1.0.0", files.get), 1)
        current = {k:v.replace("1.0.0","2.0.0") for k,v in files.items()}
        current["api/v2/index.json"] = '{"version":"2.0.0","schema":2,"snapshots":["2.0.0"]}'
        current["api/v2/audit.json"] = '{"version":"2.0.0","roundTrips":1,"resources":1}'
        self.assertEqual(verify("2.0.0", current.get), 1)
        research = {k:v.replace("2.0.0","2.1.0") for k,v in current.items()}
        register = dict(version="2.1.0", pending=1, byKind={"research":1})
        research["downloads/backlog.json"] = json.dumps(register)
        research["downloads/catalog.json"] = json.dumps(dict(json.loads(research["downloads/catalog.json"]), backlog=register))
        self.assertEqual(verify("2.1.0", research.get), 1)
        research["downloads/backlog.json"] = '{}'
        with self.assertRaisesRegex(ValueError, "Stale research register"):
            verify("2.1.0", research.get)
        current["api/v2/audit.json"] = '{"version":"1.99.0"}'
        with self.assertRaisesRegex(ValueError, "Stale database"):
            verify("2.0.0", current.get)
        with self.assertRaisesRegex(ValueError, "version mismatch"):
            verify("1.0.1", files.get)
        files["downloads/statistics.json"] = '{"version":"1.0.0","total":2}'
        with self.assertRaisesRegex(ValueError, "size mismatch"):
            verify("1.0.0", files.get)
