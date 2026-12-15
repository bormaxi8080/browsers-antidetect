import test from "node:test"
import assert from "node:assert/strict"
import {readFileSync} from "node:fs"
import {link, select, escapeHtml, sectionsFor} from "../web/catalog.js"

const {records} = JSON.parse(readFileSync("dist/downloads/catalog.json"))
const sections = JSON.parse(readFileSync("dist/sections.json"))

test("search joins terms across fields and supports aliases", () => {
  assert.equal(select(records, {q:"CHROME google"})[0].id, "google-chrome")
  assert.equal(select(records, {group:"browsers", q:"playwright"}).length, 0)
  const item = records.find(r => r.aliases?.length)
  if (item) assert.ok(select(records, {q:item.aliases[0]}).includes(item))
})

test("saved IDs and categories intersect", () => {
  const saved = new Set(["brave", "playwright", "stale-id"])
  assert.deepEqual(select(records, {saved:"1", group:"browsers"}, saved).map(r => r.id), ["brave"])
})

test("section search indexes article bodies", () => {
  assert.ok(sectionsFor(sections, "Wilson").some(s => s.href.startsWith("guide/fingerprinting/measurement/")))
  assert.equal(sectionsFor(sections, "").length, new Set(sections.map(s => s.href.split("#")[0])).size)
})

test("URL parameters and markup are escaped separately", () => {
  assert.equal(link("catalog", {q:"A & B", page:""}), "#catalog?q=A+%26+B")
  assert.equal(escapeHtml('<"x">'), "&lt;&quot;x&quot;&gt;")
})
