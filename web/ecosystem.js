import {familyTree} from "./family.js"
import {worldMap} from "./world.js"
import {escapeHtml as h, link, labels} from "./catalog.js"

const tabs = {family:"Family tree",world:"Browser World Map",dna:"Browser DNA",ownership:"Ownership map",timeline:"Timeline",graveyard:"Graveyard",releases:"Release tracker",tv:"TV engines",statistics:"Statistics"}
const product = {Firefox:"mozilla-firefox", Chrome:"google-chrome", Edge:"microsoft-edge",
  IceCat:"gnu-icecat", Safari:"apple-safari", "Mullvad Browser":"mullvad-browser"}

function recordId(name) {
  return product[name] || name.toLowerCase().replaceAll(" ", "-")
}

export function relations(id, data) {
  return ["family", "ownership"].flatMap(view => data[view].flatMap(([a, verb, b]) => {
    if (![a,b].some(name => recordId(name) === id)) return []
    const node = recordId(a) === id ? a : b
    return [{view, node, text:[a,verb,b].join(" → "), other:recordId(node === a ? b : a)}]
  }))
}

function graph(view, edges, params, records) {
  const nodes = [...new Set(edges.flatMap(([a,,b]) => [a,b]))].sort()
  const selected = nodes.includes(params.node) && params.node
  const filtered = edges.filter(([a,,b]) => !selected || [a,b].includes(selected))
  const zoom = ["85","100","120","140"].includes(params.zoom) ? params.zoom : "100"
  const target = node => h(link("ecosystem", {view, zoom, node: node === selected ? "" : node}))
  const nodeLink = name => `<a class="vertex" href="${target(name)}" aria-current="${name === selected}">${h(name)}</a>`
  const id = selected && recordId(selected)
  const detail = records.some(r => r.id === id) ? `<a class="more" href="#resource/${id}">View ${h(selected)} record →</a>` : ""
  return `<p>${view === "family" ? "Follow code lineage, rendering engines and embedding relationships." : "Distinguish corporate ownership, product development and collaboration."}
    Select a name to see its connections.</p>
    <div class="links"><label>Focus on <select class="box" id="node"><option value="">All nodes</option>
    ${nodes.map(n => `<option ${n === selected ? "selected" : ""}>${h(n)}</option>`).join("")}</select></label>
    ${selected ? `<a href="${target(selected)}">Show all</a>` : ""} ${detail}</div>
    <div class="chips" aria-label="Graph text size">${["85","100","120","140"].map(z =>
      `<a aria-current="${zoom === z}" href="${h(link("ecosystem",{view,node:selected || "",zoom:z}))}">${z}%</a>`).join("")}</div>
    <ul class="graph" style="font-size:${zoom}%">${filtered.map(([left,verb,right]) =>
      `<li>${nodeLink(left)}<span class="edge">${h(verb)}<span aria-hidden="true"></span></span>${nodeLink(right)}</li>`).join("")}</ul>
    <a class="more" href="guide/browsers/${view === "family" ? "family-tree" : "ownership"}/">Evidence and scope →</a>`
}

function historyLink(view, filters = {}) {
  return h(link("ecosystem",{view,...filters}))
}

function timeline(data, params) {
  const events = data.timeline
  const entries = data.graveyard || []
  const selected = entries.find(item => item.id === params.entry)
  const topics = [...new Set(events.map(e => e.topic).filter(Boolean))]
  const exact = [...new Set(events.flatMap(e => e.date.match(/\d{4}/g) || []))].sort()
  const decades = [...new Set(exact.map(year => year.slice(0,3)+"0s"))]
  const filtered = events.filter(e => (!params.topic || e.topic === params.topic) &&
    (!params.entry || e.entry === params.entry || e.related?.includes(params.entry)) &&
    (params.year ? e.date.includes(params.year) : !params.decade || e.date.includes(params.decade.slice(0,3))))
  const url = fields => historyLink("timeline",{topic:params.topic,entry:params.entry,...fields})
  return `<p>Project milestones, browser competition, ownership and support changes. Dates retain the precision of the evidence.</p>
    <div class="links"><a href="${historyLink("graveyard")}">Browser graveyard</a>
      <a href="${historyLink("timeline")}">Reset timeline</a><a href="downloads/history.json">Download history</a></div>
    ${selected ? `<p>Related events · ${h(selected.name)}</p>` : ""}
    <div class="chips">${["",...decades].map(d => `<a aria-current="${d === (params.decade || "") && !params.year}"
    href="${url({decade:d})}">${d || "All dates"}</a>`).join("")}</div>
    <div class="filter-grid"><label>Year <select class="box" id="timeline-year"><option value="">All years</option>${exact.map(y =>
      `<option ${params.year === y ? "selected" : ""}>${y}</option>`).join("")}</select></label>
    <label>Topic <select data-event-filter="topic"><option value="">All topics</option>${topics.map(t =>
      `<option ${params.topic === t ? "selected" : ""}>${h(t)}</option>`).join("")}</select></label></div>
    <p role="status">${filtered.length ? filtered.length+(filtered.length === 1 ? " event" : " events") : "No events match these filters."}</p>
    <ol class="timeline">${filtered.map(e => `<li><strong>${h(e.date)}</strong><div>
      <small>${h(e.topic || "Milestones")}</small><br><a class="more" href="${h(e.url)}">${h(e.event)} ↗</a>
      <p>${h(e.note)}</p>
      ${e.entry ? `<a class="more" href="${historyLink("graveyard",{entry:e.entry})}">Related history · ${h(entries.find(row => row.id === e.entry).name)}</a>` : ""}
      ${e.company ? organizationLink(data.organizations,e.company) : ""}
      ${(e.related || []).map(id => ` · <a href="${historyLink("graveyard",{entry:id})}">${h(entries.find(row => row.id === id).name)}</a>`).join("")}</div></li>`).join("")}</ol>
    <div class="links"><a href="guide/browsers/graveyard/">Transition guide</a>
      <a href="guide/browsers/releases/">Release sources</a></div>`
}

