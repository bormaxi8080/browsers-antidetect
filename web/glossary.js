// Enhance the published guide in place. Markdown remains usable without scripts.
const article = document.getElementById("browser-glossary").closest("article")
const alphabet = article.querySelector('a[href="#a"]').parentElement
const letters = [...article.querySelectorAll("h2")]
const normalize = value => value.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim()
const entries = [...article.querySelectorAll("h3")].map(heading => {
  const nodes = [heading]
  let next = heading.nextElementSibling
  while (next && !next.matches("h2,h3")) {
    nodes.push(next)
    next = next.nextElementSibling
  }
  // Related links should not make every linked article appear as a match.
  const title = normalize(heading.textContent)
  const words = normalize(title + " " + nodes[1].textContent).split(" ")
  return {heading, nodes, title, words}
})

const panel = document.createElement("div")
panel.className = "glossary-search"
panel.setAttribute("role", "search")
panel.setAttribute("aria-label", "Browser glossary")
panel.innerHTML = `
  <label for="term-query">Search terms and definitions</label>
  <div><input type="search" id="term-query" autocomplete="off" placeholder="Try CDP, HTTP 429 or browser context">
  <button type="button">Clear</button></div>
  <p role="status" aria-live="polite"></p>`
alphabet.before(panel)
alphabet.className = "glossary-letters"
alphabet.setAttribute("role", "navigation")
alphabet.setAttribute("aria-label", "Glossary alphabet")
for (const node of [...alphabet.childNodes]) if (node.nodeType === Node.TEXT_NODE) node.remove()
for (const heading of letters) {
  const back = document.createElement("a")
  back.href = "#browser-glossary"
  back.textContent = "Back to A–Z"
  back.className = "glossary-back"
  heading.append(back)
}

const input = panel.querySelector("input")
const clear = panel.querySelector("button")
const status = panel.querySelector('[role="status"]')
function filter() {
  const query = normalize(input.value)
  const tokens = query.split(" ")
  const exact = entries.some(entry => entry.title === query)
  const visible = new Set()
  let count = 0
  for (const entry of entries) {
    const match = !query || (exact ? entry.title === query :
      tokens.every(token => entry.words.some(word => word.startsWith(token))))
    for (const node of entry.nodes) node.hidden = !match
    if (match) {
      visible.add(entry.title[0])
      count++
    }
  }
  for (const heading of letters) heading.hidden = !visible.has(heading.id)
  for (const a of alphabet.querySelectorAll("a")) {
    a.hidden = !visible.has(a.hash.slice(1))
  }
  clear.disabled = !input.value
  status.textContent = count ? count + " of " + entries.length + " terms" : "No terms found. Try a shorter query or clear the search."
}

function update() {
  filter()
  const url = new URL(location.href)
  url.hash = ""
  if (input.value.trim()) url.searchParams.set("q", input.value.trim())
  else url.searchParams.delete("q")
  history.replaceState(history.state, "", url)
}
function reset() {
  input.value = ""
  update()
  input.focus()
}
clear.addEventListener("click", reset)
input.addEventListener("input", update)
input.addEventListener("keydown", event => {
  if (event.key === "Escape") {
    event.preventDefault()
    reset()
  }
})

function restore() {
  input.value = new URLSearchParams(location.search).get("q") || ""
  filter()
  const target = document.getElementById(location.hash.slice(1))
  if (target && target.hidden && article.contains(target)) {
    input.value = ""
    filter()
    const url = new URL(location.href)
    url.searchParams.delete("q")
    history.replaceState(history.state, "", url)
    target.scrollIntoView()
  }
}
window.addEventListener("popstate", restore)
window.addEventListener("hashchange", restore)
restore()
