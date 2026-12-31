import {facets} from "./catalog.js"

export const blank = () => ({schema:1, favorites:[], entries:[], queries:[], comparisons:[], history:[]})
export const filters = ["q","group","sort","since","saved","evidence",...Object.keys(facets)]
export const maxBytes = 5 * 1024 * 1024

function check(ok) {
  if (!ok) throw Error("Invalid or conflicting workspace data")
}
function shape(obj, keys) {
  check(obj && typeof obj === "object" && !Array.isArray(obj))
  check(Object.keys(obj).length === keys.length && keys.every(k => Object.hasOwn(obj,k)))
}
function text(s, size = 80) {
  check(typeof s === "string" && s.length <= size && s.trim().length)
  return s.trim()
}
function id(s) {
  check(typeof s === "string" && /^[a-z0-9][a-z0-9-]{0,159}$/.test(s))
  return s
}
function unique(values, key, normalize) {
  check(Array.isArray(values))
  const map = new Map()
  for (const raw of values) {
    const value = normalize(raw)
    const name = key ? value[key] : value
    check(!map.has(name) || JSON.stringify(map.get(name)) === JSON.stringify(value))
    map.set(name,value)
  }
  return [...map.values()]
}
function url(s) {
  check(text(s,3000).startsWith("#compare?ids=") && !/[\s#]/.test(s.slice(1)))
  const p = new URLSearchParams(s.slice(9))
  const ids = p.get("ids").split(",").map(id)
  check(ids.length <= 4 && new Set(ids).size === ids.length)
  for (const [k,v] of p) {
    check(p.getAll(k).length === 1 && (k === "ids" || (["compact","diff"].includes(k) && v === "1") ||
      (ids.some(i => k === "edition-"+i) && text(v,500))))
  }
  return s
}

export function validate(raw) {
  shape(raw,Object.keys(blank()))
  check(raw.schema === 1)
  const out = blank()
  out.favorites = unique(raw.favorites,null,id)
  out.entries = unique(raw.entries,"id",e => {
    shape(e,["id","note","tags","collections","reading"])
    check(typeof e.note === "string" && e.note.length <= 10000)
    check(["","To read","Reading","Finished"].includes(e.reading))
    const list = a => unique(a,null,s => {
      check(typeof s === "string" && !/[,\r\n]/.test(s))
      return text(s)
    })
    return {id:id(e.id),note:e.note,tags:list(e.tags),collections:list(e.collections),reading:e.reading}
  })
  out.queries = unique(raw.queries,"name",q => {
    shape(q,["name","filters"])
    check(q.filters && typeof q.filters === "object" && !Array.isArray(q.filters))
    const pairs = Object.entries(q.filters)
    check(pairs.length && pairs.every(([k,v]) => filters.includes(k) && text(v,500)))
    return {name:text(q.name),filters:Object.fromEntries(pairs.sort())}
  })
  out.comparisons = unique(raw.comparisons,"name",c => {
    shape(c,["name","url"])
    return {name:text(c.name),url:url(c.url)}
  })
  out.history = unique(raw.history,"url",c => {
    shape(c,["at","url"])
    check(Number.isSafeInteger(c.at) && c.at >= 0 && c.at < 8640000000000000)
    return {url:url(c.url),at:c.at}
  })
  check(out.history.length <= 50 && new Blob([JSON.stringify(out)]).size <= maxBytes)
  return out
}

export function legacy(favorites, comparisons) {
  const out = blank()
  if (Array.isArray(favorites)) for (const item of favorites) {
    try { out.favorites.push(id(item)) } catch { /* Ignore malformed legacy IDs. */ }
  }
  if (Array.isArray(comparisons)) for (const item of comparisons) {
    try {
      const entry = validate({...blank(),comparisons:[item]}).comparisons[0]
      if (!out.comparisons.some(c => c.name === entry.name)) out.comparisons.push(entry)
    } catch { /* Never follow arbitrary legacy links. */ }
  }
  return validate(out)
}

export function openWorkspace(seed) {
  return new Promise((resolve,reject) => {
    const request = indexedDB.open("osintech.workspace",1)
    request.onupgradeneeded = () => request.result.createObjectStore("workspace").put(seed,"current")
    request.onerror = request.onblocked = () => reject(Error("Local storage unavailable"))
    request.onsuccess = () => {
      const db = request.result
      db.onversionchange = () => db.close()
      resolve(db)
    }
  })
}

// Apply edits to the latest committed state, even when another tab wrote first.
export function transaction(db, edit, mode = "edit") {
  return new Promise((resolve,reject) => {
    const tx = db.transaction("workspace",edit ? "readwrite" : "readonly")
    const store = tx.objectStore("workspace")
    const current = store.get("current")
    const backup = store.get("previous")
    let result
    tx.onabort = () => reject(Error("Workspace update failed"))
    tx.oncomplete = () => resolve(result)
    backup.onsuccess = () => {
      try {
        const before = validate(current.result)
        const next = mode === "restore" ? validate(backup.result) : structuredClone(before)
        if (edit) {
          if (mode !== "restore") edit(next)
          result = validate(next)
          if (mode !== "edit") store.put(before,"previous")
          store.put(result,"current")
        } else result = before
      } catch (error) { tx.abort(); reject(error) }
    }
  })
}
