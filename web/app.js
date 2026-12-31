import {offlinePage, setupOffline, offlineNotice} from "./offline.js"
import {legacy, openWorkspace, transaction, validate, filters as queryFields} from "./workspace.js"
import {bindWorkspace, workspaceView} from "./workspace-view.js"
import {editions, permalink, rowState, matrixFile} from "./compare.js"
import {ecosystem, relations, organizationLinks} from "./ecosystem.js"
import {publicationSearch, matchingPlans, useCases, documentation, labels, escapeHtml as h, link, select, sectionsFor, facets, options, comparison, asCSV, editionMatch} from "./catalog.js"

const repo = "https://github.com/bormaxi8080/browsers-antidetect"
const $ = sel => document.querySelector(sel)
const icon = name => `<svg class="icon" aria-hidden="true"><use href="assets/icons.svg#${name}"></use></svg>`
const action = (key, label, glyph, on = false) =>
  `<button class="square" data-act="${key}" title="${label}" aria-label="${label}" aria-pressed="${on}">${icon(glyph)}</button>`
const ext = (url, label) => `<a href="${h(url)}">${h(label)} ${icon("arrow-up-right")}</a>`
const input = (query, placeholder) => `<div class="search">${icon("search")}
  <input type="search" id="query" aria-label="Search" placeholder="${placeholder}" value="${h(query || "")}" maxlength="180" autocomplete="off">
  <kbd>/</kbd></div>`
const key = "osintech.browsers."
function read(name, fallback) {
  try { return JSON.parse(localStorage.getItem(key + name)) ?? fallback } catch { return fallback }
}
function persist(name, value) {
  try { localStorage.setItem(key + name, JSON.stringify(value)) } catch { notify("Storage unavailable. Changes are temporary.") }
}
let timer
function notify(message) {
  $("#toast").textContent = message
  clearTimeout(timer)
  timer = setTimeout(() => $("#toast").textContent = "", 2400)
}
let db, sections, connections, route, params, index, saved
let store, workspace
const privateView = {editor:"",group:"",query:null}
function applyWorkspace(data) {
  workspace = data
  saved = new Set(data.favorites.filter(id=>index.has(id)))
}
async function updateWorkspace(edit,mode="edit") {
  try {
    if (store) applyWorkspace(await transaction(store,edit,mode))
    else {
      if (mode !== "edit") throw Error()
      const draft = structuredClone(workspace)
      edit(draft)
      applyWorkspace(validate(draft))
    }
    return true
  } catch {
    notify(mode === "restore" ? "No recovery snapshot available" : "Update failed. Check duplicates, size and browser storage.")
    return false
  }
}
function recordComparison() {
  if (chosen().length < 2) return
  const url = permalink(selection(),params)
  if (workspace.history[0]?.url === url) return
  const at = Date.now()
  updateWorkspace(d=>{d.history = [{url,at},...d.history.filter(c=>c.url!==url)].slice(0,50)})
}
let dark = read("dark", matchMedia("(prefers-color-scheme: dark)").matches) === true
document.documentElement.dataset.theme = dark ? "dark" : "light"
const pageSize = 12
const go = (patch, path = route) => link(path, {...params, page: "", ...patch})
const back = () => route.startsWith("resource/") && params.view === "backlog" ?
  `<a class="back" href="${h(link("research",{...params,view:""}))}">${icon("arrow-left")} Back to research</a>` :
  route.startsWith("resource/") && params.view === "privacy" ?
  `<a class="back" href="${h(link("library",{...params,section:""}))}">${icon("arrow-left")} Back to evidence</a>` :
  route.startsWith("resource/") && params.view === "sources" ?
  `<a class="back" href="${h(link("library",params))}">${icon("arrow-left")} Back to sources</a>` :
  route.startsWith("resource/") && params.view === "papers" ?
  `<a class="back" href="${h(link("library",{...params,section:""}))}">${icon("arrow-left")} Back to publications</a>` : `<a class="back" href="${h(link("catalog", {...params,section:""}))}">${icon("arrow-left")} Back to catalog</a>`
const groupLabel = group => Object.hasOwn(labels,group) ? labels[group][0] : "All resources"
const count = text => `<span class="count">${text}</span>`

function topicMark(r) {
  const symbol = r.icon?.symbol || labels[r.group][1]
  return `<span aria-hidden="true" class="mark topic topic-${r.group}">${icon(symbol)}</span>`
}

function mark(r) {
  if (!r.icon?.src) return topicMark(r)
  const credit = r.icon.artwork === "venue" ? 'data-artwork="venue" title="Publication venue or source"' :
    r.icon.artwork === "provider" ? 'data-artwork="provider" title="Provider or host mark, component logo unverified"' :
    r.icon.artwork === "host" ? 'data-artwork="host" title="Host application icon"' :
    r.icon.artwork === "readme" ? 'data-artwork="readme" title="Project README illustration"' : ""
  return `<img class="mark plate-${r.icon.plate}" alt="" width="44" height="44"
    data-mark="${r.id}" ${credit} src="${h(r.icon.src)}">`
}

// The capture listener also covers cards added after a search or route change.
document.addEventListener("error", event => {
  const image = event.target
  if (image.matches?.(".world img, .ft img, .organizations img, .org-links img")) { image.hidden = true; return }
  if (!image.matches?.("img[data-mark]")) return
  const record = index.get(image.dataset.mark)
  if (!record || !image.isConnected) return
  // A transient transport error should not permanently replace a valid local logo.
  if (!image.dataset.retried && record.icon.src) {
    image.dataset.retried = "true"
    image.src = record.icon.src
    return
  }
  image.outerHTML = topicMark(record)
}, true)

const coffeeLink = $("#header .os-coffee").outerHTML

function header() {
  const nav = [["catalog","Catalog"],["compare","Compare"+(chosen().length ? " ("+chosen().length+")" : "")],["ecosystem","Ecosystem"],["library","Library"],["downloads","Downloads"]]
  $("#header").innerHTML = `<div class="wrap top">
    <a class="wordmark" href="${h(link('catalog',{ids:params.ids}))}"><img src="brand.svg" alt="" width="38" height="38">Browsers &amp; Antidetect</a>
    <nav id="nav" aria-label="Main">${nav.map(([dest, label]) => `<a href="${h(dest === 'compare' ? toCompare() : dest === 'catalog' ? link('catalog',{ids:params.ids}) : link(dest,{ids:params.ids}))}" ${dest === route ? 'aria-current="page"' : ""}>${label}</a>`).join("")}
      ${ext("guide/", "Field guide")}
    </nav>
    <div class="utilities">
      <a class="square" aria-label="Saved resources" title="Saved resources" href="${h(link('catalog',{saved:1,ids:params.ids}))}" data-current="${!!params.saved}">${icon("bookmark")}${saved.size ? count(saved.size) : ""}</a>
      ${action("theme", "Dark theme", dark ? "sun" : "moon", dark)}
      <button class="square mobile-nav" aria-expanded="false" aria-controls="nav" aria-label="Menu" data-act="menu">${icon("menu")}</button>
      <a href="${repo}" class="square gh" aria-label="GitHub repository" title="GitHub repository">
        <svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .7a11.6 11.6 0 0 0-3.67 22.6c.58.1.8-.25.8-.56v-2.2c-3.24.7-3.93-1.37-3.93-1.37-.53-1.35-1.3-1.7-1.3-1.7-1.06-.73.08-.72.08-.72 1.17.08 1.78 1.2 1.78 1.2 1.04 1.79 2.73 1.28 3.4.98.1-.75.41-1.27.74-1.56-2.59-.3-5.31-1.3-5.31-5.75 0-1.27.46-2.31 1.2-3.12-.12-.3-.52-1.48.12-3.08 0 0 .98-.32 3.2 1.2a11 11 0 0 1 5.83 0c2.22-1.52 3.2-1.2 3.2-1.2.64 1.6.24 2.78.12 3.08.74.81 1.2 1.85 1.2 3.12 0 4.46-2.73 5.45-5.32 5.74.42.36.79 1.07.79 2.17v3.21c0 .31.21.67.8.56A11.6 11.6 0 0 0 12 .7"/></svg>
      </a>
    </div>${coffeeLink}</div>`
}

function hero() {
  return `<section class="hero"><div class="wrap hero-inner">
    <div><div class="eyebrow"><i></i> OSINTech field guide <span>v${db.version}</span></div>
    <h1>Browser catalog</h1>
    <p>Explore ${db.records.length} browsers, tools and research resources.</p>
    ${input(params.q, matchMedia("(max-width:570px)").matches ? "Search the catalog…" : "Search browsers, tools, engines, and more…")}</div>
    <div class="art" aria-hidden="true">${["google-chrome","mozilla-firefox","apple-safari"].map((id,i) =>
      `<span class="sat s${i}">${mark(index.get(id))}</span>`).join("")}</div>
  </div></section>`
}

function sidebar() {
  const entries = ["", ...Object.keys(db.groups)].map(group => [group,select(db.records, {...params, group}, saved).length])
  const categories = entries.map(([group,n]) => {
    return `<a href="${h(go({group}))}" ${(params.group || "") === group ? 'aria-current="true"' : ""}>
      ${icon(labels[group]?.[1] || "layout-grid")}${groupLabel(group)}<span>${n}</span></a>`
  }).join("")
  return `<aside><label class="box mobile-group">${icon("layout-grid")}<span class="category-label">Category</span>
    <select id="group" aria-label="Category">${entries.map(([key,n]) => `<option value="${key}" ${params.group === key ? "selected" : ""}>${groupLabel(key)} (${n})</option>`).join("")}</select>${icon("chevron-down")}</label>
    <h2 class="small">Categories</h2><nav aria-label="Categories">${categories}</nav>
    <a class="aside-link" href="${h(go({saved: params.saved ? "" : "1"}))}">${icon("bookmark")}Saved${count(saved.size)}</a>
    <a class="aside-link" href="#workspace">${icon("bookmark")}Workspace</a>
    <a class="aside-link" href="#ecosystem?view=world">${icon("globe")}World map</a>
    <a class="aside-link" href="collections/">${icon("layout-grid")}Collections</a>
    <a class="aside-link" href="#pricing">${icon("list")}Pricing &amp; access</a>
    <a class="aside-link" href="#offline">${icon("download")}Offline mode</a>
    <a class="aside-link" href="#downloads">${icon("download")}Download data</a></aside>`
}

function save(r) {
  const on = saved.has(r.id)
  return action("save:" + r.id, (on ? "Unsave " : "Save ") + h(r.name), on ? "bookmark-check" : "bookmark", on)
}

function advisory(r) {
  if (!r.details.advisory) return ""
  return `<div class="advisory" data-kind="${h(r.details.advisoryType || "")}">
    <strong>${h(r.details.advisoryType || "Privacy notice")}</strong> ${h(r.details.advisory)}
    <a href="guide/research/privacy-advisories/#${h(r.id)}">Evidence and scope</a></div>`
}

function country(r, expanded = false) {
  const d = r.details
  if (!d.countryCode) return ""
  const label = h([d.countryBasis,d.countryEntity,d.country].join(" · "))
  const flag = `<img class="country-flag" width="20" height="15" src="assets/flags/${h(d.countryCode)}.svg"
    title="${label}" alt="${expanded ? "" : label}">`
  if (!expanded) return flag
  return `<p class="country-note">${flag} <strong>${h(d.country)}</strong> · ${h(d.countryBasis)} · ${h(d.countryEntity)}
    · ${ext(d.countrySource,"Source")} · Reviewed ${h(d.countryReviewed)}</p><a href="#ecosystem?view=world&amp;place=${d.countryCode}">World map</a>`
}