function graveyard(data,records,params) {
  const entries = data.graveyard || []
  const rows = entries.filter(row => (!params.entry || row.id === params.entry) &&
    (!params.engine || row.engine === params.engine) && (!params.kind || row.kind === params.kind))
  const source = (url,label="Source") => `<a href="${h(url)}" rel="noreferrer">${h(label)} ↗</a>`
  const product = id => `<a href="#resource/${h(id)}">${h(records.find(r => r.id === id)?.name || id)}</a>`
  const facts = row => [
    ["Version evidence",row.version],["Reason or context",row.reason]
  ].filter(([,fact]) => fact).map(([title,[text,url]]) =>
    `<p><strong>${title}</strong> · ${h(text)} ${source(url)}</p>`).join("")
  return `<p>Explore retired browser editions, support deadlines and engine changes. A release gap alone cannot establish retirement.
    Missing dates, reasons and final builds remain unverified. Reviewed ${h(data.historyReviewed || "date unavailable")}.</p>
    <div class="links"><a href="${historyLink("graveyard")}">All transitions</a>
      <a href="${historyLink("timeline",{topic:"Browser wars"})}">Browser wars</a>
      <a href="#catalog?lifecycle=Historical">Historical catalog</a>
      <a href="guide/browsers/graveyard/">Research guide</a><a href="downloads/history.json">Download history</a></div>
    ${params.entry ? "" : `<div class="filter-grid">${[["engine","Historical engine"],["kind","Transition type"]].map(([key,label]) =>
      `<label>${label}<select data-event-filter="${key}"><option value="">All</option>
      ${[...new Set(entries.map(row => row[key]))].sort().map(v => `<option ${params[key] === v ? "selected" : ""}>${h(v)}</option>`).join("")}
      </select></label>`).join("")}</div>`}
    ${rows.length ? "" : "<p role='status'>No transitions match this selection.</p>"}
    <div class="archive-list">${rows.map(row => `<article class="panel">
      <small><time>${h(row.date)}</time> · ${h(row.kind)} · ${h(row.engine)}</small>
      <h3><a href="${historyLink("graveyard",{entry:row.id})}">${h(row.name)}</a></h3>
      <p>${h(row.note)} ${source(row.source)}</p>${facts(row)}
      ${row.next ? `<p><strong>Transition</strong> · ${h(row.next[1])} ${source(row.next[2])} · ${product(row.next[0])}</p>` : ""}
      <div class="links"><a href="${historyLink("timeline",{entry:row.id})}">Related events</a>
      ${row.product ? `${product(row.product)}<a href="${historyLink("dna",{browser:row.product})}">Browser DNA</a>` : ""}
      </div></article>`).join("")}</div>`
}

function tvEngines(rows, params) {
  const platforms = new Map(rows.map(r => [r.profile, r.platform]))
  const active = platforms.has(params.browser) ? params.browser : ""
  const items = rows.filter(r => !active || active === r.profile)
  return `<p>Compare the web engines documented for each model year. Check the device firmware before applying a row to an installed browser.</p>
    <nav class="links" aria-label="TV platforms">${[["","All platforms"], ...platforms].map(([id, name]) =>
      `<a href="${h(link("ecosystem", {view:"tv",browser:id}))}" ${id === active ? 'aria-current="page"' : ""}>${h(name)}</a>`).join("")}</nav>
    <p>Early LG browser apps used Chromium while web apps used WebKit. A dash means no separate browser version is recorded.</p>
    <div class="table-wrap" tabindex="0" role="region" aria-label="TV engine versions">
    <table><thead><tr>${["Model year","Platform","Web engine","Browser exception","Evidence"].map(label => `<th scope="col">${label}</th>`).join("")}</tr></thead>
    <tbody>${items.map(r => `<tr><th scope="row">${h(r.year)}</th>
      <td><a href="#resource/${h(r.profile)}">${h(r.platform)} ${h(r.version)}</a></td>
      <td>${h(r.webEngine)}</td><td>${h(r.browserException || "—")}</td>
      <td><a href="${h(r.source)}">Source ↗</a> · ${h(r.reviewed)}</td></tr>`).join("")}</tbody></table></div>
    <div class="links"><a href="downloads/tv-engines.json" download>Download JSON</a>
      <a href="#catalog?group=device-browsers">Device browsers</a><a href="guide/browsers/device-browsers/">Field guide</a></div>`
}

