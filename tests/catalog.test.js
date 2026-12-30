import test from "node:test"
import assert from "node:assert/strict"
import {readFileSync} from "node:fs"
import {publicationSearch, matchingPlans, useCases, documentation, options, link, select, escapeHtml, sectionsFor} from "../web/catalog.js"

const {records} = JSON.parse(readFileSync("dist/downloads/catalog.json"))
const sections = JSON.parse(readFileSync("dist/sections.json"))

test("search joins terms across fields and supports aliases", () => {
  assert.equal(select(records, {q:"CHROME google"})[0].id, "google-chrome")
  assert.equal(select(records, {group:"browsers", q:"playwright"}).length, 0)
  const item = records.find(r => r.aliases?.length)
  if (item) assert.ok(select(records, {q:item.aliases[0]}).includes(item))
})

test("public viewer aliases and Browser Harness languages resolve to the correct sources", () => {
  const matches = (group, q) => select(records, {group, q}).map(r => r.website)
  for (const query of ["Anonymous Facebook Viewer", "Browse Facebook Without an Account"]) {
    assert.deepEqual(matches("research-tools", query), ["https://peekvoya.com/"])
  }
  const python = "https://github.com/browser-use/browser-harness"
  const js = "https://github.com/browser-use/browser-harness-js"
  assert.deepEqual(matches("automation", "Browser Harness Python"), [python])
  for (const language of ["JS", "JavaScript", "TypeScript"]) {
    assert.deepEqual(matches("automation", "Browser Harness " + language), [js])
  }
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

import {comparison, asCSV} from "../web/catalog.js"

test("engine and runtime must match the same platform", () => {
  const duck = records.filter(r => r.id === "duckduckgo")
  for (const extra of [{engine:"WebKit"}, {runtime:"JavaScriptCore"}]) {
    assert.equal(select(duck,{platform:"Android", ...extra}).length, 0)
    assert.equal(select(duck,{platform:"macOS", ...extra}).length, 1)
  }
  assert.equal(select(duck,{since:"2099-01-01"}).length, 0)
  assert.equal(select(records,{storage:"Local",q:"Kameleo"}).length, 1)
  assert.ok(select(records,{github:"Linked"}).every(r => r.github))
})

test("comparison ignores missing and duplicate IDs and caps at four", () => {
  const ids = new Set(["a","b","c","d","e"])
  assert.deepEqual(comparison("a,a,unknown,b,c,d,e",ids),["a","b","c","d"])
})

test("filtered CSV preserves commas and protects formula-like cells", () => {
  const text = asCSV([{name:'A, "B"', details:{summary:" @formula"}}],["name","summary"])
  assert.ok(text.includes('"A, ""B"""'))
  assert.ok(text.includes("' @formula"))
})

test("GitHub Sponsor and the README use the same OSINTech account", () => {
  const funding = readFileSync(".github/FUNDING.yml", "utf8")
  assert.match(funding, /^buy_me_a_coffee:\s+osintech$/m)
  const readme = readFileSync("README.md", "utf8")
  const url = "https://buymeacoffee.com/osintech"
  const button = readme.indexOf(`[![Buy Me a Coffee](web/assets/buy-me-a-coffee.svg)](${url})`)
  assert.ok(button >= 0 && button < readme.indexOf("img/catalogue.png"))
  assert.ok(readme.includes(`[buy me a coffee](${url})`))
})

test("the README preview is a real PNG linked to the catalog", () => {
  const readme = readFileSync("README.md","utf8")
  assert.ok(readme.includes("](img/catalogue.png)](https://browsers.osintech.dev/)"))
  const png = readFileSync("img/catalogue.png")
  assert.equal(png.subarray(0,8).toString("hex"), "89504e470d0a1a0a")
  assert.ok(png.readUInt32BE(16) >= 1200)
  assert.ok(png.readUInt32BE(20) >= 720)
})

test("Linked Helper aliases resolve to the desktop LinkedIn automation app", () => {
  for (const q of ["Linked Helper", "LinkedHelper 2"]) {
    const [app] = select(records, {group:"automation", q, platform:"Linux"})
    assert.equal(app.id, "linked-helper")
    assert.equal(app.website, "https://www.linkedhelper.com/")
    assert.equal(app.category, "LinkedIn automation")
    assert.equal(select([app], {platform:"Android"}).length, 0)
  }
})

test("Blood Browser resolves to one runtime with separate website and repository links", () => {
  const hits = select(records, {q:"BloodBrowser", group:"automation", platform:"macOS"})
  assert.equal(hits.length, 1)
  assert.equal(hits[0].id, "blood-browser")
  assert.equal(hits[0].icon.src, "assets/marks/automation/blood-browser.svg")
  assert.equal(hits[0].website, "https://bloodbrowser.context.dev/")
  assert.equal(hits[0].github, "https://github.com/context-dot-dev/blood-browser")
})

test("Madify has a Windows browser card, original icon and scoped transfer notice", () => {
  const hits = select(records, {q:"Madify", group:"browsers", platform:"Windows"})
  assert.equal(hits.length, 1)
  const [app] = hits
  assert.equal(app.id, "madify")
  assert.equal(app.github, "https://github.com/madriztra/Madify-Source")
  assert.equal(app.details.releases, "https://github.com/madriztra/Madify/releases")
  assert.equal(app.icon.src, "assets/marks/browsers/madify.png")
  assert.equal(app.details.advisoryType, "Data transfer")
  assert.ok(app.details.sources.includes("https://getmadify.github.io/privacy.html"))
  assert.equal(select(hits, {platform:"macOS"}).length, 0)
})

test("Firefox Focus never mixes Android and iOS engines and runtimes", () => {
  const focus = records.filter(r => r.name === "Firefox Focus")
  assert.equal(focus.length, 1)
  for (const platform of [undefined, "Android"]) {
    assert.equal(select(focus, {platform, engine:"Gecko", runtime:"SpiderMonkey"}).length, 1)
    assert.equal(select(focus, {platform, engine:"Gecko", runtime:"JavaScriptCore"}).length, 0)
  }
  assert.equal(select(focus, {platform:"iOS", engine:"Gecko"}).length, 0)
})

test("every static resource has its own canonical URL, social metadata and sitemap entry", () => {
  const sitemap = readFileSync("dist/sitemap.xml", "utf8")
  for (const {id} of records) {
    const path = "resources/" + id + "/"
    const url = "https://browsers.osintech.dev/" + path
    const html = readFileSync("dist/" + path + "index.html", "utf8")
    assert.ok(html.includes(`rel="canonical" href="${url}"`), id)
    assert.ok(html.includes(`property="og:url" content="${url}"`), id)
    assert.match(html, /property="og:description" content="[^"]+"/)
    assert.ok(html.includes("#resource/" + id + '"'), id)
    assert.ok(sitemap.includes(">" + url + "<"), id)
  }
})

test("download platforms stay distinct from profile choices", () => {
  const gx = records.filter(r => r.id === "opera-gx")
  const more = records.filter(r => r.id === "morelogin")
  for (const platform of ["Windows", "macOS", "Linux"]) {
    assert.equal(select(gx, {platform, engine:"Blink", runtime:"V8"}).length, 1)
    assert.equal(select(more, {platform}).length, 1)
    assert.equal(select(more, {platform, engine:"Blink"}).length, 0)
  }
  assert.equal(select(more, {platform:"Android"}).length, 0)
})

test("partial edition results require positive evidence and reject conflicts", () => {
  const p = {platform:"Windows", engine:"Blink", evidence:"include"}
  const more = records.filter(r => r.id === "morelogin")
  assert.equal(select(more,p).length, 1)
  assert.equal(select(more,{...p,platform:""}).length, 0)
  assert.equal(select(more,{...p,platform:"Android"}).length, 0)
  const gx = records.filter(r => r.id === "opera-gx")
  assert.equal(select(gx,{...p,runtime:"SpiderMonkey"}).length, 0)
})

test("historical and outdated labels have independent evidence", () => {
  const ids = lifecycle => select(records,{lifecycle}).map(r => r.id)
  const past = ids("Historical"), unsupported = ids("Outdated")
  assert.ok(past.includes("browserbase-mcp-example") && !unsupported.includes("browserbase-mcp-example"))
  assert.ok(!past.includes("selenium-wire") && unsupported.includes("selenium-wire"))
  for (const id of ["internet-explorer-11","netscape-navigator-9","microsoft-edge-legacy","adobe-flash-player"])
    assert.ok(past.includes(id) && unsupported.includes(id))
  for (const id of ["microsoft-edge","lightning-browser","bromite","sigmaos"])
    assert.ok(!unsupported.includes(id))
})

test("library returns exact glossary titles ahead of incidental references", () => {
  for (const [query, id] of [["CDP","cdp"], ["rAg","rag"], ["HTTP 429","http-429"]]) {
    assert.equal(sectionsFor(sections, query)[0].href, "guide/research/glossary/#" + id)
  }
})

test("use cases are distinct, overlap and compose with reviewed filters", () => {
  const examples = {browser:"google-chrome",privacy:"privacytests",engines:"webkit",automation:"playwright",
    agents:"browser-use",extraction:"selectolax",capture:"stillio",monitoring:"stillio",cloud:"steel",history:"internet-explorer-11"}
  assert.deepEqual(useCases.map(c => c.id),Object.keys(examples))
  for (const [useCase,id] of Object.entries(examples))
    assert.ok(select(records,{useCase}).some(r => r.id === id),useCase)
  assert.ok(select(records,{useCase:"browser"}).every(r => !r.details.lifecycle?.includes("Historical")))
  const both = select(records,{useCase:"cloud",hosting:"Self-hosted",api:"Hosted API",docs:"Linked",github:"Linked"})
  assert.ok(both.some(r => r.id === "steel"))
  assert.ok(both.every(r => documentation(r) && r.github && r.details.channels.includes("Hosted API")))
  assert.equal(select(records,{useCase:"unknown"}).length,0)
  for (const key of ["docs","notice","hosting","releaseLink","api"]) assert.ok(options(records,key).length)
  assert.equal(documentation({website:"https://example.org/?next=/docs/",details:{}}),undefined)
})

test("evidence and field filters match the same field and allow explicit exclusions", () => {
  const rows = [{...records[0],fieldStatus:{website:"Verified",license:"Unknown",engine:"Not applicable"}}]
  assert.equal(select(rows,{qualityField:"license",fieldStatus:"Verified"}).length,0)
  assert.equal(select(rows,{qualityField:"license",fieldStatus:"Unknown"}).length,1)
  assert.equal(select(rows,{qualityField:"engine"}).length,0)
  assert.equal(select(rows,{qualityField:"engine",fieldStatus:"Not applicable"}).length,1)
  assert.equal(select(rows,{fieldStatus:"Unknown"}).length,1)
  assert.equal(select(rows,{qualityField:"website",fieldStatus:"Verified",q:"impossibleQuery"}).length,0)
})

test("explicit support links and scoped ownership are discoverable", () => {
  const firefox = records.find(r => r.id === "mozilla-firefox")
  assert.equal(documentation(firefox),"https://support.mozilla.org/en-US/products/firefox")
  assert.ok(select(records,{q:"Atlassian Corporation"}).some(r => r.id === "dia"))
  assert.ok(select(records,{q:"Mozilla Foundation",docs:"Linked"}).includes(firefox))
})

test("eligibility, price and deployment must belong to one offer", () => {
  const cloud = records.find(r => r.id === "firecrawl")
  assert.equal(matchingPlans(cloud,{pricing:"Freemium",card:"Required"}).length,0)
  assert.equal(matchingPlans(cloud,{deployment:"Self-hosted",billing:"No charge"}).length,0)
  assert.equal(matchingPlans(cloud,{billing:"Pay as you go",card:"Required"})[0].amount,"5")
  assert.equal(select([cloud],{billing:"No charge",card:"Required"}).length,0)
  assert.equal(select([cloud],{pricing:"Freemium",card:"Not required"}).length,1)
  const firefox = records.find(r => r.id === "mozilla-firefox")
  assert.equal(matchingPlans(firefox,{account:"Not required"}).length,1)
  assert.equal(matchingPlans(firefox,{card:"Not required"}).length,0)
  assert.equal(select([{...firefox,access:[]}],{pricing:"Free"}).length,0)
  assert.equal(select(records,{pricing:"Free trial",card:"Not required"}).some(r=>r.id==="stillio"),true)
})

test("artwork partitions records and badge filters compose with platforms", () => {
  assert.equal(select(records,{artwork:"Topic symbol"}).length, records.filter(r => !r.icon.src).length)
  assert.equal(select(records,{artwork:"Project image"}).length, records.filter(r => r.icon.src).length)
  for (const [badge,key] of [["Country flag","countryCode"],["Extension host","extensionHosts"],["Platform","variants"]]) {
    assert.equal(select(records,{badge}).length, records.filter(r => r.details[key]?.length).length)
  }
  assert.ok(select(records,{badge:"Platform",platform:"Docker",artwork:"Project image"}).some(r => r.id === "steel"))
})

test("organization views link only documented roles and handle stale snapshots", async () => {
  const {ecosystem,organizationLinks} = await import("../web/ecosystem.js")
  const data = JSON.parse(readFileSync("dist/ecosystem.json"))
  assert.equal(organizationLinks(data.organizations,"chromium"),"")
  assert.equal(organizationLinks(undefined,"arc"),"")
  for (const [company,org] of Object.entries(data.organizations.entities)) {
    const html = ecosystem({records},data,{view:"ownership",company})
    assert.ok(html.includes(escapeHtml(org.name)))
    for (const id of Object.keys(org.products)) {
      assert.ok(html.includes("#resource/"+id))
      assert.ok(organizationLinks(data.organizations,id).includes("company="+company))
    }
  }
  assert.match(ecosystem({records},data,{view:"ownership",company:"__proto__"}),/Unknown organization/)
})

test("company API preserves diagram IDs and resolves profile and control links", () => {
  const read = file => JSON.parse(readFileSync("dist/api/v1/" + file))
  const snapshot = read("ecosystem.json").organizations
  const companies = read("companies/index.json").map(row => read(row.path))
  assert.deepEqual(companies.map(c => c.slug).sort(),Object.keys(snapshot.entities).sort())
  for (const c of companies) {
    assert.deepEqual(c.entity,snapshot.entities[c.slug])
    assert.equal(c.reviewed,snapshot.reviewed)
    assert.equal(new URL(c.profile).hash,"#ecosystem?view=ownership&company="+c.slug)
    assert.deepEqual(c.control,snapshot.relationships.filter(r => [r.parent,r.child].includes(c.slug)))
  }
  const legacy = read("companies/the-browser-company.json")
  assert.equal(legacy.slug,"browser-company")
  assert.ok(legacy.relationships.length)
})

test("DNA matches edition pairs, evidence dates and independent organization roles", async () => {
  const {dnaSelection} = await import("../web/ecosystem.js")
  const data = JSON.parse(readFileSync("dist/ecosystem.json"))
  const choose = p => dnaSelection(records,data,p)
  const ids = p => choose(p).browsers.map(b => b.id)
  assert.ok(ids({engine:"Gecko",runtime:"SpiderMonkey"}).includes("firefox-focus"))
  assert.ok(!ids({engine:"Gecko",runtime:"JavaScriptCore"}).includes("firefox-focus"))
  assert.ok(ids({country:"United States",status:"Historical",period:"2021"}).includes("microsoft-edge-legacy"))
  assert.ok(!ids({period:"2026"}).includes("mozilla-firefox"))
  assert.deepEqual(ids({kind:"replacement"}).sort(),["arc","dia"])
  assert.deepEqual(ids({developer:"The Browser Company of New York Inc.",status:"retired"}),["arc"])
  assert.ok(!ids({developer:"Atlassian Corporation"}).includes("arc"))
  assert.equal(choose({period:"2010s"}).events.every(e => e.date.startsWith("201")),true)
  assert.ok(ids({kind:"runtime"}).includes("javascriptcore"))
  assert.ok(ids({publisher:"Microsoft",engine:"Blink"}).includes("microsoft-edge"))
})

test("the history download matches the public API and keeps product scope", async () => {
  const {ecosystem} = await import("../web/ecosystem.js")
  const history = JSON.parse(readFileSync("dist/downloads/history.json"))
  const data = JSON.parse(readFileSync("dist/api/v1/ecosystem.json"))
  for (const [key,value] of Object.entries(history)) assert.deepEqual(data[key],value)
  for (const row of history.graveyard) {
    const html = ecosystem({records},data,{view:"graveyard",entry:row.id})
    assert.ok(html.includes(escapeHtml(row.name)))
    assert.ok(html.includes(escapeHtml(row.source)))
    assert.equal(html.includes("Reason or context"),Boolean(row.reason))
    if (row.next) assert.ok(html.includes("#resource/"+row.next[0]))
  }
  const unknown = ecosystem({records},data,{view:"graveyard",entry:"<script>"})
  assert.ok(unknown.includes("No transitions match"))
  assert.ok(!unknown.includes("<script>"))
})

test("publication calendar, dated snapshots and API agree", () => {
  const get = file => JSON.parse(readFileSync("dist/downloads/"+file))
  const calendar = get("release-calendar.json")
  assert.deepEqual(calendar, JSON.parse(readFileSync("dist/api/v1/ecosystem.json")).releaseCalendar)
  const ids = new Set(calendar.publications.map(p => p.id))
  assert.equal(ids.size, calendar.publications.length)
  for (const event of get("release-events.json")) {
    assert.equal(ids.has("event-"+event.id),event.basis !== "month")
  }
  for (const day of calendar.snapshots) {
    assert.ok(get("channel-archive/"+day+".json").every(row => row.checked <= day))
  }
  const ics = readFileSync("dist/downloads/releases.ics","utf8").replaceAll("\r\n ","")
  assert.equal(ics.match(/BEGIN:VEVENT/g).length,ids.size)
  for (const id of ids) assert.ok(ics.includes("UID:"+id+"@browsers.osintech.dev"))
})

test("automation interfaces match the same deployment", () => {
  const sample = [{...records.find(r => r.id === "steel"), automationConfigs:[
    {deployment:"Hosted",interfaces:["HTTP"]}, {deployment:"Self-hosted",interfaces:["CDP"]}
  ]}]
  assert.equal(select(sample,{execution:"Hosted",interface:"CDP"}).length,0)
  assert.equal(select(sample,{execution:"Self-hosted",interface:"CDP"}).length,1)
  assert.ok(select(records,{execution:"Hosted",interface:"WebDriver"}).some(r => r.id === "browserstack"))
  assert.ok(select(records,{execution:"Local",interface:"MCP"}).every(r => r.category !== "Protocol"))
})

test("publication search combines DOI, affiliation and material", () => {
  const lookup = p => publicationSearch(records,p).map(r => r.id)
  assert.deepEqual(lookup({q:"https://doi.org/10.56553/popets-2025-0038"}),["popets-2025-0038"])
  assert.ok(lookup({q:"CISPA",year:"2024"}).includes("state-of-the-krawlers-usenix-security-2024"))
  assert.ok(lookup({topic:"agents",material:"Dataset"}).includes("popets-2026-0140"))
  assert.equal(lookup({year:"2024",topic:"agents",material:"Dataset"}).length,0)
})

test("research gaps distinguish unresolved records, topic art and field evidence", () => {
  const rules = {
    "Needs research":r => r.researchTasks?.length,
    "Missing artwork":r => !r.icon?.src,
    "Missing metadata":r => Object.values(r.fieldStatus).includes("Unknown"),
    "Unverified evidence":r => Object.values(r.fieldStatus).includes("Unverified")
  }
  for (const [researchGap, rule] of Object.entries(rules)) {
    const rows = select(records,{researchGap})
    assert.ok(rows.length)
    assert.deepEqual(new Set(rows.map(r => r.id)),new Set(records.filter(rule).map(r => r.id)))
  }
  assert.ok(select(records,{researchGap:"Needs research",group:"browsers"}).every(r => r.group === "browsers"))
})