function extensionHosts(r, expanded = false) {
  const hosts = r.details.extensionHosts || []
  if (!hosts.length) return ""
  const ids = {Chrome:"google-chrome", Firefox:"mozilla-firefox"}
  return `<div class="platforms hosts" role="group" aria-label="Extension browsers">
    ${expanded ? "<strong>Extension browsers</strong>" : ""}
    ${hosts.map(name => {
      const src = index.get(ids[name])?.icon.src
      const img = src ? `<img width="17" height="17" src="${h(src)}" alt="${expanded ? "" : h(name)+" extension"}">` : ""
      return `<span title="${h(name)} extension">${img}${expanded || !src ? h(name) : ""}</span>`
    }).join("")}</div>`
}

function platforms(r, expanded = false) {
  const names = [...new Set((r.details.variants || []).flatMap(v => v.platforms))]
  if (!names.length) return ""
  return `<div class="platforms" role="group" aria-label="Documented platforms">
    ${expanded ? "<strong>Documented platforms</strong>" : ""}
    ${names.map(name => `<span title="${h(name)}" ${expanded ? "" : `role="img" aria-label="${h(name)}"`}>
      <svg aria-hidden="true"><use href="assets/platforms.svg#${h(name.replaceAll(" ", "-"))}"></use></svg>${expanded ? h(name) : ""}</span>`).join("")}</div>`
}

function lifecycle(r, expanded = false) {
  const d = r.details
  if (!d.lifecycle) return ""
  const badges = d.lifecycle.map(t => `<span class="life-label" data-life="${h(t)}">${h(t)}</span>`).join("")
  return `<div class="life">${badges}</div>${expanded ? `<p class="life-note">${h(d.supportNote)} ${ext(d.supportSource,"Support evidence")}</p>` : ""}`
}

function card(r) {
  const url = h(link("resource/" + r.id, params))
  const engine = r.details.variants?.find(v => v.engine)?.engine || r.engine?.split(" (")[0]
  return `<article class="card">
    <div class="row">${mark(r)}<div class="name"><h3><a href="${url}">${h(r.name)}</a></h3>
      <small>${country(r)}${h(groupLabel(r.group))}</small>${platforms(r)}${extensionHosts(r)}${lifecycle(r)}</div>${save(r)}</div>
    <p>${editionNotice(r)}${h(r.details.summary)}</p>${advisory(r)}
    <div class="tags">${[...new Set(matchingPlans(r,params).map(p => p.pricing).filter(s => s !== "Unverified")),r.details.consoleType || engine || r.category, r.details.integration, r.details.model, r.status !== "listed" && !(r.status === "retired" && r.details.lifecycle) ? r.status : ""].filter(Boolean).map(v =>
      `<span>${h(v)}</span>`).join("")}${coverage(r)}</div>
    <div class="bottom">${compareButton(r)}<a class="more" href="${url}">Details ${icon("arrow-right")}</a></div>
  </article>`
}

function pager(total, page) {
  const pages = Math.ceil(total / pageSize)
  if (pages < 2) return ""
  return `<nav class="pages" aria-label="Pages">
    ${page > 1 ? `<a href="${h(go({page:page - 1}))}">${icon("chevron-left")} Previous</a>` : ""}
    Page ${page} of ${pages}
    ${page < pages ? `<a href="${h(go({page:page + 1}))}">Next ${icon("chevron-right")}</a>` : ""}
    </nav>`
}

const pageOf = arr => Math.max(1, Math.min(parseInt(params.page, 10) || 1, Math.ceil(arr.length / pageSize)))
const slice = (arr, p) => arr.slice((p - 1) * pageSize, p * pageSize)
const empty = message => `<div class="empty"><h2>${message}</h2><a href="#catalog">Browse all resources</a></div>`

function browseByUseCase() {
  const current = useCases.find(c => c.id === params.useCase)
  const pool = select(db.records,{...params,useCase:""},saved)
  return `<details class="case-picker"><summary>Browse by use case</summary>
    <nav aria-label="Browse by use case">${useCases.map(c =>
      `<a href="${h(go({useCase:c.id}))}" ${c === current ? 'aria-current="true"' : ""}>
        ${h(c.title)} ${count(pool.filter(c.matches).length)}</a>`).join("")}</nav>
    <small>Counts include your other filters. A resource can appear in several use cases.</small>
    </details>${current ? `<p class="case-note">${h(current.note)}</p>` : ""}`
}

function profileCases(r) {
  const cases = useCases.filter(c => c.matches(r))
  if (!cases.length) return ""
  return `<h2>Use cases</h2><ul class="profile-cases">${cases.map(c =>
    `<li><a href="${h(link("catalog",{useCase:c.id}))}">${h(c.title)}</a> · ${h(c.note)}</li>`).join("")}</ul>`
}

function results() {
  const rows = select(db.records, params, saved)
  const page = pageOf(rows)
  const active = filterKeys.filter(key => params[key])
  const list = params.view === "list"
  const hits = params.q && sectionsFor(sections, params.q)
  return `${sidebar()}<section class="results">
    <div class="toolbar"><h2 aria-live="polite">${params.saved ? "Saved" : groupLabel(params.group)} ${count(rows.length)}</h2>
      <div class="tools">
      <button class="box" data-act="filter">${icon("sliders-horizontal")}Filters ${active.length || ""}</button>
      <label class="box sort"><span>Sort by</span><select id="sort" aria-label="Sort by">
        ${[["","Featured"],["name","Name A–Z"],["recent","Last reviewed"]].map(([k,v]) =>
          `<option value="${k}" ${params.sort === k ? "selected" : ""}>${v}</option>`).join("")}</select>${icon("chevron-down")}</label>
      <div class="box views">${action("grid", "Grid view", "layout-grid", !list)}${action("list", "List view", "list", list)}</div>
      ${exportMenu()}</div>
    </div>
    <a class="pricing-mobile" href="#pricing">Pricing &amp; access ${icon("arrow-right")}</a>
    ${params.saved ? '<a class="box" href="#workspace">Open personal workspace</a>' : ""}
    ${queryFields.some(k=>params[k]) ? '<button class="box" data-ws="catalog-query">Save search to workspace</button>' : ""}
    ${browseByUseCase()}
    ${active.length ? `<div class="chips">${active.map(k => `<a href="${h(go({[k]:""}))}">${facets[k] || (k === "evidence" ? "Unconfirmed editions" : "Since")} · ${h(facetLabel(k,params[k]))} ${icon("x")}</a>`).join("")}<button data-act="clear">Clear all</button></div>` : ""}
    ${chosen().length ? `<a class="hits" href="${h(toCompare())}">Compare selected (${chosen().length}) ${icon("arrow-right")}</a>` : ""}
    ${filterPanel()}
    ${hits ? `<a class="hits" href="${h(link("library",{q:params.q}))}">Search the field guide · ${hits.length} matching sections ${icon("arrow-right")}</a>` : ""}
    <div class="cards ${list ? "list" : ""}">${slice(rows,page).map(card).join("")}</div>
    ${rows.length ? pager(rows.length,page) : empty(params.saved ? "No saved resources match" : "No matching resources")}
    </section>`
}

function editionNotice(r) {
  return params.evidence === "include" && editionMatch(r,params) === "Unconfirmed"
    ? "<strong>Unconfirmed edition match</strong><br>" : ""
}

function related(r) {
  const direct = relations(r.id,connections)
  const engines = new Set((r.details.variants || []).map(v => v.engine).filter(Boolean))
  const candidates = db.records.filter(x => x.id !== r.id && x.group === r.group).map(x => {
    const reasons = []
    if (x.details.publisher && x.details.publisher === r.details.publisher) reasons.push("Publisher · "+x.details.publisher)
    const engine = x.details.variants?.find(v => engines.has(v.engine))?.engine
    if (engine) reasons.push("Engine · "+engine)
    if (x.category === r.category) reasons.push("Category · "+x.category)
    return {x,reasons}
  }).filter(c => c.reasons.length).sort((a,b) => b.reasons.length - a.reasons.length).slice(0,4)
  return `${(r.group === "browsers" || r.id === "webkit" || connections.dna.some(e => e.child === r.id || e.parent === r.id)) ? `<h2><a href="${h(link("ecosystem",{view:"dna",browser:r.id}))}">Browser DNA</a></h2>` : ""}
    ${r.id === "icab" ? '<p><a href="#resource/icab-kiosk">Kiosk mode for Mac</a></p>' : ""}
    ${r.id === "icab-kiosk" ? '<p><a href="#resource/icab">iCab for Mac and iCloud sync notice</a></p>' : ""}
    ${r.id === "webkitgtk" ? `<h2><a href="${h(link("ecosystem",{view:"releases",browser:"webkit"}))}">Release tracker</a></h2>` : ""}
    ${direct.length ? `<ul>${direct.map(rel =>
    `<li><a href="${h(link("ecosystem",{view:rel.view,node:rel.node}))}">${h(rel.text)}</a></li>`).join("")}</ul>` : ""}
    ${candidates.length ? `<h2>Related resources</h2><ul>${candidates.map(({x,reasons}) =>
      `<li><a href="${h(link("resource/"+x.id,{...params,section:""}))}">${h(x.name)}</a>
      <small>${h(reasons.join(" / "))}</small></li>`).join("")}</ul>` : ""}`
}

const httpFields = [["getRedirects", "GET redirects"], ["timeoutPolicy", "Default timeout policy"]]
const extractionFields = [["extractionWorkflow", "Extraction workflow"], ["resultType", "Example result"]]
const captureFields = Object.entries({
  "fullPage": "Full-page capture",
  "pdfOutput": "PDF output",
  "captureSchedule": "Scheduled capture",
  "changeDetection": "Change detection",
  "captureNotes": "Capture notes"
})
const deviceFields = Object.entries({
  "deviceFamily": "Device family",
  "vehicleUse": "Vehicle use",
  "consoleType": "Console type",
  "xrSupport": "XR support",
  "readerFeatures": "E-reader features",
  "displayAccess": "Web access on display",
  "boardSetup": "Browser installation",
  "handheldUse": "Handheld use",
  "handheldType": "Handheld application",
  "renderingMode": "Rendering mode",
  "pageProcessing": "Page processing",
  "runtimeType": "Runtime type",
  "kioskType": "Kiosk deployment",
  "sessionControl": "Visitor session",
  "deviceMaker": "Device manufacturer",
  "integration": "Integration type",
  "firmware": "System or firmware",
  "updateMethod": "Update method",
  "inputMethods": "Input methods",
  "hardwareRequirements": "Hardware requirements",
  "scriptSupport": "JavaScript support",
  "deviceUserAgent": "User-Agent evidence"
})
const inAppFields = Object.entries({
  "hostApp": "Host application",
  "implementation": "Browser implementation",
  "userAgent": "User-Agent evidence",
  "isolation": "Cookies and storage",
  "injection": "JavaScript injection",
  "externalBrowser": "External browser",
  "linkHistory": "Link history",
  "telemetry": "Tracking and telemetry",
  "miniApps": "Mini apps",
  "verifiedVersion": "Last verified app version"
})

function price(p) {
  if (p.amount === null) return "Price unverified"
  return p.amount === "0" ? "No charge" : p.currency+" "+p.amount+" / "+p.unit
}

function planSummary(p) {
  return [p.edition, p.pricing, price(p), p.billing === "No charge" ? "" : p.billing,
    "Registration · "+(p.account || "Unverified"), "Card · "+(p.card || "Unverified")].filter(Boolean).join(" · ")
}