const eventTypes = {
  version:"Version release", security:"Security", engine:"Engine change", feature:"Feature",
  api:"API change", change:"Behavior or dependency", plan:"Plan or pricing", retirement:"Retirement",
  repository:"Repository move", license:"License change", acquisition:"Acquisition"
}

function trackedEvents(records, events, params) {
  const profiles = new Map(records.map(row => [row.id, row.name]))
  const products = [...new Set(events.map(row => row.product))].map(id => [id, profiles.get(id)])
    .sort((a,b) => a[1].localeCompare(b[1], "en"))
  const months = [...new Set(events.map(row => row.published.slice(0,7)))]
  const criteria = [
    ["product","Product",products],
    ["kind","Change type",Object.entries(eventTypes).filter(([id]) => events.some(row => row.kind === id))],
    ["month","Publication month",months.map(m => [m,m])],
    ["scope","Source & version",[["archive","Archive additions"],["other","Without archive label"],["versioned","With version number"]]]
  ]
  const filters = criteria.map(([key,label,values]) => `<label>${label}
    <select data-event-filter="${key}"><option value="">All</option>${values.map(([id,name]) =>
      `<option value="${h(id)}" ${params[key] === id ? "selected" : ""}>${h(name)}</option>`).join("")}</select></label>`).join("")
  const rows = events.filter(row => (!params.product || row.product === params.product) &&
    (!params.kind || row.kind === params.kind) && (!params.month || row.published.slice(0,7) === params.month) &&
    (!params.scope || (params.scope === "versioned" && row.version) || (params.scope === "archive" && row.archiveAddition) ||
      (params.scope === "other" && !row.archiveAddition)))
  const size = 12
  const pages = Math.ceil(rows.length / size)
  const page = Math.max(1, Math.min(pages, parseInt(params.page,10) || 1))
  const url = n => h(link("ecosystem", {...params, page:n}))
  const basis = {month:"Publication month", package:"First PyPI upload", metadata:"Publisher metadata", publisher:"Published"}
  return `<p>Reviewed announcements by publication date. Archive additions describe how CrawlRoute listed an event.
    Month-only entries appear after dated entries in the same month.</p>
    <div class="filter-grid event-filters">${filters}</div>
    <div class="links"><a href="#ecosystem?view=releases&amp;tab=events">Reset filters</a>
    <a href="downloads/release-events.json">Download all events</a>
    <a href="guide/browsers/releases/#product-updates">Review method</a></div>
    <section id="results" class="event-results"><h3 aria-live="polite">${rows.length} ${rows.length === 1 ? "event" : "events"}</h3>
    ${rows.slice((page-1)*size,page*size).map(row => `<article class="item release-event">
      <div class="tags"><span>${h(eventTypes[row.kind])}</span>${row.archiveAddition ? "<span>Archive addition</span>" : ""}</div>
      <h3><a class="more" href="#resource/${h(row.product)}">${h(profiles.get(row.product))}</a>${row.version ? " · " + h(row.version) : ""}</h3>
      <p>${h(row.summary)}</p>
      <div class="event-dates"><span>${basis[row.basis]} <time datetime="${row.published}">${row.published}</time></span>
      <span>Discovered ${row.discovered}</span><span>Verified ${row.verified}</span></div>
      <div class="links"><a href="${h(row.source)}">Official source ↗</a>
      ${row.evidence ? `<a href="${h(row.evidence)}">Release evidence ↗</a>` : ""}
      <a href="${h(row.discoveryUrl)}">CrawlRoute · checked ${row.directoryChecked} ↗</a></div>
    </article>`).join("") || "<p>No events match these filters.</p>"}
    ${pages > 1 ? `<div class="pages">${page > 1 ? `<a href="${url(page-1)}">← Previous</a>` : ""}
      <span>Page ${page} of ${pages}</span>${page < pages ? `<a href="${url(page+1)}">Next →</a>` : ""}</div>` : ""}</section>`
}

function releaseFilter(key,label,items,value) {
  return `<label>${label}<select data-event-filter="${key}"><option value="">All</option>${items.map(([id,name]) =>
    `<option value="${h(id)}" ${id === value ? "selected" : ""}>${h(name)}</option>`).join("")}</select></label>`
}

