const scope = new URL("./",import.meta.url).href
const prefix = "browser-guide:"+scope+":"
const meta = prefix+"meta"
const key = scope+"offline-state"
const labels = {catalog:"App and catalog",guide:"Field guide",images:"Product images and flags"}
const essential = ["index.html","app.js","offline.js","styles.css","downloads/catalog.json","ecosystem.json","sections.json"]
const validVersion = v => typeof v === "string" && /^\d+\.\d+\.\d+$/.test(v)
const size = bytes => (bytes/1048576).toFixed(1)+" MiB"
const supported = () => isSecureContext && "serviceWorker" in navigator && window.caches && navigator.locks
let prompt, latest

window.addEventListener("beforeinstallprompt",e=>{
  e.preventDefault()
  prompt = e
  const button = document.querySelector("#install-app")
  if (button) button.hidden = false
})

export function checkManifest(m) {
  if (m.schema !== 1 || !validVersion(m.version)) throw Error("Invalid version")
  const paths = new Set()
  for (const name of Object.keys(labels)) {
    const group = m.groups[name]
    if (!Array.isArray(group) || !group.length) throw Error("Missing group")
    for (const [path,length,hash] of group) {
      if (!/^[a-zA-Z0-9._+/-]+$/.test(path) || path.startsWith("/") || path.includes("..") ||
          paths.has(path) || !Number.isSafeInteger(length) || length < 0 || !/^[a-f0-9]{64}$/.test(hash))
        throw Error("Invalid asset")
      paths.add(path)
    }
  }
  if (!essential.every(path=>m.groups.catalog.some(([file])=>file===path))) throw Error("Incomplete app")
  return m
}

async function releases() {
  const response = await fetch(scope+"offline.json?offline-build="+Date.now(),{cache:"no-store"})
  if (!response.ok) throw Error("Unavailable")
  latest = checkManifest(await response.json())
  return latest
}
async function state() {
  const response = await caches.match(key,{cacheName:meta})
  return response ? response.json() : {}
}
async function commit(current,previous) {
  const controls = await caches.open(meta)
  await controls.put(key,new Response(JSON.stringify({current,previous})))
}
async function prune(...keep) {
  for (const name of await caches.keys()) {
    if (name.startsWith(prefix+"copy-") && !keep.includes(name)) await caches.delete(name)
  }
}
async function digest(bytes) {
  const value = new Uint8Array(await crypto.subtle.digest("SHA-256",bytes))
  return [...value].map(v=>v.toString(16).padStart(2,"0")).join("")
}

async function verify(response,hash) {
  if (!response?.ok || await digest(await response.clone().arrayBuffer()) !== hash) throw Error("Missing or mismatched file")
}

async function refresh(groups,progress) {
  const manifest = await releases()
  const {current,previous} = await state()
  await prune(current?.cache,previous?.cache)
  const files = groups.flatMap(k=>manifest.groups[k])
  const cache = prefix+"copy-"+crypto.randomUUID()
  const staged = await caches.open(cache)
  const hashes = Object.fromEntries(files.map(([path,,hash])=>[path,hash]))
  let cursor = 0, done = 0
  const abort = new AbortController()
  async function worker() {
    while (cursor < files.length && !abort.signal.aborted) {
      const [path,,hash] = files[cursor++]
      let response
      if (current?.hashes[path] === hash) {
        response = await caches.match(scope+path,{cacheName:current.cache})
        if (response) try { await verify(response,hash) } catch { response = null }
      }
      if (!response) {
        response = await fetch(scope+path+"?offline-build="+manifest.version,
          {cache:"no-store",redirect:"error",signal:abort.signal})
        await verify(response,hash)
      }
      await staged.put(scope+path,response)
      progress(++done,files.length)
    }
  }
  const workers = Array.from({length:5},worker)
  try {
    await Promise.all(workers)
    const data = await (await staged.match(scope+"downloads/catalog.json")).json()
    if (data.version !== manifest.version) throw Error("Inconsistent catalog")
    await navigator.serviceWorker.register("./sw.js",{scope:"./",updateViaCache:"none"})
    await navigator.serviceWorker.ready
    await commit({cache,groups,hashes,version:manifest.version,date:new Date().toISOString()},current)
  } catch (error) {
    abort.abort()
    await Promise.allSettled(workers)
    await caches.delete(cache)
    throw error
  }
  await prune(cache,current?.cache)
}

async function rollback() {
  const {current,previous} = await state()
  if (!previous) throw Error("No rollback")
  for (const [file,hash] of Object.entries(previous.hashes))
    await verify(await caches.match(scope+file,{cacheName:previous.cache}),hash)
  await commit(previous,current)
}