function accessPanel(r) {
  if (!r.access?.length) return ""
  const matches = matchingPlans(r,params)
  return `<section class="access-panel" aria-label="Pricing and access">
    <h2>Pricing &amp; access</h2>
    <p>Selected offers at the review date. Check current terms before signing up. <a href="#pricing">Browse all reviewed plans</a></p>
    ${r.access.map(p => `<div class="offer">
      <div class="offer-heading"><h3>${h(p.edition)}</h3><strong>${h(price(p))}</strong></div>
      <div class="tags">${[p.pricing,p.billing !== "No charge" && p.billing !== "Unverified" && p.billing,
        p.deployment !== "Unverified" && p.deployment,matches.length < r.access.length && matches.includes(p) && "Matches filters"]
        .filter(Boolean).map(label => `<span>${h(label)}</span>`).join("")}</div>
      <p>${h(p.scope)}</p>
      <div>Registration · ${h(p.account || "Unverified")}<br>Payment card · ${h(p.card || "Unverified")}</div>
      <small>${ext(p.source,"Provider terms")}${p.accountSource ? " · "+ext(p.accountSource,"Account policy") : ""} · Reviewed ${h(p.reviewed)}</small>
    </div>`).join("")}</section>`
}

function pricingPage() {
  const rows = db.records.filter(r => r.access?.length).sort((a,b) => a.name.localeCompare(b.name,"en"))
  const links = [["Free software",{pricing:"Free"}],["Free tiers",{pricing:"Freemium"}],
    ["Trials",{pricing:"Free trial"}],["Intro credits",{pricing:"Intro credits"}],
    ["No card required",{card:"Not required"}],["No registration required",{account:"Not required"}],
    ["Subscription",{billing:"Subscription"}],["Pay as you go",{billing:"Pay as you go"}],
    ["Self-hosted",{deployment:"Self-hosted"}]]
  return `<section class="wrap inner">${back()}<h1>Pricing &amp; access</h1>
    <p>${rows.reduce((n,r) => n+r.access.length,0)} reviewed offers across ${rows.length} products. Free tiers can have limits. Trials expire and introductory credits may run out. Hosting costs and software licenses are separate.</p>
    <nav class="audit-states" aria-label="Access filters">${links.map(([label,filters]) =>
      `<a href="${h(link("catalog",filters))}">${h(label)} ${count(rows.filter(r => matchingPlans(r,filters).length).length)}</a>`).join("")}</nav>
    <p>Counts refer to products. Combine filters in the catalog to match one offer. Select a product for sources, limits and review dates.</p>
    <div class="plan-list">${rows.map(r => `<a href="${h(link("resource/"+r.id,{section:"pricing"}))}">
      <strong>${h(r.name)}</strong><span>${r.access.map(p => h(p.edition+" · "+price(p))).join("<br>")}</span></a>`).join("")}</div>
    </section>`
}

function identity(r, field) {
  const entries = Object.entries(r.profileFacts || {}).filter(([key]) => !field || key === field)
  if (!entries.length) return ""
  return `<section class="identity" aria-label="Product background">
    <h2>Product background</h2>
    <dl>${entries.map(([key,f]) => `<dt>${h(key)}</dt><dd><strong>${h(f.value)}</strong>
      <span>${h(f.scope)}</span><small>${ext(f.source,"Source")} · Reviewed ${h(f.reviewed)}</small></dd>`).join("")}</dl>
  </section>`
}

function alternatives(r) {
  if (!r.alternatives?.length) return ""
  return `<section aria-label="Alternatives to compare"><h2>Alternatives to compare</h2>
    <p>Same specialty · ${h(r.category)}. Shared platforms are listed where documented. Check features and notices before choosing.</p>
    <ul class="alternatives">${r.alternatives.map(a =>
      `<li><div><a href="${h(link("resource/"+a.id,{...params,section:""}))}">${h(a.name)}</a>
        <small>${h(a.platforms.join(", ") || "Specialty match only")}</small></div>
        <a href="${h(link("compare",{ids:r.id+","+a.id}))}">Compare with ${h(a.name)} ${icon("arrow-right")}</a></li>`
    ).join("")}</ul></section>`
}

function profileHistory(r, history, expanded) {
  if (!history.length) return ""
  const visible = expanded ? history : history.slice(0,3)
  return `<section aria-label="Profile history"><h2>Profile history</h2>
    <p>Catalog edits by version. Dates refer to this guide’s releases.</p>
    <ul class="edit-log">${visible.map(s =>
      `<li>${ext(repo+"/compare/"+s.base+"...v"+s.version,"v"+s.version)} <time>${h(s.date)}</time>
        <span>${changeLine(s.changes[r.id])}</span></li>`).join("")}</ul>
    ${visible.length < history.length ? `<a href="${h(link("resource/"+r.id,{...params,section:"history"}))}">View all ${history.length} edits</a>` : ""}
    </section>`
}

const packageFields = [
  ["Identifier", e => e.identifier], ["Store slug", e => e.slug],
  ["Publisher", e => e.publisher], ["Required APIs", e => e.required.join(", ") || "None declared"],
  ["Required hosts", e => e.requiredHosts.join(", ") || "None declared"],
  ["Optional APIs", e => e.optional.join(", ") || "None declared"],
  ["Optional hosts", e => e.optionalHosts.join(", ") || "None declared"],
  ["Reviewed", e => e.reviewed]
]

function packageCell(e) {
  if (!e) return "Not verified"
  return ext(e.listing,e.distribution) + " · " + h(e.version) + " · MV" + e.manifest +
    "<br>" + (e.policy ? ext(e.policy,"Privacy policy") : "Policy not verified")
}

function packageTable(rows) {
  const fields = packageFields.filter(([name,value]) => name !== "Store slug" || rows.some(e => e && value(e)))
  return fields.map(([label,value]) => '<tr><th scope="row">' + label + "</th>" +
    rows.map(e => "<td>" + h(e && value(e) || "Not verified") + "</td>").join("") + "</tr>").join("")
}

function packagePanel(r) {
  const editions = Object.entries(r.extensionPackages)
  return '<section class="packages"><h2>Extension packages</h2>' +
    '<p>Manifest declarations at review time. Optional access needs a separate grant. These lists do not show actual use or all content script matches. Only reviewed builds appear here.</p>' +
    '<div class="table-wrap" role="region" aria-label="Package comparison" tabindex="0"><table><thead><tr><th scope="col">Field</th>' +
    editions.map(([host,e]) => '<th scope="col">' + h(host) + "<br>" + packageCell(e) + "</th>").join("") +
    "</tr></thead><tbody>" + packageTable(Object.values(r.extensionPackages)) + "</tbody></table></div>" +
    "<details><summary>Package SHA-256</summary>" + editions.map(([host,e]) =>
      "<p>" + h(host) + " · <code>" + h(e.sha256) + "</code></p>").join("") + "</details></section>"
}

function automationPanel(r) {
  return '<section class="automation-configs"><h2>Automation compatibility</h2>' +
    '<p>Selected configurations. Local execution can still involve remote services. Repository licenses cover the linked code only.</p>' +
    r.automationConfigs.map(c => '<h3>' + h(c.deployment) + ' · ' + h(c.compatibility) + '</h3>' +
      '<div class="chips">' + c.interfaces.map(value => '<a href="' +
        h(link("catalog",{execution:c.deployment,interface:value})) + '">' + h(value) + '</a>').join("") +
        '</div><p>' + ext(c.source,"Source · " + c.reviewed) + '</p>').join("") + '</section>'
}

function detail(r) {
  if (!r) return empty("Unknown resource")
  const d = r.details
  const supporting = (d.sources || []).filter(url => ![r.website, r.github, d.homepage, d.releases].includes(url))
  const fields = [["Category", r.category], ["Publisher or project", d.publisher], ["Engine notes", r.engine],
    ["Source model", d.model], ["Repository scope", d.repositoryScope],
    ["Repository license", r.license], ["License notes", d.licenseNote], ["Channels", d.channels?.join(", ")],
    ["Profile storage", d.storage?.join(", ")], ["Status", r.status], ["Reviewed", r.reviewed]]
  const featureRows = [...deviceFields, ...captureFields, ...extractionFields, ...httpFields].filter(([key]) => d[key]).map(([key, label]) => [label, d[key]])
  fields.push(...featureRows)
  if (d.hostApp) fields.push(...inAppFields.map(([key, label]) => [label, d[key]]))
  const tech = fields.filter(([name,v]) => v && ["Engine notes","Source model","Repository scope","Repository license","License notes","Profile storage"].includes(name))
  tech.push(...featureRows)
  const relatedFields = keys => inAppFields.filter(([key]) => keys.includes(key)).map(([, label]) => label)
  const privacyFields = ["Profile storage", ...relatedFields(["isolation","injection","linkHistory","telemetry"])]
  if (d.hostApp) tech.push(...fields.filter(([label,v]) => v && relatedFields(["implementation","userAgent","miniApps","externalBrowser","verifiedVersion"]).includes(label)))
  const history = (db.changes || []).filter(s => s.changes[r.id])
  const facts = r.profileFacts || {}
  const channels = (connections.releases || []).filter(item => item.product === r.id)
  const sections = {overview:true,technical:tech.length || d.variants || r.extensionPackages || r.automationConfigs,privacy:facts["Privacy notice"] || r.privacyEvidence?.length || d.advisory || fields.some(([label,v]) => v && privacyFields.includes(label)),
    pricing:r.access?.length, releases:channels.length || facts["Release tag"] || d.releases || d.channels,research:r.citation,sources:true,history:history.length}
  const current = Object.hasOwn(sections,params.section) && sections[params.section] ? params.section : "overview"
  const show = name => current === "overview" || current === name
  const visible = current === "overview" ? fields : current === "technical" ? tech :
    fields.filter(([name]) => current === "privacy" ? privacyFields.includes(name) :
      current === "releases" && ["Status","Channels","Reviewed"].includes(name))
  return `<div class="wrap inner">${back()}<article class="panel">
    <div class="row">${mark(r)}<h1>${h(r.name)}</h1>${save(r)}</div>
    ${country(r,true)}${platforms(r,true)}${extensionHosts(r,true)}${lifecycle(r,true)}
    <p>${editionNotice(r)}${h(d.summary)}</p>
    ${connections.tree?.edges.some(e=>[e.parent,e.child].includes(r.id)) || connections.tree?.events.some(e=>e.products.includes(r.id)) ?
      `<a class="more" href="#ecosystem?view=family&amp;focus=${r.id}">Browser Family Tree</a>` : ""}
    ${organizationLinks(connections.organizations,r.id)}
    ${(connections.graveyard || []).filter(item => item.product === r.id).map(item =>
      `<p><a href="${h(link("ecosystem",{view:"graveyard",entry:item.id}))}">Browser graveyard · ${h(item.name)}</a></p>`).join("")}
    ${connections.tv?.some(row => row.profile === r.id) ?
      `<p><a href="#ecosystem?view=tv&amp;browser=${h(r.id)}">TV engines by year</a></p>` : ""}
    ${connections.releaseEvents?.some(row => row.product === r.id) ?
      `<p><a href="${h(link("ecosystem",{view:"releases",tab:"events",product:r.id}))}">Product updates</a></p>` : ""}
    <p><a href="#quality">${coverage(r,true)} · Data quality</a>
      ${r.researchTasks?.length ? ` · <a href="#research?product=${r.id}">Research tasks (${r.researchTasks.length})</a>` : ""}</p>${advisory(r)}
    ${["mozilla-firefox", "brave", "mullvad-browser", "tor-browser", "yandex-browser"].includes(r.id)
      ? '<p><a href="guide/research/osint-browsers/">Compare browsers for OSINT</a></p>' : ""}
    <div class="links">${d.homepage ? ext(d.homepage,"Website") : ""}${ext(r.website, r.website === r.github ? "Primary source · GitHub" : "Primary source")}
    ${r.github && r.github !== r.website ? ext(r.github,"GitHub") : ""}
    ${d.releases && d.releases !== r.website ? ext(d.releases,"Releases") : ""}${documentation(r) ? ext(documentation(r),"Documentation") : ""}${["GitLab","Privacy notice"].map(k => facts[k] ? ext(facts[k].source,k) : "").join("")}
    ${ext(r.guide,"Read the guide")}
    <a href="resources/${h(r.id)}/">Profile</a> ${compareButton(r)}<button data-ws="edit" data-id="${r.id}">Notes &amp; lists</button><button data-act="share">${icon("link")}Copy link</button></div>
    <nav class="links profile-sections" aria-label="Profile sections">${Object.keys(sections).filter(k => sections[k]).map(k =>
      `<a href="${h(link("resource/"+r.id,{...params,section:k === "overview" ? "" : k}))}"
      ${current === k ? 'aria-current="page"' : ""}>${k[0].toUpperCase()+k.slice(1)}</a>`).join("")}</nav>
    ${current === "sources" ? "<h2>Sources and evidence</h2>" : ""}
    ${r.icon.artwork === "venue" ? "<p>Icon of the publication venue or source.</p>" : ""}
    ${r.icon.artwork === "provider" ? "<p>The icon identifies the provider or host. A separate component logo remains unverified.</p>" : ""}
    ${current === "sources" && r.icon.artwork === "readme" ? "<p>The thumbnail shows artwork from the project README. A standalone logo remains unverified.</p>" : ""}
    <dl>${visible.filter(([,v]) => v).map(([k,v]) => `<dt>${k}</dt><dd>${h(v)}</dd>`).join("")}</dl>
    ${current === "privacy" && r.privacyEvidence ? evidencePanel(r) : ""}
    ${show("technical") && r.automationConfigs ? automationPanel(r) : ""}
    ${show("technical") && r.extensionPackages ? packagePanel(r) : ""}
    ${show("pricing") ? accessPanel(r) : ""}
    ${current === "releases" && channels.length ? `<section aria-label="Channel observations">
      <h2>Channel observations</h2><ul>${channels.map(item => `<li>${ext(item.source,item.label)}
      <strong>${h(item.version)}</strong> · Checked ${h(item.checked)}${item.stale ? " · Recheck due" : ""}</li>`).join("")}</ul>
      </section>` : ""}
    ${show("sources") ? identity(r) : current === "releases" ? identity(r,"Release tag") :
      current === "privacy" ? identity(r,"Privacy notice") : ""}
    ${show("technical") && d.variants ? `<h2>Documented editions</h2>${d.variants.map(v =>
      `<p>${h([v.platforms.join(", "), v.engine, v.javascript].filter(Boolean).join(" · "))}</p>`).join("")}` : ""}
    ${show("research") && r.citation ? researchProfile(r) : ""}
    ${!r.citation && db.records.some(p => p.citation?.related.includes(r.id)) ?
      '<h2>Related reading</h2><ul>' + db.records.filter(p => p.citation?.related.includes(r.id)).map(p =>
        '<li><a href="#resource/' + h(p.id) + '?section=research">' + h(p.name) + '</a></li>').join("") + '</ul>' : ""}
    ${show("sources") && supporting.length ? `<h2>Supporting sources</h2><ol>${supporting.map(url => `<li>${ext(url,url)}</li>`).join("")}</ol>` : ""}
    ${show("sources") && Object.keys(r.fieldSources || {}).length > 1 ? `<h2>Field sources</h2>
      <ul>${Object.entries(r.fieldSources).map(([k,u]) => `<li>${ext(u,k)}</li>`).join("")}</ul>` : ""}
    ${show("sources") ? recordAudit(r) : ""}
    ${current === "overview" ? profileCases(r) + alternatives(r) + related(r) : ""}
    ${show("history") ? profileHistory(r,history,current === "history") : ""}
    <p>Only documented fields are shown. Repository licenses apply to the linked code. Inclusion does not imply endorsement.</p>
    </article></div>`
}