function releaseCalendar(data,params,records) {
  const entries = data.releaseCalendar?.publications || []
  if (!entries.length) return "<p>No dated publications available.</p>"
  const months = [...new Set(entries.map(e => e.date.slice(0,7)))].sort().reverse()
  const month = months.includes(params.month) ? params.month : months[0]
  const [year,m] = month.split("-").map(Number)
  const offset = (new Date(Date.UTC(year,m-1,1)).getUTCDay()+6)%7
  const days = new Date(Date.UTC(year,m,0)).getUTCDate()
  const products = new Set(entries.map(e => e.product))
  const selected = entries.filter(e => e.date.startsWith(month) && (!params.product || params.product === e.product))
  const dates = new Map()
  for (const entry of selected) dates.set(entry.date,(dates.get(entry.date) || 0)+1)
  const day = dates.has(params.day) ? params.day : ""
  const url = patch => h(link("ecosystem",{view:"releases",tab:"calendar",month,product:params.product,...patch}))
  const monthLabel = x => new Date(x+"-01T00:00:00Z").toLocaleDateString("en",{month:"long",year:"numeric",timeZone:"UTC"})
  const basis = {metadata:"Publisher metadata",package:"First PyPI upload",publisher:"Published",channel:"Channel publication"}
  return `<p>Only publications with a confirmed day appear here. Month-only notes stay in Product updates.
    First observations and rollout starts have separate dates in Browser channels.</p>
    <div class="links"><a href="downloads/releases.ics" download>Download full calendar (ICS)</a>
    <a href="downloads/release-calendar.json">Calendar JSON</a><a href="#ecosystem?view=releases&amp;tab=calendar">Reset calendar</a></div>
    <div class="filter-grid"><label>Publication month<select data-event-filter="month">${months.map(x =>
      `<option value="${x}" ${x === month ? "selected" : ""}>${monthLabel(x)}</option>`).join("")}</select></label>
    ${releaseFilter("product","Calendar product",records.filter(r => products.has(r.id)).map(r => [r.id,r.name]),params.product)}</div>
    <h3>${monthLabel(month)} · ${selected.length} publications</h3>
    <div class="release-month">${["Mon","Tue","Wed","Thu","Fri","Sat","Sun"].map(d => `<strong>${d}</strong>`).join("")}
    ${'<span></span>'.repeat(offset)}${Array.from({length:days},(_,i) => {
      const date = month+"-"+String(i+1).padStart(2,"0")
      const n = dates.get(date)
      return n ? `<a href="${url({day:date === day ? "" : date})}" aria-current="${day === date ? "date" : "false"}"
        aria-label="${date} · ${n} publications">${i+1}<small>${n}</small></a>` : `<span>${i+1}</span>`
    }).join("")}</div>
    <p>Small numbers show publication counts. ${day ? `<a href="${url({day:""})}">Show whole month</a>` : ""}</p>
    <section class="calendar-agenda"><h3>${day || "Monthly agenda"}</h3>
    ${selected.filter(e => !day || day === e.date).map(e =>
      `<article class="item"><small>${basis[e.basis]} · <time>${e.date}</time></small>
      <h3><a class="more" href="#resource/${h(e.product)}">${h(e.title)}</a></h3>
      <p>${h(e.description)}</p><a class="more" href="${h(e.url)}">Source ↗</a></article>`).join("") || "<p>No publications match this month and product.</p>"}</section>`
}

function releaseTracker(db, data, params) {
  const events = data.releaseEvents || []
  const tab = ["events","calendar"].includes(params.tab) ? params.tab : ""
  const tabs = [["","Browser channels"],["events","Product updates · "+events.length],["calendar","Calendar"]]
  return `<nav class="links" aria-label="Release tracker views">${tabs.map(([id,name]) =>
    `<a href="${h(link("ecosystem",{view:"releases",tab:id}))}" ${tab === id ? 'aria-current="page"' : ""}>${name}</a>`).join("")}</nav>
    ${tab === "calendar" ? releaseCalendar(data,params,db.records) : tab === "events" ?
      trackedEvents(db.records,events,params) : releases(db,data,params)}`
}

