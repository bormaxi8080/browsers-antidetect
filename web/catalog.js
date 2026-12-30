export const featured = ["google-chrome", "mozilla-firefox", "brave", "apple-safari", "microsoft-edge", "chromium", "opera", "vivaldi"]
export const labels = {
  "device-browsers": ["Embedded & Device Browsers", "monitor"],
  "in-app-browsers": ["In-App Browsers", "panels-top-left"],
  browsers: ["Browsers", "globe"], antidetect: ["Antidetect", "shield-check"],
  "cloud-browsers": ["Cloud browsers", "cloud"], automation: ["Automation & AI", "bot"],
  scraping: ["Web extraction", "file-code"], extensions: ["Extensions", "puzzle"],
  "research-tools": ["Research tools", "microscope"], publications: ["Publications", "book-open"]
}
export function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, char => ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"})[char])
}

export function link(route, params = {}) {
  const q = new URLSearchParams(Object.entries(params).filter(([, v]) => v != null && v !== ""))
  return "#" + route + (q.size ? "?" + q : "")
}

export function matches(text, query = "") {
  const source = text.toLowerCase()
  return query.toLowerCase().trim().split(/\s+/).every(term => source.includes(term))
}

export function select(records, params, saved) {
  const items = records.filter(r =>
    accepts(r, params) && (!params.group || r.group === params.group) && (!params.saved || saved.has(r.id)) &&
    matches([r.name, r.category, r.id, ...r.aliases || [],
      ...(r.automationConfigs || []).flatMap(c => [c.compatibility, c.deployment, ...c.interfaces]),
      ...Object.values(r.extensionPackages || {}).flatMap(e => [e.identifier,e.slug,e.publisher]), r.engine, r.license, r.status,
      labels[r.group][0], ...Object.values(r.details), JSON.stringify(r.details.variants || []),
      ...Object.values(r.profileFacts || {}).map(f => f.value), ...Object.values(r.citation || {})].join(" "), params.q))
  const rank = r => featured.includes(r.id) ? featured.indexOf(r.id) : featured.length
  const alpha = (a, b) => a.name.localeCompare(b.name, "en")
  const score = r => params.q && r.name.toLowerCase().includes(params.q.trim().toLowerCase()) ? -1 : 0
  if (params.sort === "name") return items.sort(alpha)
  if (params.sort === "recent") return items.sort((a, b) => b.reviewed.localeCompare(a.reviewed) || alpha(a, b))
  return items.sort((a, b) => score(a) - score(b) || rank(a) - rank(b) || alpha(a, b))
}

export function sectionsFor(sections, query) {
  if (!query) return sections.filter(s => !s.href.includes("#"))
  const hits = sections.filter(s => matches([s.page, s.title, s.text].join(" "), query))
  const term = query.trim().toLowerCase()
  const exact = s => s.title.toLowerCase() === term
  return [...hits.filter(exact), ...hits.filter(s => !exact(s))]
}

// Editorial routes derived from the same reviewed fields as the catalog.
const historical = r => r.details.lifecycle?.includes("Historical")
const category = (...names) => r => names.includes(r.category)
export const useCases = [
  ["browser", "Choose a browser", "Compare desktop and mobile editions by platform and engine. Historical entries have a separate route.",
    r => r.group === "browsers" && !historical(r)],
  ["privacy", "Research privacy", "Check storage, fingerprinting research and privacy notices. A match is not a safety rating.",
    r => r.details.advisory || category("Privacy","Privacy and storage","Privacy research")(r) || r.group === "publications" && /fingerprinting|fp-|shape-shifter/.test(r.id)],
  ["engines", "Explore engines", "Find engine documentation and embedded runtimes. Host applications can use different runtime versions.",
    category("Engine documentation","Embedded Runtimes")],
  ["automation", "Automate browsers", "Compare frameworks, protocols and remote automation. Check platform support before choosing a tool.",
    r => r.group === "automation" || r.category === "Hosted automation"],
  ["agents", "Build AI agents", "Explore agent tools, interfaces and integrations. Examples may cover only one workflow.",
    category("AI workspace","Agent or integration","Agent SDK","Hosted browser agent","Agent interface","AI browser agent","Computer use","AI browser","MCP server","Agent integration")],
  ["extraction", "Extract web data", "Find crawlers, parsers and data services. HTTP clients alone do not render pages.",
    r => r.group === "scraping" && r.category !== "Screenshot service"],
  ["capture", "Capture pages", "Compare screenshots, web archives and evidence tools. Archive lookup depends on prior captures.",
    r => category("Archiving","Evidence capture","Screenshot service","Screenshot API","Research capture","Web archive","Archive lookup")(r) || r.id === "stillio"],
  ["monitoring", "Monitor changes", "Track page changes. Check scheduling and alert options with each provider.",
    category("Change monitoring")],
  ["cloud", "Run remote browsers", "Explore remote sessions and hosted agents. Some tools require your own infrastructure.",
    r => r.group === "cloud-browsers" || r.category === "Hosted browser agent"],
  ["history", "Historical browsers", "Study earlier browsers and device editions. Historical status does not establish a support end date.",
    r => ["browsers","device-browsers","in-app-browsers","antidetect"].includes(r.group) && historical(r)]
].map(([id,title,note,matches]) => ({id,title,note,matches}))

