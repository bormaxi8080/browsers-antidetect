import {escapeHtml as h, select} from "./catalog.js"
import {filters, maxBytes, validate} from "./workspace.js"

export function workspaceView({data,index,mark,save,available,editor,query,group}) {
  const entries = new Map(data.entries.map(item => [item.id,item]))
  const ids = [...new Set([...data.favorites,...entries.keys()])]
  const options = new Set(["Favorites","To read","Reading","Finished","Unavailable"])
  for (const item of data.entries) {
    item.tags.forEach(t => options.add("Tag · "+t))
    item.collections.forEach(c => options.add("Collection · "+c))
  }
  const names = ids.filter(id => {
    const item = entries.get(id)
    return !group || (group === "Favorites" && data.favorites.includes(id)) ||
      (group === "Unavailable" && !index.has(id)) || item?.reading === group ||
      item?.tags.some(t => "Tag · "+t === group) || item?.collections.some(c => "Collection · "+c === group)
  })
  const list = id => {
    const r = index.get(id), item = entries.get(id)
    return `<article class="ws-item"><div>${r ? mark(r) : ""}
      <strong>${r ? `<a href="#resource/${id}">${h(r.name)}</a>` : h(id)+" · Unavailable"}</strong>
      <button class="box" data-ws="edit" data-id="${id}">Edit</button>${r ? save(r) : ""}</div>
      ${item ? `<small>${[item.reading,...item.collections,...item.tags.map(t => "#"+t)].filter(Boolean).map(h).join(" · ")}</small>
        <p>${h(item.note)}</p>` : ""}</article>`
  }
  const item = entries.get(editor)
  const name = id => index.get(id)?.name || id+" (unavailable)"
  const compare = c => {
    const members = new URLSearchParams(c.url.slice(9)).get("ids").split(",")
    const label = h(members.map(name).join(" / "))
    return members.every(id => index.has(id)) ? `<a href="${h(c.url)}">${label}</a>` : label
  }
  const results = query ? select([...index.values()],query,new Set(data.favorites)) : []
  return `<div class="wrap inner workspace">${available ? "" : '<p role="alert">IndexedDB is unavailable. Changes last only until reload. Export a backup before leaving.</p>'}
    <a href="#catalog">← Catalog</a><h1>Personal workspace</h1>
    <p>Private to this browser profile. No account or sync. Export before clearing site data.</p>
    <form id="ws-edit" autocomplete="off">
      <h2>${editor ? "Edit "+h(name(editor)) : "Organize a resource"}</h2>
      <label>Resource<select name="resource" required><option value="">Choose a resource</option>
      ${[...new Set([...index.keys(),...ids])].sort((a,b) => name(a).localeCompare(name(b))).map(id =>
        `<option value="${id}" ${id === editor ? "selected" : ""}>${h(name(id))}</option>`).join("")}</select></label>
      ${editor ? `<label>Private notes<textarea maxlength="10000" name="note" spellcheck="false">${h(item?.note || "")}</textarea></label>
        <div class="ws-grid"><label>Tags, comma separated<input name="tags" value="${h(item?.tags.join(", ") || "")}"></label>
        <label>Collections, comma separated<input name="collections" value="${h(item?.collections.join(", ") || "")}"></label>
        <label>Reading list<select name="reading" aria-label="Reading list"><option value="">None</option>
          ${["To read","Reading","Finished"].map(s => `<option ${item?.reading === s ? "selected" : ""}>${s}</option>`).join("")}</select></label></div>
        <button class="box primary">Save details</button>
        ${ids.includes(editor) ? '<button type="button" class="box" data-ws="remove">Remove from workspace</button>' : ""}` : ""}
    </form>
    <h2>My resources (${names.length})</h2>
    <label>Show<select id="ws-group"><option value="">All resources</option>${[...options].sort().map(s =>
      `<option ${group === s ? "selected" : ""}>${h(s)}</option>`).join("")}</select></label>
    ${names.map(list).join("") || "<p>No matching resources.</p>"}
    <h2>Private searches</h2>
    <form id="ws-search" autocomplete="off"><label>Search the catalog locally<input name="term" maxlength="180" required spellcheck="false"></label>
      <button class="box">Search privately</button></form>
    ${query ? `<strong>${results.length} matches · ${h(Object.values(query).join(" · "))}</strong>
      <button class="box" data-ws="store-query">Save query</button>
      <div class="ws-results">${results.map(r => `<p><a href="#resource/${r.id}">${h(r.name)}</a></p>`).join("")}</div>` : ""}
    <h3>Saved queries</h3>
    ${data.queries.map((q,i)=>`<p><button data-ws="run" data-id="${i}">${h(q.name)}</button>
      <button class="box" data-ws="delete-query" data-id="${i}">Delete query</button></p>`).join("") || "No saved queries."}
    <h2>Saved comparisons</h2>
    ${data.comparisons.map(c=>`<p>${h(c.name)} · ${compare(c)}</p>`).join("")}
    <a href="#compare">Manage comparison sets</a>
    <h2>Comparison history</h2>
    ${data.history.length ? '<button class="box" data-ws="clear-history">Clear history</button>' : "Compare two or more resources to start a history."}
    ${data.history.map(c=>`<p>${compare(c)} · ${h(new Date(c.at).toLocaleString())}</p>`).join("")}
    <h2>Backup and recovery</h2>
    <p>JSON backups include private notes in plain text. Import replaces the workspace. Restore swaps it with the previous import snapshot.</p>
    <button class="box" data-ws="export">Export backup</button>
    <button class="box" data-ws="restore">Restore previous workspace</button>
    <label>Import JSON backup<input type="file" id="ws-file" accept=".json,application/json"></label>
    </div>`
}