function releases(db, data, params) {
  const all = data.releases || []
  const {targets = {},observations = [],snapshots = []} = data.releaseCalendar || {}
  const manual = ["chromium","vivaldi","opera","apple-safari","webkit"]
  const products = db.records.filter(r => all.some(row => row.product === r.id))
  const feed = all.filter(r => (!params.browser || params.browser === r.product) &&
    (!params.channel || targets[r.id]?.channel === params.channel) &&
    (!params.platform || targets[r.id]?.platform === params.platform))
  const options = key => [...new Set(Object.values(targets).map(t => t[key]))].sort().map(v => [v,v])
  const labels = new Map(feed.map(row => [row.id,row.label]))
  const history = observations.filter(e => labels.has(e.channel))
  return `<div class="filter-grid">
    ${releaseFilter("browser","Tracked product",products.map(r => [r.id,r.name]),params.browser)}
    ${releaseFilter("channel","Channel",options("channel"),params.channel)}
    ${releaseFilter("platform","Platform or feed scope",options("platform"),params.platform)}</div>
    <div class="links"><strong>${feed.length} channels</strong><a href="#ecosystem?view=releases">All channels</a>
    <a href="downloads/releases.ics">Publication calendar (ICS)</a></div>
    <details class="channel-history"><summary>Observation history · ${history.length}</summary>
      <p>First observed in UTC per channel and version. Dated snapshots cover all channels.</p>
      <div class="links">${snapshots.map(day => `<a href="downloads/channel-archive/${day}.json">${day} JSON</a>`).join("")}</div>
      <ol>${history.map(e => `<li>${h(e.seen)} · ${h(labels.get(e.channel))} · ${h(e.version)}</li>`).join("")}</ol></details>
    ${feed.length ? "" : "<p>No channels match these filters.</p>"}
    <p>Feed observations show the version reported when checked. Release dates, installed versions and rollout coverage can differ.</p>
    <div class="files">${feed.map(item => `<article class="item"><h3>${h(item.label)}</h3><p>${h(item.version || "No observation")}</p>
      ${item.packageRevision ? `<p>Debian revision ${h(item.packageRevision)}</p>` : ""}
      ${item.published ? `<p>Published ${h(item.published)}</p>` : ""}
      ${item.servingSince ? `<p>Serving since ${h(item.servingSince)} · ${(item.fraction*100).toFixed(2)}% of this feed segment</p>` : ""}
      ${item.entryUpdated ? `<p>Feed entry updated ${h(item.entryUpdated)}</p>` : ""}
      <p>Checked · ${h(item.checked || "Awaiting check")}${item.stale || Date.now()-Date.parse(item.checked)>172800000 ? " · Stale" : ""}</p>
      <a class="more" href="${h(item.source)}">Official feed ↗</a>
      ${item.releaseUrl ? ` · <a href="${h(item.releaseUrl)}">Release post ↗</a>` : ""}
      ${item.id === "webkit-gtk" ? ` · <a href="#resource/webkitgtk">WebKitGTK profile</a>` : ""}
      ${item.product ? ` · <a href="${h(link("ecosystem",{view:"dna",browser:item.product}))}">Browser DNA</a>` : ""}</article>`).join("")}</div>
    <p><a href="downloads/releases.rss">RSS</a> · <a href="downloads/releases.atom">Atom</a> · <a href="downloads/releases.json">Download observations</a> · <a href="guide/browsers/releases/">Release sources</a></p>
    <h2>Additional publisher checks</h2><ul>${manual.map(id => db.records.find(r => r.id === id)).filter(Boolean).map(r =>
      `<li><a href="#resource/${h(r.id)}">${h(r.name)}</a> · <a href="${h(r.details.releases || r.website)}">Publisher ↗</a></li>`).join("")}</ul>`
}

function statistics(db) {
  const rows = db.records
  const coverage = [
    ["Reviewed resources", rows.length],
    ["Linked repositories",rows.filter(r => r.github).length],
    ["With documented editions",rows.filter(r => r.details.variants).length]
  ]
  function bars(keys, attribute) {
    return keys.map(key => {
      const n = rows.filter(r => r[attribute] === key).length
      return `<a class="bar" href="${h(link("catalog",{[attribute]:key}))}"><span>${h(labels[key]?.[0] || key)}</span>
        <span><i style="width:${100*n/rows.length}%"></i></span><b>${n}</b></a>`
    }).join("")
  }
  return `<div class="metrics">${coverage.map(([label,n]) => `<div class="item"><b>${n}</b>${label}</div>`).join("")}</div>
    <p>Counts refer to catalog entries in v${db.version}. Bars show the share of all ${rows.length} records. Select a row to explore the underlying data.</p>
    <h2>By category</h2>${bars(Object.keys(db.groups),"group")}
    <h2>By editorial status</h2>${bars([...new Set(rows.map(r => r.status))],"status")}
    <p>Listed means included in the catalog. It provides no guarantee of active maintenance.</p>
    <a class="more" href="downloads/statistics.json" download>Download statistics ↓</a>`
}

const dnaFields = {engine:"Rendering engine",runtime:"JavaScript runtime",country:"Publisher or origin country",
  developer:"Documented developer",publisher:"Publisher or project",period:"Event period",status:"Status or lifecycle",kind:"Relationship"}

function periods(event) {
  return [event.date.slice(0,4),event.date.slice(0,3)+"0s"]
}

export function dnaSelection(records, data, params) {
  const {dna:edges,dnaHistory:history = [],organizations} = data
  const linked = new Set(edges.flatMap(e => [e.parent, e.child]))
  const all = records.filter(r => r.group === "browsers" || linked.has(r.id))
  const byId = new Map(all.map(r => [r.id,r]))
  const options = Object.fromEntries(Object.keys(dnaFields).map(key => [key,new Set()]))
  const browsers = all.filter(r => {
    const d = r.details
    const variants = d.variants || []
    const roles = Object.values(organizations?.entities || {}).filter(org => org.products[r.id]?.[0].startsWith("Developer"))
    const fields = {
      engine: variants.map(v => v.engine), runtime:variants.map(v => v.javascript),
      country:[d.country], publisher:[d.publisher], status:[r.status,...d.lifecycle || []],
      developer:roles.length ? roles.map(org => org.name) : [r.profileFacts?.Developer?.value],
      kind:edges.filter(e => e.parent === r.id || e.child === r.id).map(e => e.kind),
      period:history.filter(e => e.products.includes(r.id)).flatMap(periods)
    }
    for (const [key,values] of Object.entries(fields)) for (const value of values) if (value) options[key].add(value)
    if (params.engine && params.runtime && !variants.some(v => v.engine === params.engine && v.javascript === params.runtime)) return false
    return Object.keys(fields).every(key => !params[key] || fields[key].includes(params[key]))
  })
  const ids = new Set(browsers.map(r => r.id))
  const events = history.filter(e => (!params.period || periods(e).includes(params.period)) && e.products.some(id => ids.has(id)))
  return {browsers,byId,options,events}
}