function citationDownloads() {
  return '<nav class="links" aria-label="Download complete bibliography">All citations ' +
    [["bib","BibTeX"],["ris","RIS"],["csl.json","CSL JSON"]].map(([file,label]) =>
      '<a href="downloads/references.' + file + '" download>' + label + ' ' + icon("download") + '</a>').join("") + '</nav>'
}

function researchProfile(r) {
  const c = r.citation
  const people = c.authors.map((name,i) => '<li>' + h(name) +
    (c.affiliations[i] ? ' · ' + h(c.affiliations[i]) : ' · Affiliation unverified') + '</li>').join("")
  const links = [[c.doi && "https://doi.org/" + c.doi,c.doi], [c.fullText,"Full text"],
    [c.code,"Code"], [c.dataset,"Dataset"], [c.artifact,"Research materials"]]
  return '<section class="research-note"><h2>' + h(c.title) + '</h2><p>' +
    h([c.venue,c.year,c.issue && "Issue " + c.issue,c.pages].filter(Boolean).join(" · ")) +
    '</p><h3>' + (r.category === "Guidance" ? "Editors" : "Authors") + '</h3><ul>' + people +
    '</ul><div class="links">' + links.filter(([url],i) => url && (i !== 4 || ![c.dataset,c.code].includes(url)))
      .map(([url,label]) => ext(url,label)).join("") + '</div><h3>Editorial abstract</h3><p>' +
    h(c.abstract) + '</p><h3>Methods</h3><p>' + h(c.methods) + '</p><h3>Limitations</h3><p>' +
    h(c.limitation) + '</p><h3>Related products</h3><p>For context. These products may not have been tested in the study.</p>' +
    '<div class="chips">' + c.related.map(id => '<a href="#resource/' + h(id) + '">' + h(index.get(id).name) +
    '</a>').join("") + '</div>' + citationDownloads() + '</section>'
}

function paperLibrary() {
  const all = db.records.filter(r => r.citation)
  const hits = publicationSearch(all,params)
  const page = pageOf(hits)
  const unique = field => [...new Set(all.flatMap(r => r.citation[field]))].sort()
  const filters = [["year","Year",unique("year").reverse()],["topic","Topic",unique("topics")],
    ["venue","Venue",unique("venue")],["material","Available material",["DOI","Full text","Code","Dataset","Research materials"]]]
  return '<div class="filter-grid">' + filters.map(([key,label,values]) =>
    '<label>' + label + '<select class="box" data-paper="' + key + '"><option value="">All</option>' +
    values.map(v => '<option' + (params[key] === String(v) ? ' selected' : '') + '>' + h(v) + '</option>').join("") +
    '</select></label>').join("") + '</div><div class="toolbar"><h2 aria-live="polite">' + hits.length +
    ' publications</h2><a href="#library?view=papers">Reset filters</a></div>' +
    (hits.length ? slice(hits,page).map(r => {
      const c = r.citation
      const href = link("resource/"+r.id,{...params,section:"research"})
      return '<a class="item paper" href="' + h(href) + '"><div class="row">' + mark(r) +
        '<div><small>' + h(c.year + " · " + c.venue) + '</small><h3>' + h(c.title) +
        '</h3></div></div><p>' + h(c.authors.join(", ")) + '</p><p>' + h(c.finding) +
        '</p><div class="tags">' + [...c.topics,c.code && "Code",c.dataset && "Dataset",c.fullText && "Full text"]
          .filter(Boolean).map(t => '<span>' + h(t) + '</span>').join("") + '</div></a>'
    }).join("") : '<p>No publications match. Try another topic or clear the filters.</p>') + pager(hits.length,page)
}

function sourceLibrary() {
  const query = (params.q || "").trim().toLowerCase()
  const options = ["added","existing","related","held","excluded"]
  let count = 0
  const cards = (db.directories || []).map(d => {
    const context = [d.name,d.url,d.scope,d.operator,d.bias,d.terms].join(" ")
    const matches = d.decisions.filter(item =>
      (!params.decision || item.status === params.decision) &&
      [context,item.label,item.target,item.reason,item.status].join(" ").toLowerCase().includes(query))
    if (!matches.length) return ""
    count += matches.length
    return `<article class="panel source-review">
      <h3><img width="42" height="42" alt="" src="${h(d.logo.path)}">${ext(d.url,d.name)}</h3>
      <small>Operator · ${h(d.operator)} · Reviewed ${h(d.reviewed)}</small>
      <p>${h(d.scope)} ${h(d.bias)} ${h(d.terms)}</p>
      <div class="links">${d.policies.map(url => ext(url,url.split("/").filter(Boolean).pop().replaceAll("-"," "))).join("")}</div>
      <ul>${matches.map(m => `<li><strong>${h(m.status)}</strong> ${ext(d.url.slice(0,-1)+m.path,m.label)}
        ${m.target ? ` · <a href="${h(go({},"resource/"+m.target))}">${m.status === "related" ? "Related record" : "Catalog record"} · ${h(index.get(m.target).name)}</a>` : ""}
        <small>${h(m.reason)}</small></li>`).join("")}</ul></article>`
  }).join("")
  return `<h2>External sources · ${count} listings</h2>
    <p>Selected listings can refer to the same product. Shared operators may repeat the same claims.
    Related records cover different editions or components. Held listings need more evidence.</p>
    <div class="links"><label>Decision<select class="box" data-paper="decision"><option value="">All decisions</option>
    ${options.map(value => `<option value="${value}" ${params.decision === value ? "selected" : ""}>${value}</option>`).join("")}</select></label>
    <a href="#library?view=sources">Reset filters</a><a href="downloads/directories.json" download>Download JSON</a></div>
    ${cards || "<p>No listings match these filters.</p>"}`
}

const isLab = e => e.basis === "Lab observation"

function evidenceItem(e) {
  const fields = [["Platform or host",e.platform],["Build scope",e.build],["Fix reported",e.fix],
    ["Event",e.event],["Reviewed",e.reviewed],["SHA-256",e.sha256]]
  return `<div class="finding">
    <div class="tags"><span>${h(e.topic)}</span><span>${h(e.basis)}</span></div>
    <h4>${h(e.title)}</h4><p>${h(e.note)}</p>
    <small>Evidence · ${h(e.strength)}</small>
    <dl>${fields.filter(([,v]) => v).map(([key,v]) =>
      `<dt>${key}</dt><dd>${h(v)}</dd>`).join("")}</dl>
    ${ext(e.source,"Evidence source")}</div>`
}

function evidencePanel(r) {
  const normal = r.privacyEvidence.filter(e => !isLab(e))
  const lab = r.privacyEvidence.filter(isLab)
  return `<section><h2>Privacy &amp; supply chain</h2>
    <a href="#library?view=privacy">Browse evidence across products</a>
    ${normal.map(evidenceItem).join("")}
    ${lab.length ? `<details ${params.lab === "yes" ? "open" : ""}><summary>Lab observations (${lab.length})</summary>
      ${lab.map(evidenceItem).join("")}</details>` : ""}</section>`
}

function privacyLibrary() {
  const all = db.records.flatMap(r => (r.privacyEvidence || []).map(e => ({r,e})))
  const query = (params.q || "").trim().toLowerCase()
  const filters = [["topic","Topic"],["basis","Source type"],["platform","Platform or host"]]
  const rows = all.filter(({r,e}) => isLab(e) === (params.lab === "yes"))
  const hits = rows.filter(({r,e}) => filters.every(([k]) => !params[k] || params[k] === e[k]) &&
    [r.name,r.id,...Object.values(e)].join(" ").toLowerCase().includes(query))
    .sort((a,b) => (b.e.event || "").localeCompare(a.e.event || "") ||
      b.e.reviewed.localeCompare(a.e.reviewed) || a.r.name.localeCompare(b.r.name))
  const page = pageOf(hits)
  return `<h2>Privacy &amp; supply chain</h2>
    <p>Each finding has a scope. Historical fixes are not recommended installation versions.
    A recorded signature does not establish privacy. Missing evidence is not a safety rating.</p>
    <div class="links"><a href="#library?view=privacy">Main review</a>
      <a href="#library?view=privacy&amp;lab=yes">Lab observations</a>
      <a href="#resource/cosign">Cosign</a><a href="#resource/slsa">SLSA</a>
      <a href="downloads/privacy.json" download>Download all evidence</a></div>
    <div class="filter-grid">${filters.map(([key,label]) =>
      `<label>${label}<select class="box" data-paper="${key}"><option value="">All</option>
      ${[...new Set(rows.map(({e}) => e[key]).filter(Boolean))].sort().map(v =>
        `<option ${params[key] === v ? "selected" : ""}>${h(v)}</option>`).join("")}</select></label>`).join("")}</div>
    <div class="toolbar"><h2 aria-live="polite">${params.lab === "yes" ? "Lab" : "Review"} · ${hits.length} findings</h2>
      <a href="#library?view=privacy${params.lab === "yes" ? "&amp;lab=yes" : ""}">Reset filters</a></div>
    ${hits.length ? slice(hits,page).map(({r,e}) =>
      `<article class="panel evidence-card"><div class="row">${mark(r)}
        <h3><a href="${h(link("resource/"+r.id,{...params,section:"privacy"}))}">${h(r.name)}</a></h3></div>
        ${evidenceItem(e)}</article>`).join("") : "<p>No findings match these filters.</p>"}
    ${pager(hits.length,page)}`
}

