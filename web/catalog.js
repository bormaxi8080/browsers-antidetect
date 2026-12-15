export const featured = ["google-chrome", "mozilla-firefox", "brave", "apple-safari", "microsoft-edge", "chromium", "opera", "vivaldi"]
export const labels = {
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
    (!params.group || r.group === params.group) && (!params.saved || saved.has(r.id)) &&
    matches([r.name, r.category, r.id, ...r.aliases || [], r.engine, r.license, r.status,
      labels[r.group][0], ...Object.values(r.details), JSON.stringify(r.details.variants || []),
      ...Object.values(r.citation || {})].join(" "), params.q))
  const rank = r => featured.includes(r.id) ? featured.indexOf(r.id) : featured.length
  const alpha = (a, b) => a.name.localeCompare(b.name, "en")
  const score = r => params.q && r.name.toLowerCase().includes(params.q.trim().toLowerCase()) ? -1 : 0
  if (params.sort === "name") return items.sort(alpha)
  if (params.sort === "recent") return items.sort((a, b) => b.reviewed.localeCompare(a.reviewed) || alpha(a, b))
  return items.sort((a, b) => score(a) - score(b) || rank(a) - rank(b) || alpha(a, b))
}

export function sectionsFor(sections, query) {
  return sections.filter(s => (!query && !s.href.includes("#")) ||
    (query && matches([s.page, s.title, s.text].join(" "), query)))
}