function dna(records, data, params) {
  const {dna:edges,releases = [],organizations} = data
  const {browsers,byId,options,events} = dnaSelection(records,data,params)
  const historical = params.mode === "history"
  const url = patch => h(link("ecosystem",{...params,...patch}))
  const reset = h(link("ecosystem",{view:"dna",mode:historical ? "history" : ""}))
  const controls = `<div class="chips"><a href="${url({mode:""})}" aria-current="${!historical}">Profiles</a>
    <a href="${url({mode:"history"})}" aria-current="${historical}">Event history</a><a href="downloads/dna.json">Download DNA</a></div>
    <details class="dna-options" ${Object.keys(dnaFields).some(k => params[k]) ? "open" : ""}><summary>Filter DNA · ${browsers.length} profiles · ${events.length} events</summary>
    <form id="dna-filters"><div class="filter-grid">${Object.entries(dnaFields).map(([key,label]) =>
      `<label>${label}<select name="${key}"><option value="">All</option>${[...options[key]].sort().map(v =>
        `<option value="${h(v)}" ${params[key] === v ? "selected" : ""}>${h(v)}</option>`).join("")}</select></label>`).join("")}</div>
    <div class="links"><button class="primary">Apply filters</button><a href="${reset}">Reset DNA filters</a>
    </div></form>
    <p><small>Period selects dated milestones, including changes at a product’s developer. Engine and runtime must match one documented edition.
    Other filters describe catalog records. They do not reconstruct past versions.</small></p></details>`
  if (!browsers.length) return controls + "<p>No profiles match these filters.</p>"
  const r = browsers.find(b => b.id === params.browser) || browsers.find(b => b.id === "mozilla-firefox") || browsers[0]
  const profile = id => {
    const target = browsers.some(b => b.id === id) ? url({browser:id,mode:""}) : h(link("ecosystem",{view:"dna",browser:id}))
    return `<a href="${target}">${h(byId.get(id).name)}</a>`
  }
  const timeline = items => items.length ? `<ol class="control-events">${items.map(e =>
    `<li><time>${h(e.date)}</time><div><strong>${h(e.kind)}</strong> · <a href="${h(e.source)}">Source</a> · Reviewed ${h(e.reviewed)}<br>
      ${h(e.note)}<br>${historical ? e.products.map(profile).join(" · ") : ""}
      ${e.company ? organizationLink(organizations,e.company) : ""}</div></li>`).join("")}</ol>` : "<p>No dated milestones in this selection.</p>"
  if (historical) return controls + `<section class="panel"><h3>Event history</h3>
    <p>Events include related products for context. Opening a profile outside the selection clears filters.</p>${timeline(events)}</section>`
  const local = events.filter(e => e.products.includes(r.id))
  const roles = Object.entries(organizations?.entities || {}).filter(([,org]) => org.products[r.id])
  const control = roles.flatMap(([id]) => organizations.relationships.filter(e => e.child === id)).map(e =>
    `<li>${organizationLink(organizations,e.child)} · Group parent · ${organizationLink(organizations,e.parent)}
      · ${h(e.basis)} · <a href="${h(e.source)}">Source</a></li>`).join("")
  const group = kind => ["integration","migration","target"].includes(kind) ? "tool" :
    ["engine","runtime"].includes(kind) ? "component" : "lineage"
  const verbs = {integration:"integrates with", migration:"is the recommended migration path from",
    target:"can use", runtime:"uses the JavaScript runtime", replacement:"is the recommended replacement for", successor:"succeeds", engine:"uses the engine", base:"is based on", fork:"is a fork of", edition:"is an edition of"}
  const section = (field,title,type = "lineage") => {
    const matches = edges.filter(e => e[field] === r.id && (!params.kind || params.kind === e.kind) && group(e.kind) === type)
    return matches.length ? `<h3>${title}</h3><ul>${matches.map(e =>
      `<li>${profile(e.child)} ${verbs[e.kind]} ${profile(e.parent)} · ${h(e.scope)}
        ${type === "lineage" && ["base","fork"].includes(e.kind) && byId.get(e.parent).github ?
          ` · <a href="${h(byId.get(e.parent).github)}">Upstream GitHub</a>` : ""}
        · <a href="${h(e.source)}">Source</a> · Reviewed ${h(e.reviewed)}</li>`).join("")}</ul>` : ""
  }
  const tracked = releases.filter(row => row.product === r.id)
  const lineage = section("child","Upstream and predecessors") + section("parent","Downstream and successors")
  const integrations = section("child","Tools and platforms","tool") + section("parent","Connected projects","tool")
  const components = section("child","Components","component") + section("parent","Used by","component")
  const developer = r.profileFacts?.Developer
  const variants = r.details.variants || []
  return controls + `<label>Browser, engine or tool <select class="box" id="dna-browser">${browsers.map(b =>
    `<option value="${h(b.id)}" ${b === r ? "selected" : ""}>${h(b.name)}</option>`).join("")}</select></label>
    <section class="panel"><h2>${h(r.name)}</h2>
    <p>${h(r.details.publisher || "Publisher unverified")} · ${h([r.status,...r.details.lifecycle || []].join(" · "))} · Reviewed ${h(r.reviewed)}</p>
    <div class="links"><a href="#resource/${h(r.id)}">Product profile</a>
    ${r.github ? `<a href="${h(r.github)}">GitHub</a>` : ""}
    <a href="${h(r.guide)}">Field guide</a></div>
    ${(data.graveyard || []).filter(item => item.product === r.id).map(item =>
      `<p><a href="${historyLink("graveyard",{entry:item.id})}">Browser graveyard · ${h(item.name)}</a></p>`).join("")}
    ${tracked.length ? `<h3><a href="${h(link("ecosystem",{view:"releases",browser:r.id}))}">Release tracker</a></h3>
    <ul>${tracked.map(row => `<li>${h(row.label)} · ${h(row.version || "No observation")} · ${h(row.checked || "Awaiting check")}${row.stale || Date.now()-Date.parse(row.checked)>172800000 ? " · Stale" : ""}</li>`).join("")}</ul>` : ""}
    <h3>Rendering and JavaScript</h3>
    ${variants.length ? `<ul>${variants.map(v => `<li>${h(v.platforms.join(", "))} · ${h(v.engine || "Engine unverified")} · ${h(v.javascript || "JavaScript runtime unverified")}</li>`).join("")}</ul>` : h(r.engine || "No reviewed platform data.")}
    ${components}${lineage}${integrations}
    ${developer ? `<p>Developer · ${h(developer.value)} · ${h(developer.scope)} · <a href="${h(developer.source)}">Source</a> · Reviewed ${h(developer.reviewed)}</p>` : ""}
    ${organizationLinks(organizations,r.id)}${control ? `<ul>${control}</ul>` : ""}
    ${local.length ? `<h3>Product and organization milestones</h3>${timeline(local)}` : ""}
    ${r.details.supportSource ? `<p>${h(r.details.supportNote)} <a href="${h(r.details.supportSource)}">Support notice</a></p>` : ""}
    ${r.details.country ? `<p>${h(r.details.countryBasis)} · ${h(r.details.countryEntity)} · <a href="${h(r.details.countrySource)}">${h(r.details.country)}</a></p>` : ""}
    ${lineage || integrations || components ? "" : "<p>No matching upstream or downstream links.</p>"}
    ${integrations ? "<p>Integration and migration links describe documented use or recommendations. They do not establish code ancestry.</p>" : ""}
    <p>Shared engines alone do not establish a fork or common ownership. Related profiles outside the selection open without filters.</p></section>`
}