function library() {
  if (params.view === "privacy") return privacyLibrary()
  if (params.view === "sources") return sourceLibrary()
  if (params.view === "papers") return paperLibrary()
  const hits = sectionsFor(sections, params.q)
  const page = pageOf(hits)
  return `<p><a href="collections/osint-research-toolkit/">OSINT Research Toolkit</a> · <a href="guide/research/privacy-review/">Catalog privacy review</a></p>
    <h2>${hits.length} ${params.q ? "matching sections" : "articles"}</h2>
    ${slice(hits,page).map(s => {
      const pos = Math.max(0, s.text.toLowerCase().indexOf(params.q?.trim().split(/\s+/)[0]?.toLowerCase()) - 40)
      return `<a class="item" href="${h(s.href)}"><small>${h(s.page)}</small><h3>${h(s.title)} ${icon("arrow-up-right")}</h3>
        <p>${pos ? "…" : ""}${h(s.text.slice(pos,pos+180))}${s.text.length > pos+180 ? "…" : ""}</p></a>`
    }).join("")}${pager(hits.length,page)}`
}

function membersAt(version) {
  const ids = new Set(index.keys())
  for (const release of db.changes) {
    if (release.version === version) break
    for (const [key,delta] of Object.entries(release.changes)) {
      if (delta.kind === "added") ids.delete(key)
      if (delta.kind === "removed") ids.add(key)
    }
  }
  return ids
}

function databasePage() {
  const versions = [...db.changes.map(c => c.version),db.changes.at(-1).base.slice(1)]
  const from = versions.includes(params.from) ? params.from : "1.85.0"
  const to = versions.includes(params.to) ? params.to : db.version
  const before = membersAt(from), after = membersAt(to)
  const added = [...after].filter(k => !before.has(k)).sort()
  const removed = [...before].filter(k => !after.has(k)).sort()
  const diff = [...added,...removed]
  const page = pageOf(diff)
  const picker = (key,label,value) => `<label>${label}<select data-snapshot="${key}">
    ${versions.map(v => `<option value="${h(v)}" ${v === value ? "selected" : ""}>v${h(v)}</option>`).join("")}</select></label>`
  return `<section class="wrap inner database">
    <a class="back" href="#downloads">${icon("arrow-left")} Downloads</a>
    <h1>Browser Intelligence Database</h1>
    <p>v${h(db.version)} · ${db.records.length} resources · ${versions.length} membership snapshots</p>
    <div class="files">
      <a class="item" href="api/v2/catalog.sqlite" download><img src="assets/sqlite.svg" width="92" height="44" alt="">
        <strong>Download SQLite</strong><p>Query products, findings, field quality and release membership offline.</p></a>
      <a class="item" href="api/v2/database.json" download><img src="assets/json.gif" width="44" height="44" alt="">
        <strong>Download JSON v2</strong><p>Look up a resource by stable ID and read its grouped fields.</p></a>
    </div>
    <div class="links"><a href="api/v2/index.json">API v2</a><a href="api/v2/schema.json">Schema</a>
      <a href="api/v2/mapping.json">Field mapping</a><a href="api/v2/checksums.json">SHA-256</a>
      <a href="api/v2/audit.json">Quality audit</a>
      ${ext(repo+"/blob/main/MIGRATION.md","Migration guide")}</div>
    <h2>Full product snapshots</h2>
    <p>These files use API v1 fields for direct comparison. Historical IDs alone do not describe older product features.</p>
    <div class="links">${[...new Set(["1.99.0","2.0.0",db.version])].map(v =>
      `<a href="api/v2/snapshots/${h(v)}.json" download>v${h(v)} JSON</a>`).join("")}
      <a href="api/v2/membership.json" download>All membership lists</a></div>
    <h2>Compare release membership</h2>
    <p>Compare two sets of IDs in either direction. Links open current profiles. See <a href="#changes">field changes</a> for edits to existing records.</p>
    <div class="filter-grid snapshot-picker">${picker("from","From",from)}${picker("to","To",to)}</div>
    <p class="snapshot-total" aria-live="polite">${before.size} → ${after.size} resources · ${added.length} added · ${removed.length} removed</p>
    ${slice(diff,page).map(key => {
      const r = index.get(key)
      return `<div class="item row">${r ? mark(r) : ""}<div><small>${after.has(key) ? "Added" : "Removed"} · ${h(key)}</small>
        ${r ? `<h3><a href="#resource/${h(key)}">${h(r.name)}</a></h3>` : ""}</div></div>`
    }).join("") || "<p>Both releases contain the same IDs.</p>"}${pager(diff.length,page)}
    </section>`
}

function downloads() {
  const files = ["catalog.json","backlog.json","privacy.json","directories.json","catalog.csv","statistics.json","changes.json","releases.json","release-events.json","quality.json","icon-coverage.json","ownership.json","dna.json","history.json","release-calendar.json","releases.ics","references.bib","references.ris","references.csl.json",...Object.keys(db.groups).map(g => g+".yaml")]
  return `<section class="wrap inner">${back()}<h1>Downloads</h1>
    <a class="box" href="#offline">Install app &amp; manage offline copies</a>
    <a class="item" href="#database"><strong>Browser Intelligence Database</strong>
      <p>Download SQLite or JSON, compare releases and migrate from API v1.</p></a><p><a href="api/v1/index.json">Public API v1</a> · ${ext(repo+"/blob/main/API.md","API documentation")}</p><p><a href="#ecosystem?view=releases">Release tracker</a></p><p><a href="#quality">Data Quality &amp; Freshness</a></p>
    <p>Catalog v${db.version} · ${db.records.length} reviewed resources. ${ext(repo+"/blob/v"+db.version+"/SITE.md","Format guide")}</p>
    <div class="files">${files.map(file => `<a class="item" href="downloads/${file}" download>${icon("download")} ${file}</a>`).join("")}</div>
    <p><a href="#pricing">Pricing &amp; access</a></p>
    <p><a href="#changes">What’s new in the catalog</a></p>
    <section aria-labelledby="scheduled-checks">
      <h2 id="scheduled-checks">Scheduled checks</h2>
      <p>Daily update checks, weekly directory comparisons and monthly full reviews flag items for editors. New entries require manual verification.</p>
      <div class="links">${ext(repo+"/actions/workflows/discovery.yml","Discovery runs")}
        ${ext(repo+"/actions/workflows/maintenance.yml","Source checks")}
        ${ext(repo+"/blob/main/scripts/discovery/README.md#scheduled-review","Review guide")}</div>
    </section>
    <h2>Release history</h2><p>Open the source snapshot for each tagged edition.</p>
    <div class="files">${db.history.map(v => `<a class="item" href="${h(v.url)}">v${v.version} · ${v.date} ${icon("arrow-up-right")}</a>`).join("")}</div>
    </section>`
}

// An open tab or a cached catalog can predate a newly shared resource.
async function refreshResource(id) {
  const main = $("#main")
  main.innerHTML = '<p class="wrap status" role="status">Checking the latest catalog…</p>'
  const pending = main.firstElementChild
  try {
    const fresh = await load("downloads/catalog.json?refresh=" + Date.now())
    if (!pending.isConnected) return
    index = new Map(fresh.records.map(r => [r.id, r]))
    db = fresh
    main.innerHTML = detail(index.get(id))
    if (!index.has(id) && navigator.serviceWorker?.controller)
      main.insertAdjacentHTML("beforeend", '<p class="wrap"><a href="#offline">Check for a newer offline catalog</a></p>')
    updateMarkCredit()
    document.title = (index.get(id)?.name || "Unknown resource") + " · Browsers & Antidetect"
  } catch {
    if (pending.isConnected) main.innerHTML = empty("Could not refresh the catalog. Reload to try again.")
  }
}

function updateMarkCredit() {
  const main = $("#main")
  main.querySelector(".mark-credit")?.remove()
  if (main.querySelector('[data-mark="tauri"]')) {
    main.insertAdjacentHTML("beforeend", `<p class="wrap mark-credit"><small>TAURI is a trademark of The Tauri Programme within the Commons Conservancy. ${ext("https://github.com/tauri-apps/tauri#licenses","Logo credits and terms")}</small></p>`)
  }
}

function render() {
  const [path, search] = location.hash.slice(1).split("?")
  route = path || "catalog"
  params = Object.fromEntries(new URLSearchParams(search))
  header()
  if (route === "catalog") $("#main").innerHTML = hero() + `<div id="results" class="wrap layout">${results()}</div>`
  else if (route === "workspace") $("#main").innerHTML = workspaceView({
    data:workspace,index,mark,save,available:!!store,...privateView
  })
  else if (route === "library") $("#main").innerHTML = `<section class="wrap inner">${back()}<h1>Research library</h1>
    <p><a href="collections/">Browse curated collections →</a></p>
    <p><a href="guide/research/glossary/">Browser glossary</a> · ${ext("guide/research/bibliography/","Annotated bibliography")} · ${ext("guide/research/reading-list/","Reading list")}</p>
    <nav class="links" aria-label="Library views"><a href="#library">Field guide</a>
      <a href="#library?view=papers">Publications (${db.records.filter(r => r.citation).length})</a>
      <a href="#research">Research Dashboard</a>
      <a href="#library?view=sources">External sources</a>
      <a href="#library?view=privacy">Privacy &amp; supply chain</a></nav>
    ${params.view === "papers" ? citationDownloads() : ""}
    ${input(params.q,params.view === "papers" ? "Search by title, author, affiliation, DOI or method…" : params.view === "privacy" ? "Search products, CVEs, builds or SHA-256…" : params.view === "sources" ? "Search directories, products or review notes…" : "Search every guide section…")}<div id="results">${library()}</div></section>`
  else if (route === "ecosystem") $("#main").innerHTML = ecosystem(db,connections,params)
  else if (route === "compare") {
    $("#main").innerHTML = comparePage()
    comparisonTable()
    recordComparison()
  }
  else if (route === "changes") $("#main").innerHTML = changesPage()
  else if (route === "pricing") $("#main").innerHTML = pricingPage()
  else if (route === "research") $("#main").innerHTML = researchPage()
  else if (route === "quality") $("#main").innerHTML = qualityPage()
  else if (route === "database") $("#main").innerHTML = databasePage()
  else if (route === "offline") { $("#main").innerHTML = offlinePage(db.version); setupOffline() }
  else if (route === "downloads") $("#main").innerHTML = downloads()
  else if (route.startsWith("resource/")) {
    const id = route.slice("resource/".length)
    if (index.has(id)) $("#main").innerHTML = detail(index.get(id))
    else refreshResource(id)
  }
  else $("#main").innerHTML = empty("Page not found")
  updateMarkCredit()
  document.title = ($(".organizations h3")?.textContent || $("#main h1")?.textContent || "Catalog") + " · Browsers & Antidetect"
}