export function offlinePage(version) {
  return `<section class="wrap inner offline-page"><a href="#catalog">← Catalog</a>
    <h1>Offline mode</h1><p>Open version · ${version}</p>
    <article><h2>Install the app</h2>
    <button class="box primary" id="install-app" hidden>Install app</button>
    <p>Use your browser’s Install app or Add to Home Screen option where available. Save a copy below before disconnecting.</p></article>
    <article><h2>Offline copy</h2><p id="copy-info"></p>
    <p id="release-info"></p><div id="packs"></div>
    <p>Interactive profiles work with the catalog. The field guide and images are optional. Static directories, API files and external sites need a connection.</p>
    <p>A refresh keeps one previous copy for rollback. Allow space for both copies and the temporary download. Browser storage may be evicted.</p>
    <div class="offline-actions">
      <button class="box" data-offline="check">Check for updates</button>
      <button class="box primary" data-offline="refresh">Save or refresh</button>
      <button class="box" data-offline="rollback">Roll back</button>
      <button class="box" data-offline="clear">Clear offline copies</button>
    </div><p id="offline-status" role="status"></p>
    <p>Reload after switching copies. Your <a href="#workspace">workspace</a> stays separate.</p></article></section>`
}

export async function setupOffline() {
  const root = document.querySelector(".offline-page")
  const find = selector=>root.querySelector(selector)
  const status = find("#offline-status")
  const install = find("#install-app")
  install.hidden = !prompt
  install.onclick = async()=>{await prompt.prompt(); prompt=null; install.hidden=true}
  const buttons = [...root.querySelectorAll("[data-offline]")]
  function busy(active) {
    for (const button of buttons) button.disabled = active
  }
  busy(true)
  if (!supported()) {
    status.textContent="Offline storage is unavailable in this browser. Use a secure connection with service workers and Web Locks."
    return
  }
  async function show() {
    const {current,previous} = await state()
    find("#copy-info").textContent = current ?
      "Saved v"+current.version+" · "+current.groups.map(k=>labels[k]).join(", ")+" · "+new Date(current.date).toLocaleString()+
      (previous ? " · Rollback v"+previous.version : "") : "No offline copy saved."
    find("#release-info").textContent = !latest ? "Release information unavailable." :
      "Published v"+latest.version+(current && current.version !== latest.version ? " · Update available" : "")
    if (latest) find("#packs").innerHTML = Object.entries(labels).map(([key,label]) =>
      `<label><input type="checkbox" value="${key}" ${key==="catalog" ? "checked disabled" : current?.groups.includes(key) ? "checked" : ""}>
        ${label} · ${size(latest.groups[key].reduce((total,file)=>total+file[1],0))}</label>`).join("")
    const notice = document.querySelector("#offline-notice")
    notice.hidden = !current
    if (current) notice.textContent = "Saved v"+current.version+" · Offline settings"
    busy(false)
    find('[data-offline="rollback"]').disabled = !previous
    find('[data-offline="clear"]').disabled = !(await caches.keys()).some(k=>k.startsWith(prefix))
    find('[data-offline="refresh"]').disabled = !latest
  }
  async function run(action) {
    if (action==="clear" && !confirm("Remove the offline copy and rollback copy? Workspace data stays on this device.")) return
    busy(true)
    const groups = [...root.querySelectorAll("#packs :checked")].map(i=>i.value)
    status.textContent = "Working…"
    try {
      if (action==="check") {
        latest = null
        await releases()
        status.textContent = "Release checked."
      } else {
        await navigator.locks.request(prefix+"write",async()=>{
          if (action==="refresh") await refresh(groups,(done,total)=>{status.textContent="Verified "+done+" of "+total+" files"})
          if (action==="rollback") await rollback()
          if (action==="clear") {
            await caches.delete(meta)
            await prune()
          }
        })
        status.textContent="Done. "
        const reload=document.createElement("button")
        reload.className="box"
        reload.textContent="Reload app"
        reload.onclick=()=>location.reload()
        status.append(reload)
      }
    } catch {
      status.textContent=action==="check" ? "Could not check the release. Reconnect and retry." :
        "Operation failed. Check your connection and storage, then retry."
    }
    try { await show() } catch {status.textContent="Browser storage is unavailable."}
  }
  for (const button of buttons) button.onclick=()=>run(button.dataset.offline)
  await run("check")
}

export async function offlineNotice(version) {
  const banner = document.querySelector("#offline-notice")
  if (!banner || !supported()) return
  try {
    const {current} = await state()
    banner.hidden = !current
    if (!current) return
    banner.textContent = "Saved v"+current.version+" · "+(navigator.onLine ? "Offline settings" : "Offline")
    if (current.version !== version) banner.textContent += " · Reload to switch"
    if (navigator.onLine && location.hash !== "#offline") {
      const remote = await releases()
      if (remote.version !== current.version) banner.textContent += " · Update available v"+remote.version
    }
  } catch { /* A connection is optional. */ }
}