export function bindWorkspace({get,update,render,state,notify,catalog}) {
  function refresh(selector) {
    render()
    document.querySelector(selector)?.scrollIntoView({block:"nearest"})
  }
  async function saveQuery(query) {
    const name = prompt("Name this saved query")?.trim()
    if (!name) return
    if (await update(d=>d.queries.push({name,filters:Object.fromEntries(filters.filter(k => query[k]).map(k => [k,query[k]]))}))) {
      render()
      notify("Saved query")
    }
  }
  document.addEventListener("submit", async e => {
    if (e.target.id === "ws-search") {
      e.preventDefault()
      const q = e.target.elements.term.value.trim()
      if (q) {state.query = {q}; refresh("#ws-search")}
    }
    if (e.target.id !== "ws-edit") return
    e.preventDefault()
    const form = new FormData(e.target)
    const id = form.get("resource")
    if (!id || !state.editor) return
    const list = key => form.get(key).split(",").map(t => t.trim()).filter(Boolean)
    const entry = {id,note:form.get("note"),reading:form.get("reading"),tags:list("tags"),collections:list("collections")}
    if (await update(d=>{d.entries = [...d.entries.filter(e=>e.id!==id),entry]})) {
      state.editor = state.group = ""
      refresh("#ws-edit")
      notify("Details saved")
    }
  })
  document.addEventListener("change", async e => {
    const field = e.target
    if (field.form?.id === "ws-edit" && field.name === "resource") {
      state.editor = field.value
      refresh("#ws-edit")
    }
    if (field.id === "ws-group") {state.group = field.value; refresh("#ws-group")}
    if (field.id !== "ws-file" || !field.files[0]) return
    const file = field.files[0]
    field.value = ""
    try {
      if (file.size > maxBytes) throw Error()
      const value = validate(JSON.parse(await file.text()))
      if (confirm("Replace this workspace with the validated backup?") &&
          await update(d=>Object.assign(d,value),"import")) {
        reset()
        notify("Backup imported")
      }
    } catch {notify("Invalid backup or file over 5 MiB. Nothing changed.")}
  })
  function reset() {
    Object.assign(state,{editor:"",group:"",query:null})
    render()
  }
  document.addEventListener("click", async e => {
    const button = e.target.closest("[data-ws]")
    if (!button) return
    const {ws,id} = button.dataset
    if (ws === "edit") {
      state.editor = id
      if (location.hash !== "#workspace") location.hash = "workspace"
      else refresh("#ws-edit")
    }
    if (ws === "remove" && confirm("Remove details and favorite for this resource?")) {
      const key = state.editor
      if (await update(d=>{
        d.entries = d.entries.filter(e=>e.id!==key)
        d.favorites = d.favorites.filter(i=>i!==key)
      })) reset()
    }
    if (ws === "run") {state.query = get().queries[id].filters; refresh("#ws-search")}
    if (ws === "store-query") await saveQuery(state.query)
    if (ws === "catalog-query") await saveQuery(catalog())
    if (ws === "delete-query" && await update(d=>d.queries.splice(Number(id),1))) refresh("#ws-search")
    if (ws === "clear-history" && await update(d=>{d.history=[]})) render()
    if (ws === "restore" && confirm("Swap this workspace with the pre-import snapshot?") &&
        await update(()=>{},"restore")) reset()
    if (ws === "export") {
      const a = document.createElement("a")
      a.download = "browser-workspace.json"
      a.href = URL.createObjectURL(new Blob([JSON.stringify(get())],{type:"application/json"}))
      a.click()
      setTimeout(()=>URL.revokeObjectURL(a.href),5000)
    }
  })
}
