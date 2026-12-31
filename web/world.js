import {escapeHtml as h, link} from "./catalog.js"

const engines = r => [...new Set((r.details.variants || []).map(v=>v.engine).filter(Boolean))]
const historical = r => r.details.lifecycle?.includes("Historical")
const distinct = rows => new Set(rows.map(e=>e.product)).size
const ranks = map => [...map].sort(([a,x],[b,y])=>y-x || a.localeCompare(b))

export function distribution(records, items, params) {
  const index = new Map(records.map(r=>[r.id,r]))
  const matches = items.filter(e=>{
    const r = index.get(e.product)
    return r && (!params.basis || params.basis === e.basis) &&
      (!params.kind || params.kind === r.group) &&
      (!params.motor || engines(r).includes(params.motor)) &&
      (!params.past || historical(r))
  })
  const countries = new Map()
  for (const code of new Set(matches.map(e=>e.country)))
    countries.set(code,distinct(matches.filter(e=>e.country===code)))
  const products = new Map(), counts = new Map()
  for (const e of matches) {
    if (params.place && e.country !== params.place) continue
    if (!products.has(e.product)) {
      const r = index.get(e.product)
      products.set(e.product,{r,evidence:[]})
      for (const engine of engines(r)) counts.set(engine,(counts.get(engine)||0)+1)
    }
    products.get(e.product).evidence.push(e)
  }
  return {countries,products,counts,total:distinct(matches)}
}

export function worldMap(db,data,params) {
  const {geo,names,items} = data.world
  const p = Object.fromEntries(["basis","kind","motor","place","past","zoom"].filter(k=>params[k]).map(k=>[k,params[k]]))
  if (!Object.hasOwn(names,p.place)) delete p.place
  const url = patch => h(link("ecosystem",{view:"world",...p,...patch}))
  const {countries,products,counts,total} = distribution(db.records,items,p)
  const active = p.place
  const europe = p.zoom === "europe"
  const options = (key,label,first,values) => `<label>${label}<select data-world="${key}">
    <option value="">${first}</option>${values.map(([value,text])=>
      `<option value="${h(value)}" ${p[key]===value?"selected":""}>${h(text)}</option>`).join("")}</select></label>`
  const sorted = values => [...new Set(values)].sort().map(v=>[v,v])
  const controls = [
    options("basis","Evidence","All evidence",sorted(items.map(e=>e.basis))),
    options("kind","Resource type","All resources",Object.entries(db.groups)),
    options("motor","Edition engine","All engines",sorted(db.records.filter(r=>items.some(i=>i.product===r.id)).flatMap(engines))),
    options("past","History","All periods",[["1","Historical only"]])
  ].join("")
  const shapes = Object.entries(geo.countries).map(([code,{path,point:[x,y]}])=>{
    const n = countries.get(code)
    if (!n) return `<path d="${path}"/>`
    const title = names[code]+" · "+n
    const radius = europe ? 3 : 5
    return `<a href="${url({place:code})}" aria-label="${h(title)}" aria-current="${active===code}">
      <title>${h(title)}</title><path d="${path}" class="density-${n>=10?3:n>=3?2:1}"/>
      <circle cx="${x}" cy="${y}" r="${radius}"/></a>`
  }).join("")
  const anchored = [...products.values()].sort((a,b)=>a.r.name.localeCompare(b.r.name))
  const company = e => e.company ?
    `<a href="#ecosystem?view=ownership&amp;company=${e.company}">${h(e.entity)}</a>` : h(e.entity)
  const evidence = e => `<li><b>${h(names[e.country])} · ${h(e.basis)}</b><br>${company(e)}
    · <a href="${h(e.source)}">Source</a>${e.relation ? ` · <a href="${h(e.relation)}">Relationship</a>` : ""}
    · Reviewed ${h(e.reviewed)}</li>`
  const cards = anchored.map(({r,evidence:refs})=>{
    const links = Object.entries(data.organizations.entities).filter(([,org])=>Object.hasOwn(org.products,r.id))
    return `<article><h4>${r.icon.src ? `<img class="mark plate-${r.icon.plate}" alt="" loading="lazy" src="${h(r.icon.src)}">` : ""}
      <a href="#resource/${r.id}">${h(r.name)}</a></h4>
      <small>${historical(r) ? "Historical · " : ""}${h(db.groups[r.group])}</small>
      ${engines(r).length ? `<div>Engines · ${h(engines(r).join(", "))}</div>` : ""}
      <ul>${refs.map(evidence).join("")}</ul>
      ${links.map(([id,org])=>`<a href="#ecosystem?view=ownership&amp;company=${id}">${h(org.name)}</a>`).join(" · ")}
      ${r.details.advisory ? `<p class="advisory">${h(r.details.advisory)}</p>` : ""}
      </article>`
  }).join("")
  return `<section class="world">
    <p>Explore documented links between products and countries. A company address does not establish project origin. Counts describe catalog coverage, not market share.</p>
    <div class="world-filters">${controls}</div>
    <div class="world-head"><strong>${total} resources · ${countries.size} countries</strong>
      <a href="${url({zoom:europe?"":"europe"})}">${europe?"Show world":"Zoom to Europe"}</a>
      <a href="#ecosystem?view=world">Reset map</a></div>
    <svg viewBox="${europe?"460 55 225 122":"0 0 1080 458"}" role="group" aria-label="Country map">
      <g fill-rule="evenodd"><path d="${geo.land}"/>${shapes}</g></svg>
    <div class="world-scale"><span>No matching records</span><span>1–2</span><span>3–9</span><span>10+</span><span>Selected</span></div>
    <div class="world-countries" aria-label="Countries">${ranks(countries).map(([code,n])=>
      `<a href="${url({place:code})}" aria-current="${active===code}"><img width="20" height="15" alt="" src="assets/flags/${code}.svg">${h(names[code])} <b>${n}</b></a>`).join("")}</div>
    <h3>${active?h(names[active]):"All countries"} · ${products.size} resources</h3>
    ${active?`<a href="${url({place:""})}">All countries</a>`:""}
    <h4>Engine distribution</h4>
    <small>One count per product and documented engine. Editions may use different engines. Missing engines are excluded.</small>
    <div class="world-countries">${ranks(counts).map(([name,n])=>
      `<a href="${url({motor:p.motor===name?"":name})}" aria-current="${p.motor===name}">${h(name)} <b>${n}</b></a>`).join("")||"No documented engines in this selection."}</div>
    <p><a href="downloads/world-map.json" download>Country evidence (JSON)</a> · Geography from
      <a href="https://www.naturalearthdata.com/">Natural Earth</a>. Boundaries follow the source. Unverified locations are omitted.</p>
    <div class="world-cards">${cards || "<p>No matching records. Try another filter or reset the map.</p>"}</div>
    </section>`
}
