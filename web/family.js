import {escapeHtml as h,link} from "./catalog.js"

export function filterTree(tree,p) {
  const common = row => (!p.line || row.families.includes(p.line)) &&
    (!p.relation || (row.category || row.kind) === p.relation)
  const all = tree.events.filter(e=>common(e) && (!p.focus || e.products.includes(p.focus)))
  const events = all.filter(e=>!p.period || e.date.startsWith(p.period))
  const edges = tree.edges.filter(e=>common(e) && (!p.focus || [e.parent,e.child].includes(p.focus)))
  return {all,events,edges}
}

export function familyTree(db,data,params) {
  const tree = data.tree
  const records = new Map(db.records.map(r=>[r.id,r]))
  const ids = new Set([...tree.edges.flatMap(e=>[e.parent,e.child]),...tree.events.flatMap(e=>e.products)])
  const p = {
    line:Object.hasOwn(tree.families,params.line) ? params.line : "",
    relation:Object.hasOwn(tree.kinds,params.relation) ? params.relation : "",
    focus:ids.has(params.focus) ? params.focus : "",
    period:/^\d{3,4}$/.test(params.period) ? params.period : "",
    layout:params.layout==="text" ? "text" : ""
  }
  const href = patch => h(link("ecosystem",{view:"family",...p,...patch}))
  const {all,events,edges} = filterTree(tree,p)
  const options = (key,label,first,values) => `<label>${label}<select data-family="${key}">
    <option value="">${first}</option>${Object.entries(values).map(([value,name])=>
      `<option value="${h(value)}" ${value===p[key]?"selected":""}>${h(name)}</option>`).join("")}</select></label>`
  const products = Object.fromEntries([...ids].map(id=>[id,records.get(id).name]).sort((a,b)=>a[1].localeCompare(b[1])))
  const product = id=>{
    const r=records.get(id)
    const mark = !p.layout && r.icon.src ? `<img loading="lazy" width="28" height="28" alt="" class="plate-${r.icon.plate}" src="${h(r.icon.src)}">` : ""
    return `<a class="ft-product" href="#resource/${id}">${mark}${h(r.name)}</a>`
  }
  const cite = e=>`<small><a href="${h(e.source)}">Source</a> · Reviewed ${h(e.reviewed)}</small>`
  const zoom = (rows,n) => {
    const groups = new Map()
    for (const e of rows) {
      const key=e.date.slice(0,n)
      groups.set(key,(groups.get(key)||0)+1)
    }
    return [...groups].map(([key,count])=>
      `<a href="${href({period:key})}" aria-current="${p.period.startsWith(key)}">${key}${n===3?"0s":""} <b>${count}</b></a>`).join("")
  }
  const grouped = new Map()
  for (const edge of edges) {
    if (!grouped.has(edge.parent)) grouped.set(edge.parent,[])
    grouped.get(edge.parent).push(edge)
  }
  const branch = ([id,children])=>`<article><h4>${product(id)}</h4><ul>
    ${children.map(e=>`<li><span class="ft-kind">${tree.kinds[e.kind]}</span> ${product(e.child)}
      <div>${h(e.scope)}</div>${cite(e)}
      ${tree.edges.some(x=>x.parent===e.child) ? ` · <a href="${href({focus:e.child,line:"",relation:"",period:""})}">Follow branch</a>` : ""}</li>`).join("")}</ul></article>`
  const decade = p.period.slice(0,3)
  return `<section class="ft ${p.layout?"ft-text":""}" aria-label="Browser family explorer">
    <p>Trace shared code, engines and ownership separately. Follow a branch to see its direct connections.</p>
    <div class="ft-filters">
      ${options("line","Family","All families",tree.families)}
      ${options("relation","Relationship","All relationships",tree.kinds)}
      ${options("focus","Product or engine","All products",products)}
    </div>
    <div class="links">
      <a href="${href({layout:p.layout?"":"text"})}">${p.layout?"Show tree":"Text view"}</a>
      <a href="#ecosystem?view=family">Reset tree</a>
      <a href="${h(link("ecosystem",{view:"dna",browser:p.focus}))}">Explore DNA</a>
      <a download href="downloads/family-tree.json">Download JSON</a>
    </div>
    <h3>Chronology · ${events.length} events</h3>
    <div class="ft-time" aria-label="Decades"><a aria-current="${!p.period}" href="${href({period:""})}">All years</a>${zoom(all,3)}</div>
    ${decade ? `<div class="ft-time" aria-label="Years">${zoom(all.filter(e=>e.date.startsWith(decade)),4)}</div>` : ""}
    <details class="ft-dates" ${p.period || p.layout || events.length<=5 ? "open" : ""}>
    <summary>Show dated milestones and sources</summary><ol class="ft-events">${events.map(e=>`<li><time datetime="${e.date}">${e.date}</time><div>
      <span class="ft-kind">${tree.kinds[e.category]}</span> <strong>${h(e.kind)}</strong>
      <div>${e.products.map(product).join(" · ")}</div>
      ${h(e.note)}<br>${cite(e)}
      ${e.company ? ` · <a href="#ecosystem?view=ownership&amp;company=${e.company}">Company record</a>` : ""}
      </div></li>`).join("")}</ol>
    ${events.length?"":"<p>No dated events match these filters.</p>"}
    </details>
    <h3>Documented connections · ${edges.length}</h3>
    <p>Time zoom applies to events only. A review date does not establish when a relationship began.</p>
    ${edges.length ? p.layout ? `<ol>${edges.map(e=>`<li>${product(e.parent)} · ${tree.kinds[e.kind]} · ${product(e.child)}
      <div>${h(e.scope)}</div>${cite(e)}</li>`).join("")}</ol>` :
      `<div class="ft-branches">${[...grouped].map(branch).join("")}</div>` :
      "<p>No direct connections match these filters.</p>"}
    </section>`
}