function updateQuery(patch) {
  history.replaceState(null, "", go(patch))
  params = {...params, ...patch, page: ""}
  $("#results").innerHTML = route === "research" ? researchResults() : route === "library" ? library() : results()
  updateMarkCredit()
}


const chosen = () => comparison(params.ids, index)
const toCompare = () => link("compare", params)
const selection = () => chosen().map(id => index.get(id))
const facetLabel = (key,v) => key === "qualityField" ? auditFields[v] || v : key === "useCase" ? useCases.find(c => c.id === v)?.title || v : v
const filterKeys = [...Object.keys(facets), "since", "evidence"]

function compareButton(r) {
  const on = chosen().includes(r.id)
  return `<button class="compare" data-act="compare:${r.id}" aria-pressed="${on}" aria-label="Compare ${h(r.name)}">
    ${icon(on ? "check" : "git-compare-arrows")} ${on ? "Selected" : "Compare"}</button>`
}

function filterPanel() {
  return `<dialog aria-labelledby="filters-heading" id="filters"><form id="facets">
    <div class="toolbar"><h2 id="filters-heading">Filters</h2><button type="button" aria-label="Close" data-act="close">${icon("x")}</button></div>
    <p>Country refers to the documented publisher or project origin. Select the evidence type to narrow the results.</p>
    <p>Historical marks past generations. Outdated marks editions with documented end of support or maintenance. Unmarked entries may still need review.</p>
    <p>Extension browser identifies a documented host. Web indicates a browser interface and Docker a container deployment.</p>
    <p>Platform, engine and runtime must match a single documented edition. Strict matching excludes missing values. Include unconfirmed editions to see partial matches with a missing engine or runtime. Conflicting values are always excluded.</p>
    <p>Pricing, billing, registration, payment card and plan deployment must match one offer. Unverified means the provider terms did not establish the answer. <a href="#pricing">Browse reviewed offers</a></p>
    <p>Catalog field alone selects applicable records. Add an evidence status to match that specific field. Outdated evidence refers to the review date.</p>
    <div class="filter-grid">${Object.entries(facets).map(([key, label]) =>
      `<label>${label}<select name="${key}"><option value="">Any</option>${(key === "fieldStatus" && db.audit ? Object.keys(db.audit.states) : options(db.records,key)).map(v =>
        `<option value="${h(v)}" ${params[key] === v ? "selected" : ""}>${h(facetLabel(key,v))}</option>`).join("")}</select></label>`).join("")}
      <label>Edition evidence<select name="evidence"><option value="">Strict matches only</option>
        <option value="include" ${params.evidence === "include" ? "selected" : ""}>Include unconfirmed editions</option>
      </select></label>
      <label>Reviewed since<input type="date" name="since" value="${h(params.since || "")}"></label>
    </div>
    <div class="toolbar"><button type="button" data-act="reset">Clear filters</button><button class="primary">Apply filters</button></div>
  </form></dialog>`
}

function exportMenu() {
  return `<details class="export"><summary class="box" title="Export results" aria-label="Export results">${icon("download")}</summary>
    <div>${route === "compare" ? '<button data-act="matrix:csv">Download CSV</button><button data-act="matrix:md">Download Markdown</button>' : '<button data-act="csv">Download CSV</button>'}<button data-act="json">Download JSON</button></div></details>`
}

function exportRows(format) {
  const rows = route === "compare" ? selection() : select(db.records,params,saved)
  const csv = format === "csv"
  const include = route === "catalog" && params.evidence === "include"
  const records = include ? rows.map(r => ({...r,editionMatch:editionMatch(r,params)})) : rows
  const columns = include ? [...db.columns,"editionMatch","editionFilter"] : db.columns
  const filter = Object.fromEntries(["platform","engine","runtime","evidence"].filter(k => params[k]).map(k => [k,params[k]]))
  if (include) for (const record of records) record.editionFilter = filter
  const ids = new Set(records.map(r => r.id))
  const changes = (db.changes || []).map(s => ({...s,changes:Object.fromEntries(
    Object.entries(s.changes).filter(([id]) => ids.has(id)))}))
  const content = csv ? asCSV(records,columns) : JSON.stringify({...db,columns,records,changes},null,2)
  const a = document.createElement("a")
  a.href = URL.createObjectURL(new Blob([content], {type:csv ? "text/csv;charset=utf-8" : "application/json"}))
  a.download = `browsers-${db.version}-${rows.length}.${format}`
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href),5000)
  $("details.export").open = false
}

const comparisonKeys = {"Publisher":"publisher", "Editions":"variants", "Engine notes":"engine",
  "Source model":"model", "License":"license", "Release channels":"channels", "Profile storage":"storage"}

function coverage(r, showMeter = false) {
  const states = Object.values(r.quality || {}).filter(v => v !== "Not applicable")
  const count = states.filter(v => v === "Documented").length
  if (!showMeter) return states.length ? `<span>${count}/${states.length} fields documented</span>` : ""
  return states.length ? `<span class="profile-coverage"><meter aria-label="Documented catalog fields" min="0" max="${states.length}" value="${count}"></meter> ${count}/${states.length} fields documented</span>` : ""
}

function changeLine(item) {
  return item.kind === "updated" ? "Updated · " + h(item.fields.map(f => f.replace(/^profile\./,"Product background · ").replace(/^citation\./,"Source · ")).join(", ")) : h(item.kind)
}

function changesPage() {
  return `<section class="wrap inner">${back()}<h1>What’s new</h1>
    <p>Catalog field differences between published versions. Review dates and editorial corrections are distinct from product releases.</p>
    ${(db.changes || []).map(s => `<h2>${h(s.base)} → v${h(s.version)}</h2>
      <p>${h(s.date)} · ${s.before} → ${s.after} resources ·
      ${ext(repo+"/compare/"+s.base+"...v"+s.version,"Compare snapshots")}</p>
      ${["added","updated","removed"].map(kind => {
        const items = Object.entries(s.changes).filter(([,item]) => item.kind === kind)
        return items.length ? `<h3>${h(kind[0].toUpperCase()+kind.slice(1))} (${items.length})</h3>
          <ul>${items.map(([id,item]) => `<li>${index.has(id) ? `<a href="#resource/${h(id)}">${h(index.get(id).name)}</a>` : h(id)}
          ${item.fields.length ? " · "+h(item.fields.join(", ")) : ""}</li>`).join("")}</ul>` : ""
      }).join("")}`).join("")}</section>`
}

const auditFields = {publisher:"Publisher", website:"Primary source", model:"Source model", engine:"Engine notes",
  variants:"Editions", channels:"Channels", storage:"Storage", license:"License"}

function recordAudit(r) {
  if (!r.fieldStatus) return ""
  return `<details class="audit-box"><summary>Field evidence</summary>
    <p>Verified means a field has a specific source. Unknown fields may still need review. Outdated refers to the review date.</p>
    <ul>${Object.entries(r.fieldStatus).map(([field,status]) => {
      const refs = r.conflictSources?.[field] || (r.fieldSources?.[field] ? [r.fieldSources[field]] : [])
      return `<li><span>${auditFields[field]} · <a href="${h(link("catalog",{qualityField:field,fieldStatus:status}))}">${h(status)}</a></span>
        <span>${refs.map((url,i) => ext(url,"Source "+(i+1))).join(" ")}</span></li>`
    }).join("")}</ul></details>`
}

function auditOverview(a) {
  if (!a) return ""
  const c = a.comparison
  const applicable = Object.values(a.byGroup).reduce((sum,b) => sum+b.applicable,0)
  const delta = c.after - c.before
  const changes = Object.entries(c.fields)
  return `<section class="audit" aria-label="Field evidence summary">
    <h2>Field evidence · ${h(a.asOf)}</h2>
    <p>${c.after} of ${applicable} applicable fields documented (${(100*c.after/applicable).toFixed(1)}%). Counts below refer to fields. Each link opens matching resources.</p>
    <div class="audit-states">${Object.entries(a.states).map(([key,n]) =>
      `<a href="${h(link("catalog",{fieldStatus:key}))}">${h(key)} ${count(n)}</a>`).join("")}</div>
    <p>Verified fields have a dedicated citation, including each primary URL. Unverified values lack one. Unknown covers missing values. Conflicting requires competing sources. Outdated means the record review was at least 180 days old at release. These labels do not rate product safety.</p>
    <h2>v${h(c.base)} → v${h(a.version)}</h2>
    <p>Documented fields ${c.before} → ${c.after} (${delta > 0 ? "+" : ""}${delta}) · ${c.added.length} resources added · ${c.removed.length} removed · ${changes.length} existing records gained or lost fields.</p>
    ${changes.length ? `<ul>${changes.map(([id,v]) => `<li><a href="#resource/${h(id)}">${h(index.get(id)?.name || id)}</a>
      ${v.gained.length ? " · Gained "+h(v.gained.join(", ")) : ""}${v.lost.length ? " · Lost "+h(v.lost.join(", ")) : ""}</li>`).join("")}</ul>` : ""}
    <details class="audit-box"><summary>Coverage by specialty (${Object.keys(a.byCategory).length})</summary>
      <p>Documented and verified counts use the same applicable fields.</p>
      <ul>${Object.entries(a.byCategory).sort(([x],[y]) => x.localeCompare(y,"en")).map(([name,b]) =>
        `<li><a href="${h(link("catalog",{category:name}))}">${h(name)} (${b.records})</a>
        <span>${b.documented}/${b.applicable} documented · ${b.verified}/${b.applicable} verified</span></li>`).join("")}</ul>
    </details></section>`
}

const taskLabels = {research:"Source research",lab:"Lab work",development:"Development",
  planned:"Planned",deferred:"Deferred",open:"Open",recheck:"Recheck",closed:"Closed"}

function researchResults() {
  const tasks = db.backlog.tasks
  const filters = [["kind","Work type"],["status","Status"],["priority","Priority"],["section","Area"]]
  const terms = (params.q || "").trim().toLowerCase().split(/\s+/)
  const hits = tasks.filter(t => {
    if (params.product && !t.products.includes(params.product)) return false
    if (!params.status && t.status === "closed") return false
    if (!filters.every(([k]) => !params[k] || t[k] === params[k])) return false
    const text = [t.id,t.title,t.section,...t.products.flatMap(k => [k,index.get(k)?.name])].join(" ").toLowerCase()
    return terms.every(q => text.includes(q))
  })
  const page = pageOf(hits)
  const product = index.get(params.product)
  return `<div class="filter-grid">${filters.map(([key,label]) =>
    `<label>${label}<select data-task="${key}"><option value="">${key === "status" ? "All pending" : "All"}</option>
      ${[...new Set(tasks.map(t => t[key]))].sort().map(v =>
        `<option value="${h(v)}" ${v === params[key] ? "selected" : ""}>${h(Object.hasOwn(taskLabels,v) ? taskLabels[v] : v)}</option>`).join("")}
    </select></label>`).join("")}</div>
    ${params.product ? `<p>Product · ${h(product?.name || "Unknown product")} · <a href="${h(go({product:""}))}">Clear product</a></p>` : ""}
    <div class="toolbar"><h2 aria-live="polite">${hits.length} tasks</h2><a href="#research">Reset filters</a></div>
    ${slice(hits,page).map(t => `<article class="item task">
      <div class="tags"><a href="${h(link("research",{q:t.id,status:t.status === "closed" ? "closed" : ""}))}">${t.id}</a>
        <span>${h(t.priority)}</span><span>${taskLabels[t.kind]}</span><span>${taskLabels[t.status]}</span></div>
      <h3>${h(t.section)}</h3><p>${h(t.title)}</p>
      ${t.revisit ? `<small>Revisit from ${h(t.revisit)}</small>` : ""}
      <div class="links">${t.products.map(id => {
        const r = index.get(id)
        return `<a href="${h(link("resource/"+id,{...params,view:"backlog"}))}">${mark(r)}${h(r.name)} · Reviewed ${h(r.reviewed)}</a>`
      }).join("")}${ext(repo+"/blob/v"+db.version+"/TODO.md#L"+t.line,"Source task")}</div>
    </article>`).join("") || "<p>No tasks match. Try fewer filters.</p>"}${pager(hits.length,page)}`
}

