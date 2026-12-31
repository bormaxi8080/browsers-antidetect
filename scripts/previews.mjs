// Generate branded share cards offline. Use only local typography and the project globe.
import {chromium} from "@playwright/test"
import {readFile, writeFile} from "node:fs/promises"
import assert from "node:assert/strict"

const {records, groups} = JSON.parse(await readFile("dist/downloads/catalog.json", "utf8"))
const font = await readFile("dist/assets/dm-sans.woff2", "base64")
const logo = await readFile("dist/assets/brand-preview.png", "base64")
const browser = await chromium.launch({channel:process.env.CHROME_CHANNEL || undefined})
try {
  const page = await browser.newPage({viewport:{width:1200,height:630}})
  await page.route("**/*", route => route.abort())
  await page.setContent(`<style>
    @font-face{font-family:DM;src:url(data:font/woff2;base64,${font});font-weight:100 1000}
    body{margin:0;background:#f2faf6;color:#142e2b;font:700 36px DM;padding:56px 72px}
    header,footer{display:flex;align-items:center;gap:18px}
    img{width:80px;height:80px;border-radius:50%}
    main{height:346px;display:flex;flex-direction:column;justify-content:center}
    h1{margin:0;line-height:1.08;letter-spacing:-.04em;overflow-wrap:anywhere}
    footer{border-top:2px solid #bad8ce;padding-top:28px;justify-content:space-between;color:#046b56;font-size:30px}
    </style><header><img src="data:image/png;base64,${logo}">Browsers &amp; Antidetect</header>
    <main><h1></h1></main><footer><span></span>browsers.osintech.dev</footer>`)
  await page.evaluate(async () => {
    await document.images[0].decode()
    await document.fonts.ready
    if (!document.fonts.check("700 36px DM")) throw Error("Missing preview font")
  })
  const collections = JSON.parse(await readFile("dist/downloads/collections.json","utf8"))
  const pages = [
    ...records.map(r => ({id:r.id, name:r.name, group:groups[r.group], section:"resources"})),
    ...collections.map(c => ({id:c.slug, name:c.title, group:"Collection · "+c.items.length+" resources", section:"collections"}))
  ]
  for (const {id,name,group,section} of pages) {
    const dir = "dist/" + section + "/" + id + "/"
    await page.evaluate(({name,group}) => {
      const title = document.querySelector("h1")
      title.textContent = name
      document.querySelector("footer span").textContent = group
      for (let size = 98; size >= 42; size -= 4) {
        title.style.fontSize = size + "px"
        if (title.scrollHeight <= 335 && title.scrollWidth <= title.clientWidth) return
      }
      throw Error("Preview overflow for " + name)
    }, {name,group})
    await page.screenshot({path:dir+"preview.png"})
    const file = dir + "index.html"
    const url = "https://browsers.osintech.dev/" + section + "/" + id + "/preview.png"
    const title = name.replaceAll("&","&amp;").replaceAll('"',"&quot;").replaceAll("<","&lt;").replaceAll(">","&gt;")
    const html = (await readFile(file,"utf8"))
      .replaceAll("https://browsers.osintech.dev/assets/brand-preview.png",url)
      .replace('og:image:width" content="1024"', 'og:image:width" content="1200"')
      .replace('og:image:height" content="1024"', 'og:image:height" content="630"')
      .replaceAll("Browsers &amp; Antidetect globe logo", () => title+" · Browsers &amp; Antidetect")
      .replace('twitter:card" content="summary"', 'twitter:card" content="summary_large_image"')
    assert.equal(html.split(url).length,3,id)
    await writeFile(file,html)
  }
  console.log("Rendered",pages.length,"profile and collection previews")
} finally {
  await browser.close()
}