export function documentation(r) {
  return r.profileFacts?.Documentation?.source || [r.website, r.details.homepage, ...r.details.sources || []].find(url =>
    typeof url === "string" && /^https?:\/\/(?:docs?\.|[^?#]+\/docs?(?:umentation)?(?:[/?#]|$))/i.test(url))
}

const accessFacets = {pricing:"Pricing", billing:"Billing", account:"Registration", card:"Payment card", deployment:"Plan deployment"}
const accessKeys = Object.keys(accessFacets)
const accessValue = (plan,key) => plan[key] ?? "Unverified"

export function matchingPlans(row, filters) {
  return (row.access || []).filter(plan =>
    accessKeys.every(key => !filters[key] || accessValue(plan,key) === filters[key] ||
      (filters[key] === "Not required" && plan[key] === "Optional")))
}

export const facets = {
  ...accessFacets,
  researchGap:"Research gap", qualityField:"Catalog field", fieldStatus:"Evidence status",
  useCase:"Use case", hosting:"Hosting evidence", api:"API evidence", docs:"Documentation link", releaseLink:"Release link", notice:"Catalog notice",
  getRedirects:"GET redirects",
  extractionWorkflow:"Extraction workflow", resultType:"Example result",
  pdfOutput:"PDF output", captureSchedule:"Scheduled capture",
  runtimeType:"Runtime type",
  kioskType:"Kiosk deployment",
  renderingMode:"Rendering mode", handheldType:"Handheld application", consoleType:"Console type", deviceMaker:"Device manufacturer", deviceFamily:"Device family", integration:"Integration type",
  artwork:"Card artwork", badge:"Documented badge",
  hostApp:"Host application", execution:"Automation deployment", interface:"Automation interface", host:"Extension browser", manifest:"Extension manifest", country:"Publisher or origin country", countryBasis:"Country evidence", lifecycle:"Lifecycle", coverage:"Field coverage", platform:"Platform", engine:"Engine", runtime:"JavaScript runtime", model:"Source model",
  publisher:"Publisher or project", channel:"Release channel", storage:"Profile storage",
  license:"Repository license", status:"Status", github:"GitHub repository", category:"Specialty"
}

function values(r, key) {
  const d = r.details
  if (key === "researchGap") {
    const states = Object.values(r.fieldStatus || {})
    return [r.researchTasks?.length && "Needs research", states.includes("Unknown") && "Missing metadata",
      !r.icon?.src && "Missing artwork", states.includes("Unverified") && "Unverified evidence"].filter(Boolean)
  }
  if (key === "artwork") return [r.icon?.src ? "Project image" : "Topic symbol"]
  if (key === "badge") return [d.countryCode && "Country flag", d.variants?.length && "Platform",
    d.extensionHosts?.length && "Extension host"].filter(Boolean)
  if (accessKeys.includes(key)) return (r.access || []).map(plan => accessValue(plan,key))
  if (key === "qualityField") return Object.keys(r.fieldStatus || {}).filter(k => r.fieldStatus[k] !== "Not applicable")
  if (key === "fieldStatus") return Object.values(r.fieldStatus || {})
  if (key === "useCase") return useCases.filter(c => c.matches(r)).map(c => c.id)
  if (key === "hosting") {
    const tags = []
    if (d.channels?.some(c => ["Hosted API","Hosted service"].includes(c))) tags.push("Hosted")
    if (d.channels?.includes("Self-hosted") || d.storage?.some(s => s.startsWith("Self-hosted"))) tags.push("Self-hosted")
    return tags
  }
  if (key === "api") return d.channels?.includes("Hosted API") ? ["Hosted API"] : []
  if (key === "docs") return documentation(r) ? ["Linked"] : []
  if (key === "releaseLink") return d.releases ? ["Linked"] : []
  if (key === "notice") return d.advisory ? [d.advisoryType || "Privacy notice"] : []
  if (key === "coverage") {
    const states = Object.values(r.quality || {})
    return states.length ? [states.some(v => v === "Unknown" || v === "Not reviewed") ? "Has gaps" : "Complete"] : []
  }
  if (key === "execution") return (r.automationConfigs || []).map(c => c.deployment)
  if (key === "interface") return (r.automationConfigs || []).flatMap(c => c.interfaces)
  if (key === "manifest") return Object.values(r.extensionPackages || {}).map(e => "MV" + e.manifest)
  if (key === "host") return d.extensionHosts || []
  if (key === "lifecycle") return d.lifecycle || []
  if (key === "github") return [r.github ? "Linked" : "No link"]
  if (key === "channel") return d.channels || []
  if (key === "storage") return d.storage || []
  if (key === "platform") return (d.variants || []).flatMap(v => v.platforms)
  if (key === "engine" || key === "runtime") {
    return (d.variants || []).map(v => key === "engine" ? v.engine : v.javascript)
  }
  return [d[key] ?? r[key]]
}

export function options(records, key) {
  return [...new Set(records.flatMap(r => values(r, key)).filter(Boolean))].sort()
}

export function editionMatch(r, p) {
  if (!p.platform && !p.engine && !p.runtime) return "No edition filter"
  let fallback = null
  for (const v of r.details.variants || []) {
    if (p.platform && !v.platforms.includes(p.platform)) continue
    if (p.engine && v.engine && v.engine !== p.engine) continue
    if (p.runtime && v.javascript && v.javascript !== p.runtime) continue
    if ((!p.engine || v.engine) && (!p.runtime || v.javascript)) return "Documented"
    // Require at least one positive match within this same edition.
    if (p.platform || (p.engine && v.engine) || (p.runtime && v.javascript)) fallback = "Unconfirmed"
  }
  return fallback
}

function accepts(r, p) {
  if (p.execution && p.interface && !r.automationConfigs?.some(c =>
    c.deployment === p.execution && c.interfaces.includes(p.interface))) return false
  if (p.host && p.manifest && "MV" + r.extensionPackages?.[p.host]?.manifest !== p.manifest) return false
  if (accessKeys.some(key => p[key]) && !matchingPlans(r,p).length) return false
  if (p.qualityField && p.fieldStatus && r.fieldStatus?.[p.qualityField] !== p.fieldStatus) return false
  if (p.since && r.reviewed < p.since) return false
  const match = editionMatch(r, p)
  if (!match || (match === "Unconfirmed" && p.evidence !== "include")) return false
  return Object.keys(facets).every(k =>
    accessKeys.includes(k) || (k === "qualityField" && p.fieldStatus) || ["platform","engine","runtime"].includes(k) || !p[k] || values(r,k).includes(p[k]))
}

export function comparison(input, index) {
  return [...new Set((input || "").split(","))].filter(id => index.has(id)).slice(0, 4)
}

export function asCSV(rows, columns) {
  function quote(value) {
    const text = value && typeof value === "object" ? JSON.stringify(value) : String(value ?? "")
    return '"' + (/^\s*[=+@-]/.test(text) ? "'" : "") + text.replaceAll('"', '""') + '"'
  }
  const lines = rows.map(r => columns.map(field => r[field] ?? r.details[field]))
  return "\ufeff" + [columns, ...lines].map(row => row.map(quote).join(",")).join("\r\n") + "\r\n"
}

export function publicationSearch(records, p) {
  const material = {"DOI":"doi","Full text":"fullText","Code":"code","Dataset":"dataset","Research materials":"artifact"}
  const query = (p.q || "").replace(/^https?:\/\/(dx\.)?doi\.org\//i,"")
  return records.filter(r => {
    const c = r.citation
    return c && (!p.year || String(c.year) === p.year) && (!p.topic || c.topics.includes(p.topic)) &&
      (!p.venue || c.venue === p.venue) && (!p.material || c[material[p.material]]) &&
      matches([r.name,c.title,c.year,c.venue,c.doi,...c.authors,...c.affiliations,...c.topics,
        c.abstract,c.methods,c.limitation].join(" "),query)
  }).sort((a,b) => b.citation.year - a.citation.year || a.citation.title.localeCompare(b.citation.title,"en"))
}