function researchPage() {
  const b = db.backlog
  if (!b) return empty("Reload to get the research register")
  const a = db.audit
  const applicable = Object.values(a.byGroup).reduce((sum,r) => sum+r.applicable,0)
  const verified = a.states.Verified
  const latest = db.records.map(r => r.reviewed).sort().at(-1)
  const trend = b.trend.slice(-6)
  const max = Math.max(1,...trend.map(r => r.documented))
  return `<section class="wrap inner research">${back()}<h1>Research Dashboard</h1>
    <p>Register v${h(b.version)} · Latest product review ${h(latest)} · Editorial priorities describe work, not product risk.</p>
    <div class="research-stats">
      <div><strong>${b.pending}</strong>Pending tasks</div>
      <div><strong>${b.linkedProducts}</strong>Linked products</div>
      <div><strong>${(100*verified/applicable).toFixed(1)}%</strong>Verified fields</div>
      <a href="#research?status=recheck"><strong>${b.byStatus.recheck || 0}</strong>Due for recheck</a>
    </div>
    <p>${verified} of ${applicable} applicable fields have verified evidence. Missing metadata covers unknown values.
    Missing artwork indicates a topic symbol. Each product may appear in multiple groups.</p>
    <nav class="links" aria-label="Research gaps">${options(db.records,"researchGap").map(value =>
      `<a href="${h(link("catalog",{researchGap:value}))}">${h(value)} ${count(select(db.records,{researchGap:value}).length)}</a>`).join("")}</nav>
    <details class="panel trend"><summary>Documented fields over the last ${trend.length} releases</summary>
      <p>Counts include uncited values and grow when products are added.</p>
      ${trend.map(r => `<div><span>v${h(r.version)}</span><meter aria-label="Documented fields in ${h(r.version)}" value="${r.documented}" max="${max}"></meter><span>${r.documented} fields · ${r.resources} products</span></div>`).join("")}</details>
    <div class="links"><a href="#quality">Field evidence</a><a href="downloads/backlog.json" download>Download register</a>
      ${ext(repo+"/blob/v"+db.version+"/TODO.md","Editorial plan")}</div>
    ${input(params.q,"Search by task ID, question or product…")}
    <div id="results">${researchResults()}</div></section>`
}

function qualityPage() {
  const rows = [...db.records].sort((a,b) => a.reviewed.localeCompare(b.reviewed))
  if (!rows[0]?.quality) return empty("Reload to get the latest coverage data")
  const stale = rows.filter(r => Date.now() - Date.parse(r.reviewed) >= 180 * 86400000)
  const fields = {publisher:"Publisher", website:"Source", model:"Source model", engine:"Engine notes",
    variants:"Editions", channels:"Channels", storage:"Storage", license:"License"}
  return `<section class="wrap inner">${back()}<h1>Data Quality &amp; Freshness</h1><p><a href="#research">Research Dashboard</a></p>
    <p>${rows.length} resources · Latest editorial review ${h(rows.at(-1).reviewed)} · ${stale.length} reviewed at least 180 days ago</p>
    ${auditOverview(db.audit)}
    <h2>Artwork &amp; platform coverage</h2>
    <nav class="audit-states" aria-label="Artwork and badges">${["artwork","badge"].flatMap(key =>
      options(rows,key).map(value => `<a href="${h(link("catalog",{[key]:value}))}">${h(value)} ${count(select(rows,{[key]:value}).length)}</a>`)).join("")}</nav>
    <p>Project images include host application icons and project illustrations. Topic symbols also identify references.
    Badges can overlap. A missing badge means the evidence is incomplete or the field does not apply.
    <a href="downloads/icon-coverage.json">Download coverage by group</a></p>
    <h2>Coverage by group</h2>
    <p>Counts show documented fields out of applicable fields. They measure catalog coverage only.
    Unknown means the review was inconclusive. Not reviewed means no field review is recorded.
    Not applicable fields are excluded. A license note alone does not establish a license.</p>
    <p><a href="#catalog?coverage=Has+gaps">Browse gaps</a> · <a href="downloads/quality.json">Download totals</a> ·
    ${ext(repo+"/blob/main/DATA_DICTIONARY.md","Field rules")} · ${ext(repo+"/blob/main/CHANGELOG.md","Change history")} ·
    ${ext(repo+"/blob/main/reports/2026-12-29/source-recheck.md","Source recheck")}</p>
    ${db.changes?.length ? `<p><a href="#changes">Last catalog snapshot · ${h(db.changes[0].date)}</a> ·
      ${db.changes[0].before} → ${db.changes[0].after} records</p>` : ""}
    <p>${ext(repo+"/blob/main/reports/2026-12-29/destinations.md","29 December 2026 destination check")} ·
    Of 45 URLs, 28 redirected, 6 responded directly, 2 returned 404 and 9 were denied, limited or deferred.
    These automated results do not change editorial review dates.</p>
    <div class="table-wrap" tabindex="0" role="region" aria-label="Coverage by group"><table>
    <thead><tr><th scope="col">Group</th>${Object.values(fields).map(label => `<th scope="col">${label}</th>`).join("")}</tr></thead>
    <tbody>${Object.keys(db.groups).map(group => {
      const members = rows.filter(r => r.group === group)
      return `<tr><th scope="row"><a href="#catalog?group=${h(group)}">${h(groupLabel(group))}</a></th>${Object.keys(fields).map(key => {
        const values = members.map(r => r.quality[key]).filter(v => v !== "Not applicable")
        return `<td>${values.length ? values.filter(v => v === "Documented").length + "/" + values.length : "—"}</td>`
      }).join("")}</tr>`
    }).join("")}</tbody></table></div>
    <h2>Reviews by date</h2><ol>${rows.map((r,i) => `<li>${h(r.reviewed)}${i < stale.length ? " · Due" : ""} ·
    <a href="#resource/${h(r.id)}">${h(r.name)}</a> · ${coverage(r)}</li>`).join("")}</ol></section>`
}

function comparisonSets() {
  return workspace.comparisons
}

function comparisonTools(rows) {
  const sets = comparisonSets()
  return `<div class="compare-tools">
    ${rows.length ? `<div class="compare-switches">
      ${[["diff","Differences only"],["compact","Hide empty rows"]].map(([key,label]) =>
        `<label><input data-view="${key}" type="checkbox" ${params[key] === "1" ? "checked" : ""}> ${label}</label>`).join("")}
      <button class="box" data-act="print">Print / PDF</button></div>
      <form id="save-set"><input aria-label="Set name" required maxlength="60" placeholder="Name this comparison">
        <button class="box">Save set</button></form>` : ""}
    ${sets.length ? `<div class="saved-sets"><strong>Saved on this device</strong>
      ${sets.map((item,i) => `<span><a href="${h(item.url)}">${h(item.name)}</a>
        <button data-act="forget:${i}" aria-label="Delete set ${h(item.name)}">${icon("x")}</button></span>`).join("")}</div>` : ""}
    </div>`
}

function editionPicker(r) {
  const choices = editions(r)
  if (!choices.length) return ""
  const key = "edition-"+r.id
  return `<select data-view="${key}" aria-label="Edition for ${h(r.name)}">
    <option value="">All editions</option>${choices.map(v =>
    `<option value="${h(v.label)}" ${params[key] === v.label ? "selected" : ""}>${h(v.label)}</option>`).join("")}</select>`
}

function comparisonTable() {
  const table = $(".compare-view table")
  if (!table) return
  const rows = selection()
  let count = 0
  for (const tr of table.tBodies[0].rows) {
    const label = tr.cells[0].textContent
    const values = [...tr.cells].slice(1).map((td,i) => {
      const r = rows[i]
      const value = td.textContent.trim()
      if (td.dataset.empty === "true" || !value || ["Not verified","Not reviewed","No assessment recorded"].includes(value)) return null
      if (!td.querySelector("a")) {
        const variantField = (picked(r) && label === "Engine notes") || label === "Runtime"
        const field = variantField ? "variants" : comparisonKeys[label]
        const url = (label === "Publisher or origin" && r.details.countrySource) ||
          (label === "Lifecycle" && r.details.supportSource) ||
          (label === "License" && r.profileFacts?.["Repository license"]?.source) ||
          (field && r.fieldSources?.[field])
        const a = document.createElement("a")
        a.className = "cell-source"
        a.href = url || "resources/"+r.id+"/"
        a.textContent = url ? "Source" : "Catalog profile"
        td.append(a)
      }
      return label === "Sources" ? [...td.querySelectorAll("a")].map(a => a.href).join(" ") : value
    })
    const state = rowState(values,params)
    tr.hidden = state.hidden
    if (!state.hidden) count++
    if (state.different) {
      tr.classList.add("different")
      const tag = document.createElement("small")
      tag.textContent = "Different"
      tr.cells[0].append(tag)
    }
  }
  $("#comparison-summary").textContent = count ? count+" rows shown" : "No rows match. Clear the filters or add another product."
}

function downloadMatrix(format) {
  const rows = selection()
  const table = $(".compare-view table")
  const headers = ["Field",...rows.map(r => r.name+" ["+r.id+"]"+(picked(r) ? " · "+picked(r).label : ""))]
  const records = [...table.tBodies[0].rows].filter(tr => !tr.hidden).map(tr =>
    [...tr.cells].map(cell => [cell.innerText.trim(), ...[...cell.querySelectorAll("a")].map(a => a.href)].join("\n")))
  const a = document.createElement("a")
  const type = format === "csv" ? "text/csv" : "text/markdown"
  a.href = URL.createObjectURL(new Blob([matrixFile(headers,records,format)],{type:type+";charset=utf-8"}))
  a.download = "comparison-"+db.version+"."+format
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href),5000)
  $("details.export").open = false
}

const picked = r => editions(r).find(v => v.label === params["edition-"+r.id])

