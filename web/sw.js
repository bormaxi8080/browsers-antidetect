// Only published, integrity-checked files enter a snapshot. Never cache live requests.
const scope = self.registration.scope
const meta = "browser-guide:"+scope+":meta"
self.addEventListener("activate", event => event.waitUntil(self.clients.claim()))

self.addEventListener("fetch", event => {
  const request = event.request
  if (request.method !== "GET" || !request.url.startsWith(scope) || request.headers.has("range")) return
  const url = new URL(request.url)
  if (url.searchParams.has("offline-build") || url.pathname.endsWith("/offline.json")) return
  event.respondWith(serve(request,url))
})

async function complete(copy) {
  if (!copy || !await caches.has(copy.cache)) return false
  const files = new Set((await (await caches.open(copy.cache)).keys()).map(r=>r.url.slice(scope.length)))
  return Object.keys(copy.hashes).every(path=>files.has(path))
}

// A browser may evict part of a previously valid copy between visits.
async function recover() {
  return navigator.locks.request("browser-guide:"+scope+":write", async()=>{
    const controls = await caches.open(meta)
    const pointer = await controls.match(scope+"offline-state")
    if (!pointer) return {}
    const data = await pointer.json()
    if (await complete(data.current)) return data
    if (await complete(data.previous)) {
      const restored = {current:data.previous}
      await controls.put(scope+"offline-state",new Response(JSON.stringify(restored)))
      return restored
    }
    await controls.delete(scope+"offline-state")
    return {}
  })
}

async function serve(request,url) {
  try {
    const pointer = await caches.match(scope+"offline-state",{cacheName:meta})
    if (pointer) {
      let {current,previous} = await pointer.json()
      if (request.mode === "navigate" && !await complete(current)) {
        const recovered = await recover()
        if (!recovered.current) return await fetch(request)
        current = recovered.current
        previous = recovered.previous
      }
      if (url.pathname.endsWith("/")) url.pathname += "index.html"
      url.search = ""
      const cached = await caches.match(url.href,{cacheName:current.cache})
      if (cached) return cached
      if (previous && current.hashes[url.href.slice(scope.length)]) {
        const fallback = await caches.match(url.href,{cacheName:previous.cache})
        if (fallback && current.hashes[url.href.slice(scope.length)] === previous.hashes[url.href.slice(scope.length)]) return fallback
      }
    }
  } catch { /* Cache storage may have been evicted. Try the original request. */ }
  try { return await fetch(request) }
  catch {
    if (request.mode !== "navigate") return Response.error()
    return new Response('<!doctype html><html lang="en"><meta charset="utf-8"><title>Offline</title><h1>Page unavailable offline</h1><p>Reconnect to open this page or refresh your saved data.</p><a href="'+scope+'#offline">Offline settings</a></html>',
      {status:503,headers:{"Content-Type":"text/html; charset=utf-8"}})
  }
}