const orgIcon = src => src ? `<img class="org-icon" width="26" height="26" src="${h(src)}" alt="">` : ""

const organizationLink = (data,id) =>
  `<a href="${h(link("ecosystem",{view:"ownership",company:id}))}">${orgIcon(data.entities[id].icon)}${h(data.entities[id].name)}</a>`

export function organizationLinks(data,productId) {
  if (!data) return ""
  const matches = Object.entries(data.entities).filter(([,org]) => Object.hasOwn(org.products,productId))
  return matches.length ? `<div class="org-links"><strong>Organizations</strong>
    ${matches.map(([key,org]) => `<span>${organizationLink(data,key)} · ${h(org.products[productId][0])}</span>`).join("")}</div>` : ""
}

function organizations(data,records,company) {
  if (!data) return "<p>Reload to get organization profiles.</p>"
  const {entities,relationships,reviewed} = data
  const org = Object.hasOwn(entities,company) ? entities[company] : null
  const relevant = relationships.filter(r => !org || [r.parent,r.child].includes(company))
  const history = relevant.flatMap(r => r.events.map(([date,label,text,url]) =>
    ({date,label,text,url,...r}))).sort((a,b) => b.date.localeCompare(a.date))
  const profile = id => organizationLink(data,id)
  const evidence = (url,label="Source") => `<a href="${h(url)}" rel="noreferrer">${h(label)} ↗</a>`
  const catalog = new Map(records.map(r=>[r.id,r]))
  const productLinks = id => {
    const items = Object.entries(entities[id].products)
    if (!items.length) return ""
    return `<ul class="org-products">${items.map(([key,[role,url]])=>{
      const row = catalog.get(key)
      return `<li><a href="#resource/${h(key)}">${orgIcon(row?.icon?.src)}${h(row?.name || key)}</a>
        <small>${h(labels[row?.group]?.[0] || row?.group || "")} · ${h(role)} · ${evidence(url)}</small></li>`
    }).join("")}</ul>`
  }
  const milestones = [...(org?.milestones || [])].sort((a,b)=>b.date.localeCompare(a.date))
  const back = '<a href="#ecosystem?view=ownership">All organizations</a>'
  if (company && !org) return `<p>Unknown organization. ${back}</p>`
  const directory = Object.keys(entities).sort((a,b) => entities[a].name.localeCompare(entities[b].name,"en"))
  const children = relevant.filter(r => r.parent === company)
  return `<section class="organizations">
    ${org ? `<p>${back}</p><h3>${orgIcon(org.icon)}${h(org.name)}</h3>
      <div class="links">${evidence(org.website,org.website === org.source ? "Official profile" : "Website")}
      ${org.website === org.source ? "" : evidence(org.source,"Entity evidence")}
      ${Object.entries(org.links).map(([name,url]) => evidence(url,name)).join("")}</div>
      <dl>${Object.entries(org.facts).map(([name,[value,url]]) =>
        `<div><dt>${h(name)}</dt><dd>${h(value)} · ${evidence(url)}</dd></div>`).join("")}
      ${relevant.map(r => `<div><dt>${r.child === company ? "Group parent" : "Subsidiary"}</dt>
        <dd>${profile(r.child === company ? r.parent : r.child)} · ${h(r.basis)} · ${evidence(r.source)}</dd></div>`).join("")}</dl>
      ${milestones.length ? `<h3>Corporate milestones</h3><ol class="control-events milestones">${milestones.map(m=>
        `<li><time>${h(m.date)}</time><div><strong>${h(m.kind)}</strong> · ${evidence(m.source)}<br>${h(m.note)}</div></li>`).join("")}</ol>` : ""}
      <h3>Catalog products</h3>
      <p>Roles describe the cited activity. A repository or collaboration alone does not establish product ownership.</p>
      ${productLinks(company)}
      ${children.map(r => `<p>Through ${profile(r.child)}</p>${productLinks(r.child)}`).join("")}` :
      `<h3>Organizations</h3><p>Follow a product to its developer or publisher and check who controls that organization.
      Collaboration and distribution alone do not establish ownership.</p>
      <ul class="org-grid">${directory.map(id=>{
        const children = relationships.filter(r=>r.parent===id).map(r=>r.child)
        const keys = new Set([id,...children].flatMap(k=>Object.keys(entities[k].products)))
        const groups = new Set([...keys].map(k=>catalog.get(k)?.group).filter(Boolean))
        return `<li>${profile(id)}<small>${keys.size} linked ${keys.size===1?"product":"products"}${children.length?" via subsidiaries":""}</small>
          <small>${[...groups].map(k=>h(labels[k]?.[0] || k)).join(" · ")}</small></li>`
      }).join("")}</ul>`}
    <p><small>Reviewed ${h(reviewed)} · Only documented relationships are shown. Policies and terms apply to the named service or site.
    GitHub links identify project or company accounts. <a href="downloads/ownership.json">Download evidence</a></small></p>
    ${history.length ? `<h3>Ownership history</h3><ol class="control-events control-history">${history.map(e =>
      `<li><time>${h(e.date)}</time><div><strong>${h(e.label)}</strong> · ${evidence(e.url)}<br>
      ${profile(e.parent)} → ${profile(e.child)}<br>${h(e.text)}</div></li>`).join("")}</ol>` :
      relevant.length ? "<p>No verified change date is recorded.</p>" : ""}
    ${org ? "" : "<h3>Relationship diagram</h3>"}</section>`
}

export function ecosystem(db, data, params) {
  const view = Object.hasOwn(tabs,params.view) ? params.view : "family"
  const content = view === "family" ?
    (data.tree ? familyTree(db,data,params) + "<h3>Quick reference</h3>" : "") + graph(view,data.family,params,db.records) :
    view === "world" ? worldMap(db,data,params) : view === "ownership" ?
    organizations(data.organizations, db.records, params.company) +
    (params.company ? "" : graph(view,data[view],params,db.records)) :
    view === "dna" ? dna(db.records,data,params) : view === "statistics" ? statistics(db) :
    view === "tv" ? tvEngines(data.tv || [],params) : view === "releases" ? releaseTracker(db,data,params) : view === "graveyard" ? graveyard(data,db.records,params) : view === "timeline" ? timeline(data,params) : graph(view,data[view],params,db.records)
  return `<div class="wrap inner ecosystem"><h1>Browser ecosystem</h1>
    <nav aria-label="Ecosystem" class="links">${Object.entries(tabs).map(([key,label]) =>
      `<a href="#ecosystem?view=${key}" ${key === view ? 'aria-current="page"' : ""}>${label}</a>`).join("")}</nav>
    <h2>${tabs[view]}</h2>${content}</div>`
}