function comparePage() {
  const rows = selection()
  const fields = [
    ["Publisher", r => r.details.publisher], ["Description", r => r.details.summary],
    ...[...deviceFields, ...inAppFields, ...captureFields, ...extractionFields, ...httpFields].filter(([key]) => rows.some(r => r.details[key]))
      .map(([key,label]) => [label, r => r.details[key]]),
    ...(rows.some(r => r.automationConfigs) ? [["Execution · compatibility · interfaces", r =>
      r.automationConfigs?.map(c => [c.deployment,c.compatibility,c.interfaces.join(", ")].join(" · ")).join("\n")]] : []),
    ["Extension browsers", r => r.details.extensionHosts?.join(", ")],
    ["Editions", r => picked(r)?.label || r.details.variants?.map(v => [v.platforms.join(", "),v.engine || "Unknown engine",v.javascript || "Unknown runtime"].join(" · ")).join("\n")],
    ["Engine notes", r => picked(r) ? picked(r).engine || "Unknown engine" : r.engine],
    ["Runtime", r => picked(r) ? picked(r).runtime || "Unknown runtime" :
      [...new Set((r.details.variants || []).map(v => v.javascript).filter(Boolean))].join(", ")],
    ["Source model", r => r.details.model], ["Repository scope", r => r.details.repositoryScope],
    ["License", r => [r.license, r.details.licenseNote].filter(Boolean).join(" · ")],
    ["Release channels", r => r.details.channels?.join(", ")], ["Profile storage", r => r.details.storage?.join(", ")],
    ["Publisher or origin", r => r.details.country && [r.details.country,r.details.countryBasis,r.details.countryEntity].join(" · ")], ["Lifecycle", r => r.details.lifecycle?.join(", ")], ["Status", r => r.status], ["Reviewed", r => r.reviewed]
  ]
  return `<div class="wrap compare-view">${back()}<div class="toolbar"><h1>Compare resources</h1>
    <div class="tools">${rows.length ? `<button class="box" data-act="share">${icon("link")}Copy link</button>${exportMenu()}` : ""}</div></div>
    <p>Choose up to four records. See <a href="#quality">field coverage and missing values</a>.</p>
    ${comparisonTools(rows)}
    ${rows.length ? `<p class="compare-note">Edition choices narrow Editions, Engine notes and Runtime. Other rows cover the product. Links reopen the current catalog.</p>
    <p id="comparison-summary" role="status"></p>` : ""}
    ${!rows.length ? empty("Select Compare on a resource card") : `<div class="table-wrap" tabindex="0" role="region" aria-label="Comparison">
    <table><thead><tr><th scope="col">Field</th>${rows.map(r =>
      `<th scope="col">${mark(r)}<a href="${h(link("resource/"+r.id,params))}">${h(r.name)}</a>
      <button data-act="compare:${r.id}" aria-label="Remove ${h(r.name)}">${icon("x")}</button>${editionPicker(r)}<span class="print-edition">${h(picked(r)?.label || "")}</span></th>`).join("")}</tr></thead>
    <tbody>${fields.map(([key,value]) => `<tr><th scope="row">${key}</th>${rows.map(r => {
      const text = value(r)
      return `<td data-empty="${!text}">${h(text || r.quality?.[comparisonKeys[key]] || "Not reviewed")}</td>`
    }).join("")}</tr>`).join("")}
      ${rows.some(r => r.extensionPackages || r.automationConfigs) ? '<tr><th scope="row">Repository</th>' +
        rows.map(r => "<td>" + (r.github ? ext(r.github,"GitHub") : "Not verified") + "</td>").join("") + "</tr>" +
        ["Chrome","Firefox"].filter(host => rows.some(r => r.extensionPackages?.[host])).map(host => {
          const entries = rows.map(r => r.extensionPackages?.[host])
          return '<tr><th scope="row">' + host + " package</th>" + entries.map(e =>
            "<td>" + packageCell(e) + "</td>").join("") + "</tr>" + packageTable(entries)
        }).join("") : ""}
      ${rows.some(r => r.access?.length) ? `<tr><th scope="row">Pricing &amp; access</th>${rows.map(r =>
        `<td>${r.access?.length ? r.access.map(p => `<p>${h(planSummary(p))} · ${h(p.scope)} · ${ext(p.source,p.reviewed)}</p>`).join("") : "Not reviewed"}</td>`).join("")}</tr>` : ""}
      ${rows.some(r => r.details.advisory) ? `<tr><th scope="row">Advisory</th>${rows.map(r =>
        `<td>${advisory(r) || "No assessment recorded"}</td>`).join("")}</tr>` : ""}
      <tr><th scope="row">Sources</th>${rows.map(r => `<td>${r.details.homepage ? ext(r.details.homepage,"Website") : ""} ${ext(r.website,"Primary source")} ${ext(r.guide,"Guide")}
        ${r.github && r.github !== r.website ? ext(r.github,"Repository") : ""} ${r.details.releases && r.details.releases !== r.website ? ext(r.details.releases,"Releases") : ""}</td>`).join("")}</tr>
    </tbody></table></div>`}</div>`
}

function setup() {
  document.addEventListener("submit", async e => {
    if (e.target.id === "save-set") {
      e.preventDefault()
      const input = e.target.querySelector("input")
      const name = input.value.trim()
      if (!name) return notify("Enter a name")
      const sets = comparisonSets()
      if (sets.some(s => s.name === name)) return notify("Choose another name")
      const url = permalink(selection(),params)
      if (!await updateWorkspace(d=>d.comparisons.push({name,url}))) return
      render()
      if (comparisonSets().some(s => s.name === name)) notify("Comparison saved on this device")
      return
    }
    if (e.target.id === "dna-filters") {
      e.preventDefault()
      location.hash = go({...Object.fromEntries(new FormData(e.target)),browser:""})
      return
    }
    if (e.target.id !== "facets") return
    e.preventDefault()
    $("#filters").close()
    updateQuery(Object.fromEntries(new FormData(e.target)))
    $('[data-act="filter"]').focus()
  })
  window.addEventListener("hashchange", () => {
    render()
    $("#main").focus({preventScroll:true})
    if (params.view === "world" && params.place && $(".world h3")) $(".world h3").scrollIntoView()
    else if (params.page) $("#results")?.scrollIntoView()
    else window.scrollTo(0, 0)
  })
  document.addEventListener("input", e => {
    if (e.target.id === "query") {
      // A reset link can change the hash before its render event arrives.
      if (["library","research"].includes(route) && location.hash.startsWith("#"+route)) {
        params = Object.fromEntries(new URLSearchParams(location.hash.split("?")[1]))
      }
      updateQuery({q:e.target.value})
    }
  })
  document.addEventListener("change", e => {
    if (route === "compare" && e.target.dataset.view) {
      const key = e.target.dataset.view
      const value = e.target.type === "checkbox" ? (e.target.checked ? "1" : "") : e.target.value
      const wrap = $(".compare-view .table-wrap")
      const left = wrap.scrollLeft
      history.replaceState(null,"",go({[key]:value}))
      render()
      $(".compare-view .table-wrap").scrollLeft = left
      $(`[data-view="${CSS.escape(key)}"]`)?.focus({preventScroll:true})
      return
    }
    if (e.target.dataset.family) {
      const key = e.target.dataset.family
      history.replaceState(null,"",go({view:"family", [key]:e.target.value, period:"",node:""}))
      render()
      $(`[data-family="${key}"]`).focus({preventScroll:true})
      return
    }
    if (e.target.dataset.world) {
      const key = e.target.dataset.world
      history.replaceState(null,"",go({[key]:e.target.value,place:""}))
      render()
      $(`[data-world="${key}"]`).focus({preventScroll:true})
      return
    }
    if (e.target.dataset.snapshot) {
      const form = e.target.closest(".snapshot-picker")
      location.hash = link("database",Object.fromEntries([...form.querySelectorAll("select")].map(s => [s.dataset.snapshot,s.value])))
    }
    if (e.target.dataset.task) location.hash = go({[e.target.dataset.task]:e.target.value})
    if (e.target.dataset.paper) location.hash = go({[e.target.dataset.paper]:e.target.value})
    if (e.target.id === "group") location.hash = go({group:e.target.value})
    if (e.target.dataset.eventFilter) {
      // A preceding reset may have changed the URL before hashchange renders it.
      const current = new URLSearchParams(location.hash.split("?")[1])
      current.delete("page")
      if (current.get("tab") === "calendar") current.delete("day")
      const key = e.target.dataset.eventFilter
      if (e.target.value) current.set(key, e.target.value)
      else current.delete(key)
      location.hash = "ecosystem?" + current
    }
    if (e.target.id === "timeline-year") location.hash = go({year:e.target.value, decade:""})
    if (e.target.id === "dna-browser") location.hash = go({browser:e.target.value})
    if (e.target.id === "node") location.hash = go({node:e.target.value})
    if (e.target.id === "sort") {
      updateQuery({sort:e.target.value})
      $("#sort").focus()
    }
  })
  document.addEventListener("keydown", e => {
    if ($("dialog[open]")) return
    if (e.key === "Escape" && $("#nav.open")) {
      $("#nav").classList.remove("open")
      $(".mobile-nav").setAttribute("aria-expanded","false")
      $(".mobile-nav").focus()
    }
    if (e.key === "/" && !e.ctrlKey && !e.altKey && !e.metaKey && !e.target.closest("input,select,textarea")) {
      e.preventDefault()
      if (!$("#query")) { history.pushState(null, "", "#catalog"); render() }
      $("#query").focus()
    }
  })
  document.addEventListener("click", async e => {
    if (e.target.closest(".skip")) {
      e.preventDefault()
      $("#main").focus()
      return
    }
    const button = e.target.closest("[data-act]")
    if (!button) return
    const [act, id] = button.dataset.act.split(":")
    if (act === "menu") {
      const shown = $("#nav").classList.toggle("open")
      button.setAttribute("aria-expanded", String(shown))
      if (shown) $("#nav a").focus()
    }
    if (act === "theme") {
      dark = !dark
      document.documentElement.dataset.theme = dark ? "dark" : "light"
      persist("dark",dark)
      header()
      $('[data-act="theme"]').focus({preventScroll:true})
    }
    if (act === "filter") $("#filters").showModal()
    if (act === "close") $("#filters").close()
    if (act === "reset") for (const name of filterKeys) $("#facets").elements[name].value = ""
    if (act === "clear") updateQuery(Object.fromEntries(filterKeys.map(k => [k,""])))
    if (act === "csv" || act === "json") exportRows(act)
    if (act === "matrix") downloadMatrix(id)
    if (act === "print") window.print()
    if (act === "forget") {
      const name = comparisonSets()[id].name
      if (!await updateWorkspace(d=>{d.comparisons=d.comparisons.filter(c=>c.name!==name)})) return
      render()
    }
    if (act === "compare") {
      const ids = new Set(chosen())
      if (ids.has(id)) {
        ids.delete(id)
        delete params["edition-"+id]
      }
      else if (ids.size < 4) ids.add(id)
      else return notify("Select up to four resources")
      history.replaceState(null, "", link(route,{...params, ids:[...ids].join(",")}))
      render()
      $(`[data-act="compare:${id}"]`)?.focus({preventScroll:true})
    }
    if (act === "save") {
      const remove = saved.has(id)
      if (!await updateWorkspace(d=>{
        d.favorites = remove ? d.favorites.filter(i=>i!==id) : [...new Set([...d.favorites,id])]
      })) return
      render()
      const focusTarget = $(`[data-act="save:${id}"]`) || $("#main")
      focusTarget.focus({preventScroll:true})
      notify(!store ? "Temporary change. Storage unavailable." : saved.has(id) ? "Saved on this device" : "Removed from saved")
    }
    if (act === "share") {
      try { await navigator.clipboard.writeText(route === "compare" ?
        new URL(permalink(selection(),params),document.baseURI).href : location.href); notify("Link copied") }
      catch { notify("Copy the URL from your address bar") }
    }
    if (["grid","list"].includes(act)) {
      updateQuery({view:act})
      $(`[data-act="${act}"]`).focus({preventScroll:true})
    }
  })
}

async function load(url) {
  const response = await fetch(url, {cache:"no-cache"})
  if (!response.ok) throw Error("Cannot load " + url)
  return response.json()
}

async function start() {
  ;[db, sections, connections] = await Promise.all([load("downloads/catalog.json"),load("sections.json"),load("ecosystem.json")])
  index = new Map(db.records.map(r => [r.id, r]))
  const seed = legacy(read("saved",[]),read("comparisons",[]))
  try {
    store = await openWorkspace(seed)
    applyWorkspace(await transaction(store))
    try {
      localStorage.removeItem(key+"saved")
      localStorage.removeItem(key+"comparisons")
    } catch { /* Browser blocks legacy storage. */ }
  } catch {
    store = null
    applyWorkspace(seed)
  }
  bindWorkspace({get:()=>workspace,update:updateWorkspace,render,state:privateView,notify,catalog:()=>params})
  setup()
  render()
  offlineNotice(db.version)
  for (const event of ["online","offline"]) window.addEventListener(event,()=>offlineNotice(db.version))
}

start().catch(error => {
  console.error(error)
  $("#main").innerHTML = '<div class="empty">Catalog unavailable. <a href="guide/">Read the guide</a> or reload this page.</div>'
})
