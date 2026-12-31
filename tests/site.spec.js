import {test, expect} from "@playwright/test"

test("search, open, save, reload and follow the guide link", async ({page}) => {
  const errors = []
  page.on("request", request => {
    if (new URL(request.url()).hostname !== "127.0.0.1") errors.push(request.url())
  })
  page.on("pageerror", e => errors.push(e.message))
  page.on("response", r => { if (r.status() >= 400) errors.push(r.url()) })
  await page.goto("./")
  await expect(page.locator(".card")).toHaveCount(12)
  if (process.env.CAPTURE) {
    await page.evaluate(() => document.fonts.ready)
    await page.screenshot({path:"screenshots/home.png"})
  }
  await page.keyboard.press("/")
  await expect(page.getByRole("searchbox")).toBeFocused()
  await page.keyboard.type("Kameleo")
  await page.getByRole("link", {name:"Kameleo", exact:true}).click()
  await page.getByRole("button", {name:"Save Kameleo"}).click()
  await expect(page.getByRole("button", {name:"Unsave Kameleo"})).toBeFocused()
  await expect(page.locator("#toast")).toHaveText("Saved on this device")
  await page.reload()
  await expect(page.getByRole("button", {name:"Unsave Kameleo"})).toBeVisible()
  await page.getByRole("link", {name:"Read the guide"}).click()
  await expect(page).toHaveURL(/browsers-antidetect\/guide\/antidetect\//)
  await expect(page.locator('a.md-source').first()).toHaveAttribute("href","https://github.com/bormaxi8080/browsers-antidetect")
  await expect(page.locator('[data-md-component="source"]')).toHaveCount(0)
  await page.getByRole("link", {name:"← Catalog"}).click()
  await page.getByRole("link", {name:"Saved resources"}).click()
  await expect(page.locator(".card")).toHaveCount(1)
  await page.getByRole("button", {name:"Unsave Kameleo"}).click()
  await expect(page.locator("main")).toBeFocused()
  await expect(page.locator(".card")).toHaveCount(0)
  expect(errors).toEqual([])
})

test("viewer and agent cards link to the reviewed source and the matching guide", async ({page}) => {
  for (const [id, source, guide] of [
    ["peekvoya", "https://peekvoya.com/", "research/public-data"],
    ["browser-harness-js", "https://github.com/browser-use/browser-harness-js", "automation/agent-review"],
    ["browser-harness", "https://github.com/browser-use/browser-harness", "automation/agent-review"]
  ]) {
    await page.goto("./#resource/" + id)
    await expect(page.getByRole("link", {name:"Primary source"})).toHaveAttribute("href", source)
    await page.getByRole("link", {name:"Read the guide"}).click()
    await expect(page).toHaveURL(new RegExp("/guide/" + guide + "/$"))
    await expect(page.locator('article a[href="' + source + '"]').first()).toBeVisible()
  }
})

test("article search links to the matching section", async ({page}) => {
  await page.goto("./#library?q=Wilson")
  await page.locator(".item").filter({hasText:"observable"}).first().click()
  await expect(page).toHaveURL(/measurement\/#/)
  await expect(page.locator(":target")).toHaveCount(1)
})

test("filters survive reload and comparison survives a shared URL", async ({page}) => {
  await page.goto("./")
  await page.getByRole("button",{name:"Filters"}).click()
  await page.getByRole("combobox",{name:"Platform",exact:true}).selectOption("Linux")
  await page.getByRole("combobox",{name:"Engine",exact:true}).selectOption("Blink")
  await page.getByRole("button",{name:"Apply filters"}).click()
  await page.reload()
  await expect(page.getByText("Mozilla Firefox",{exact:true})).toHaveCount(0)
  for (const name of ["Google Chrome","Brave"]) await page.getByRole("button",{name:"Compare "+name}).click()
  await page.getByText("Compare selected (2)").click()
  await page.reload()
  await expect(page.locator("th[scope=col]")).toHaveCount(3)
  await page.getByRole("button",{name:"Remove Brave"}).click()
  await expect(page.locator("th[scope=col]")).toHaveCount(2)
})

test("export includes every page of the filtered group", async ({page}) => {
  await page.goto("./#catalog?group=browsers")
  await page.getByLabel("Export results").click()
  const ready = page.waitForEvent("download")
  await page.getByText("Download JSON").click()
  const data = JSON.parse(await (await import("node:fs/promises")).readFile(await (await ready).path(), "utf8"))
  expect(data.records.length).toBeGreaterThan(12)
  expect(data.records.every(r => r.group === "browsers")).toBe(true)
})

test("diagram links, dated evidence and statistics drill down to sources", async ({page}) => {
  await page.goto("./#ecosystem")
  await page.locator("#node").selectOption("Chromium")
  await expect(page.locator(".graph li")).toHaveCount(4)
  await page.getByText("Ownership map",{exact:true}).click()
  await page.locator(".vertex").filter({hasText:"Atlassian"}).click()
  await expect(page.locator(".graph li")).toHaveCount(1)
  await page.locator('nav[aria-label="Ecosystem"]').getByText("Timeline",{exact:true}).click()
  await page.getByText("2000s",{exact:true}).click()
  await expect(page.locator(".timeline")).toContainText("Firefox 1.0")
  await page.getByText("Statistics",{exact:true}).click()
  await page.locator(".bar").filter({hasText:"Antidetect"}).click()
  await expect(page.locator(".results > .toolbar h2")).toContainText("Antidetect")
})

import AxeBuilder from "@axe-core/playwright"

test("keyboard access, themes, modal focus and WCAG checks", async ({page}) => {
  await page.goto("./")
  await expect(page.getByRole("button",{name:"Filters"})).toBeVisible()
  await page.keyboard.press("Tab")
  await expect(page.locator(".skip")).toBeFocused()
  await page.keyboard.press("Enter")
  await expect(page.locator("main")).toBeFocused()
  await page.getByRole("button",{name:"Filters"}).click()
  await page.keyboard.press("/")
  await expect(page.getByRole("dialog")).toBeVisible()
  await page.keyboard.press("Escape")
  await expect(page.getByRole("button",{name:"Filters"})).toBeFocused()
  for (const mode of ["light","dark"]) {
    if (mode === "dark") {
      await page.getByRole("button",{name:"Dark theme"}).click()
      await page.reload()
    }
    await expect(page.locator("html")).toHaveAttribute("data-theme",mode)
    const {violations} = await new AxeBuilder({page}).withTags(["wcag2a","wcag2aa","wcag21a","wcag21aa"]).analyze()
    expect(violations.map(v => [v.id, v.nodes[0].target, v.nodes[0].failureSummary])).toEqual([])
  }
})

test("all major routes fit a narrow phone", async ({page}) => {
  await page.setViewportSize({width:360,height:800})
  for (const path of ["catalog","catalog?view=list","resource/kameleo","compare?ids=brave,chromium,apple-safari",
    "library","downloads","quality","changes","ecosystem?view=family","ecosystem?view=ownership","ecosystem?view=timeline","ecosystem?view=dna&browser=firefox-developer-edition","ecosystem?view=statistics"]) {
    await page.goto("./#"+path)
    await page.waitForFunction(() => !!document.querySelector("main h1"))
    await page.evaluate(() => document.fonts.ready)
    await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))))
    expect(await page.evaluate(() => document.documentElement.scrollWidth),path).toBeLessThanOrEqual(360)
    if (process.env.CAPTURE && path === "catalog") await page.screenshot({path:"screenshots/phone.png"})
  }
})

test("release history links to matching tags and query text stays inert", async ({page}) => {
  await page.goto("./#downloads")
  const first = page.locator(".files").last().getByRole("link").first()
  const version = (await first.innerText()).split(" ")[0]
  await expect(first).toHaveAttribute("href","https://github.com/bormaxi8080/browsers-antidetect/tree/"+version)
  await page.goto("./#catalog?q="+encodeURIComponent('"><img src=x>'))
  await expect(page.getByRole("searchbox")).toHaveValue('"><img src=x>')
  await expect(page.locator('img[src=x]')).toHaveCount(0)
})

test("phone menu and category selector remain usable", async ({page}) => {
  await page.setViewportSize({width:360,height:800})
  await page.goto("./")
  await page.getByRole("button",{name:"Menu"}).click()
  await expect(page.getByRole("navigation",{name:"Main"})).toBeVisible()
  await page.keyboard.press("Escape")
  await expect(page.getByRole("button",{name:"Menu"})).toBeFocused()
  await page.locator("#group").selectOption("antidetect")
  await expect(page.locator(".results > .toolbar h2")).toContainText("Antidetect")
})

test("support links use local images and only contact the service on request", async ({page, context, baseURL}) => {
  const destination = "https://buymeacoffee.com/osintech"
  const external = []
  await context.route("**/*", route => {
    const url = route.request().url()
    if (url.startsWith(baseURL)) return route.continue()
    external.push(url)
    return route.fulfill({contentType:"text/html", body:"Support page"})
  })
  await page.goto("./")
  await expect(page.locator(".card")).toHaveCount(12)
  const support = region => page.locator(region).getByRole("link", {name:/Buy me a coffee/i})
  const check = async link => {
    await expect(link).toBeVisible()
    await expect(link).toHaveAttribute("href", destination)
    await expect(link).toHaveAttribute("target", "_blank")
    await expect(link).toHaveAttribute("rel", "noopener noreferrer")
    await link.locator("img").evaluate(img => img.decode())
  }
  await check(support("header"))
  await check(support("footer"))
  await page.setViewportSize({width:360,height:800})
  await check(support("header"))
  await page.getByRole("button", {name:"Menu"}).click()
  await check(support("header"))
  await check(support("footer"))
  expect(external).toEqual([])
  const [tab] = await Promise.all([context.waitForEvent("page"), support("header").click()])
  await expect(tab).toHaveURL(destination)
  expect(await tab.evaluate(() => [document.referrer, window.opener])).toEqual(["", null])
  expect(external).toEqual([destination])
})

test("The Hound uses the local hand mark in the catalog and details", async ({page}) => {
  const mark = page.locator('img[data-mark="the-hound"]')
  for (const route of ["#catalog?q=the%20hound", "#resource/the-hound"]) {
    await page.goto("./" + route)
    await expect(mark).toBeVisible()
    await expect(mark).toHaveAttribute("src", "assets/marks/browsers/the-hound.svg")
    await expect.poll(() => mark.evaluate(img => img.naturalWidth)).toBeGreaterThan(0)
  }
})

test("reviewed project marks survive comparison and detail navigation", async ({page}) => {
  const ids = ["hyperagent", "rom", "public-api-lists"]
  await page.goto("./#compare?ids=" + ids.join(","))
  for (const id of ids) {
    await expect(page.locator(`th img[data-mark="${id}"]`)).toBeVisible()
  }
  for (const id of ids) {
    await page.goto("./#resource/" + id)
    const img = page.locator(`.panel img[data-mark="${id}"]`)
    await expect(img).toBeVisible()
    await img.evaluate(el => el.decode())
  }
})

test("a missing image degrades to a local category symbol", async ({page}) => {
  let attempts = 0
  await page.route("**/marks/browsers/brave.svg", route => {
    attempts++
    return route.abort()
  })
  await page.goto("./#resource/brave")
  const glyph = page.locator(".panel .topic use")
  await expect(glyph).toHaveAttribute("href", "assets/icons.svg#globe")
  await expect(page.locator(".panel .initials, .panel img.mark")).toHaveCount(0)
  expect(attempts).toBe(2)
})

test("a single failed icon request recovers without changing the product mark", async ({page}) => {
  let attempts = 0
  await page.route("**/marks/browsers/arc.svg", route =>
    ++attempts === 1 ? route.abort() : route.continue())
  await page.goto("./#resource/arc")
  const mark = page.locator('.panel img[data-mark="arc"]')
  await expect(mark).toHaveAttribute("data-retried", "true")
  await mark.evaluate(image => image.decode())
  expect(attempts).toBe(2)
  await expect(page.locator(".panel .topic")).toHaveCount(0)
})

test("all registered local images decode under the project prefix", async ({page}) => {
  await page.goto("./")
  const issues = await page.evaluate(async () => {
    const {records} = await (await fetch("downloads/catalog.json")).json()
    const problems = []
    for (const {icon, id} of records.filter(row => row.icon.src)) {
      const img = new Image()
      img.src = icon.src
      try {
        await img.decode()
        if (!img.naturalWidth || !img.naturalHeight) problems.push(id)
      } catch {
        problems.push(id)
      }
    }
    return problems
  })
  expect(issues).toEqual([])
})

test("page two shows product artwork in both views, details and comparison", async ({page}) => {
  await page.goto("./#catalog?page=2")
  await expect(page.locator(".card")).toHaveCount(12)
  const pageMarks = await page.locator(".card img[data-mark]").evaluateAll(images => images.map(i => i.dataset.mark))
  expect(pageMarks.length).toBeGreaterThan(0)
  await page.goto("./#catalog?page=2&view=list")
  await expect(page.locator(".list img[data-mark]")).toHaveCount(pageMarks.length)
  expect(await page.locator(".list img[data-mark]").evaluateAll(images => images.map(i => i.dataset.mark))).toEqual(pageMarks)
  for (const id of ["apify", "arc", "archivebox", "basilisk"]) {
    await page.goto("./#catalog?q=" + id)
    await expect(page.locator(`.card img[data-mark="${id}"]`)).toBeVisible()
  }
  await page.goto("./#catalog?q=apify&view=list")
  await expect(page.locator('.list img[data-mark="apify"]')).toBeVisible()
  await page.goto("./#resource/apify")
  const file = "assets/marks/scraping/apify.svg"
  await expect(page.locator(".panel img.mark")).toHaveAttribute("src", file)
  await page.goto("./#compare?ids=apify,arc,archivebox")
  await expect(page.locator('th img[data-mark="apify"]')).toHaveAttribute("src", file)
  await expect(page.locator("th img.mark")).toHaveCount(3)
})

test("a publication uses the same visible topic in the catalog and its detail", async ({page}) => {
  await page.goto("./#catalog?group=publications&q=FP-STALKER")
  const tile = page.locator(".card").first()
  const symbol = await tile.locator(".topic use").getAttribute("href")
  expect(symbol).toMatch(/^assets\/icons\.svg#.+/)
  await tile.locator(".name a").click()
  await expect(page.locator(".panel .topic use")).toHaveAttribute("href", symbol)
  await expect.poll(() => page.locator(".panel .topic svg").evaluate(el => el.getBBox().width)).toBeGreaterThan(0)
})

for (const colorScheme of ["light","dark"]) {
  test("every card has visible local artwork in " + colorScheme + " mode", async ({page}) => {
    test.setTimeout(60000)
    page.on("requestfailed", request => console.warn(request.url(), request.failure()?.errorText))
    await page.emulateMedia({colorScheme})
    const data = await (await page.request.get("downloads/catalog.json")).json()
    const seen = new Set()
    const lookup = new Map(data.records.map(row => [row.id,row.icon]))
    await page.goto("./#catalog?page=1")
    await expect(page.locator("html")).toHaveAttribute("data-theme",colorScheme)
    const pages = await page.locator(".pages").innerText()
    const total = Number(pages.match(/of (\d+)/)[1])
    for (let number = 1; number <= total; number++) {
      if (number > 1) await page.getByRole("link",{name:"Next",exact:true}).click()
      await expect(page.locator(".pages")).toContainText("Page " + number + " of")
      await page.waitForFunction(() => [...document.querySelectorAll(".card .topic svg")].every(svg =>
        svg.getBBox().width > 0 && svg.getBBox().height > 0))
      const results = await page.locator(".card").evaluateAll(async cards => Promise.all(cards.map(async card => {
        const mark = card.querySelector(".mark")
        const id = card.querySelector(".name a").hash.slice(10).split("?")[0]
        const image = mark?.matches("img")
        if (image) await mark.decode()
        const rect = mark.getBoundingClientRect()
        return {
          id, marks:card.querySelectorAll(".mark").length,
          visible:mark.checkVisibility() && rect.width >= 32 && rect.height >= 32,
          art:image ? mark.getAttribute("src") : mark.querySelector("use")?.getAttribute("href"),
          initials:!!card.querySelector(".initials")
        }
      })))
      for (const {id,marks,visible,art,initials} of results) {
        const expected = lookup.get(id)
        expect(seen.has(id),id).toBe(false)
        seen.add(id)
        expect([marks,visible,art,initials],id).toEqual([
          1,true,expected.src || "assets/icons.svg#" + expected.symbol,false
        ])
      }
      if (process.env.CAPTURE && number === 2) {
        await page.screenshot({path:"screenshots/second-" + colorScheme + ".png"})
      }
    }
    expect(seen).toEqual(new Set(lookup.keys()))
  })
}

test("README preview shows the catalog after fonts and images load", async ({page}) => {
  await page.emulateMedia({colorScheme:"light"})
  await page.goto("./")
  await expect(page.locator(".card")).toHaveCount(12)
  await page.evaluate(async () => {
    await document.fonts.ready
    await Promise.all([...document.images].map(img => img.decode()))
  })
  const last = await page.locator(".card").nth(8).boundingBox()
  await page.setViewportSize({width:1440,height:Math.ceil(last.y + last.height + 9)})
  await page.screenshot({path:"screenshots/catalogue.png", animations:"disabled"})
})

test("a direct link retries a stale catalog once before reporting an unknown resource", async ({page}) => {
  let requests = 0
  await page.route("**/downloads/catalog.json*", async route => {
    const response = await route.fetch()
    const data = await response.json()
    if (++requests === 1) data.records = data.records.filter(r => r.id !== "linked-helper")
    await route.fulfill({response, json:data})
  })
  await page.goto("./#resource/linked-helper")
  await expect(page.locator(".panel h1")).toHaveText("Linked Helper")
  await expect(page.getByRole("link", {name:"Primary source"})).toHaveAttribute("href","https://www.linkedhelper.com/")
  expect(requests).toBe(2)
  await page.goto("./#resource/not-in-the-catalog")
  await expect(page.getByText("Unknown resource")).toBeVisible()
  expect(requests).toBe(3)
})

test("project links stay clear of the floating guide controls", async ({page}) => {
  await page.goto("./guide/")
  const menu = page.locator(".os-network")
  await expect(menu.locator("a")).toHaveCount(7)
  for (const width of [320, 390, 768, 1280]) {
    await page.setViewportSize({width, height:850})
    await menu.scrollIntoViewIfNeeded()
    await expect.poll(() => menu.locator("a").evaluateAll(links => links.every(link => {
      const rect = link.getBoundingClientRect()
      return link.contains(document.elementFromPoint(rect.x + rect.width/2, rect.y + rect.height/2))
    }))).toBe(true)
  }
})

test("toolkit groups 25 unique local profiles and links the guide", async ({page}) => {
  await page.goto("./#library")
  await page.getByRole("link", {name: "OSINT Research Toolkit"}).click()
  const profiles = page.locator('article h2 a[href*="/resources/"]')
  await expect(profiles).toHaveCount(25)
  const links = await profiles.evaluateAll(nodes => nodes.map(n => n.href))
  expect(new Set(links).size).toEqual(25)
  for (const url of links) {
    expect(new URL(url).origin).toEqual(new URL(page.url()).origin)
    expect((await page.request.get(url)).status()).toBe(200)
  }
  await page.getByRole("link", {name: "Read the browser selection guide"}).click()
  await expect(page.locator("h1").first()).toContainText("Choosing a browser for OSINT")
})

test("advisories link to scoped evidence in both catalog views", async ({page}) => {
  await page.goto("./#catalog?q=yandex")
  await expect(page.locator(".card .advisory")).toHaveCount(4)
  const notices = page.locator('.card .advisory[data-kind="Sensitive use warning"]')
  await expect(notices).toHaveCount(4)
  await expect(notices.filter({hasText:"Search history is stored on the display"})).toHaveCount(1)
  await expect(notices.filter({hasText:/Unsafe for sensitive research/})).toHaveCount(1)
  await expect(notices.filter({hasText:"Potentially unsafe for sensitive searches"})).toHaveCount(1)
  await expect(notices.filter({hasText:"Lite has not been tested here"})).toHaveCount(1)
  await page.goto("./#resource/yandex-search?q=yandex")
  await expect(page.locator(".panel .advisory")).toContainText("result clicks")
  await expect(page.locator(".panel .advisory")).not.toContainText("spyware")
  await expect(page.locator(".panel dt").filter({hasText:"Profile storage"})).toHaveCount(0)
  await page.goto("./#resource/yandex-browser")
  await expect(page.locator(".panel .advisory")).toContainText("stopped")
  const {records} = await (await page.request.get("./downloads/catalog.json")).json()
  const guide = await (await page.request.get("./guide/research/privacy-advisories/")).text()
  for (const {id, details} of records.filter(r => r.details.advisory)) {
    expect(guide).toContain(`id="${id}"`)
    const html = await (await page.request.get("./resources/" + id + "/")).text()
    expect(html).toContain("privacy-advisories/#" + id)
    expect(html).toContain('data-kind="' + details.advisoryType + '"')
  }
  for (const key of ["yandex-browser", "yandex-search", "yandex-station-duo-max", "brave", "adspower"]) {
    await page.goto("./resources/" + key + "/")
    await page.locator(".advisory a").click()
    await expect(page.locator("h2#" + key)).toBeVisible()
  }
})

test("social crawlers see the project globe without JavaScript", async ({browser, baseURL}) => {
  const page = await browser.newPage({javaScriptEnabled: false})
  const image = "https://browsers.osintech.dev/assets/brand-preview.png"
  try {
    for (const id of ["madify","morelogin"]) {
      const url = new URL("resources/"+id+"/", baseURL)
      await page.goto(url.href)
      for (const attr of ['property="og:image"','name="twitter:image"']) {
        await expect(page.locator("head meta["+attr+"]")).toHaveAttribute("content",
          "https://browsers.osintech.dev/resources/"+id+"/preview.png")
      }
      const png = await (await page.request.get(new URL("preview.png",url).href)).body()
      expect([png.readUInt32BE(16),png.readUInt32BE(20)]).toEqual([1200,630])
    }
    for (const path of ["", "guide/"]) {
      await page.goto(new URL(path, baseURL).href)
      await expect(page.locator('head meta[property="og:image"]')).toHaveAttribute("content", image)
      await expect(page.locator('head meta[name="twitter:image"]')).toHaveAttribute("content", image)
      if (!path) {
        const logo = page.locator("body img").first()
        await expect(logo).toHaveAttribute("src", "assets/brand-preview.png")
        expect(await logo.evaluate(img => [img.naturalWidth, img.naturalHeight])).toEqual([1024, 1024])
      }
    }
  } finally {
    await page.close()
  }
})

test("documented product facts and scoped repository links survive both views", async ({page}) => {
  for (const path of ["./#resource/yandex-browser?q=yandex", "./resources/yandex-browser/"]) {
    await page.goto(path)
    const facts = page.locator("dl").first()
    for (const text of ["Yandex", "Blink", "Proprietary", "Stable, Beta", "Local"]) {
      await expect(facts).toContainText(text)
    }
    await expect(facts).not.toContainText("Unknown")
  }
  for (const path of ["./#resource/apify", "./resources/apify/"]) {
    await page.goto(path)
    await expect(page.locator("dl").first()).toContainText("JavaScript SDK")
    for (const url of ["https://apify.com/", "https://docs.apify.com/", "https://github.com/apify/apify-sdk-js"]) {
      await expect(page.locator('main a[href="' + url + '"]').first()).toBeVisible()
    }
  }
})

test("quality totals, review links and gap filter agree", async ({page}) => {
  await page.goto("./#downloads")
  await page.getByRole("link", {name:"Data Quality & Freshness"}).click()
  const {records, groups} = await (await page.request.get("./downloads/catalog.json")).json()
  await expect(page.locator("main tbody tr")).toHaveCount(Object.keys(groups).length)
  await expect(page.locator("main ol li")).toHaveCount(records.length)
  await page.getByText("Browse gaps").click()
  const gaps = records.filter(r => Object.values(r.quality).some(s => ["Not reviewed", "Unknown"].includes(s)))
  await expect(page.locator(".results h2 .count")).toHaveText(String(gaps.length))
  await expect(page.locator(".card").first()).toContainText("fields documented")
  await page.reload()
  await expect(page.locator(".results h2 .count")).toHaveText(String(gaps.length))
})

test("unconfirmed edition matching is opt-in and survives reload and exports", async ({page}) => {
  await page.goto("./#catalog?q=morelogin&platform=Windows&engine=Blink")
  await expect(page.locator(".card")).toHaveCount(0)
  await page.locator('[data-act="filter"]').click()
  await page.getByLabel("Edition evidence").selectOption("include")
  await page.getByText("Apply filters").click()
  await expect(page.getByText("Unconfirmed edition match")).toBeVisible()
  await page.reload()
  await expect(page.getByText("Unconfirmed edition match")).toBeVisible()
  for (const format of ["JSON","CSV"]) {
    await page.getByLabel("Export results").click()
    const ready = page.waitForEvent("download")
    await page.getByText("Download " + format).click()
    const body = await (await import("node:fs/promises")).readFile(await (await ready).path(), "utf8")
    expect(body).toContain("Unconfirmed")
    expect(body).toContain("editionFilter")
    if (format === "JSON") {
      const [record] = JSON.parse(body).records
      expect(record.editionFilter.engine).toBe("Blink")
      expect(record.details.variants[0].engine).toBeNull()
    }
  }
})

test("quality links the release comparison and edition evidence", async ({page}) => {
  await page.goto("./#quality")
  await page.getByText(/Last catalog snapshot/).click()
  await expect(page.locator("main h1")).toHaveText("What’s new")
  const [latest] = await (await page.request.get("./downloads/changes.json")).json()
  await expect(page.locator("main h2").first()).toHaveText(`${latest.base} → v${latest.version}`)
  await page.locator('main a[href="#resource/morelogin"]').first().click()
  await expect(page.locator('.panel a[href="https://www.morelogin.com/download/"]').first()).toBeVisible()
})

test("profile sections retain filters, warnings and family links", async ({page}) => {
  await page.goto("./#resource/mozilla-firefox?q=firefox")
  const nav = page.getByRole("navigation",{name:"Profile sections"})
  await expect(page.locator(".panel")).toContainText("Browser DNA")
  await expect(page.locator(".panel")).toContainText("Related resources")
  await nav.getByText("Technical").click()
  await page.reload()
  await expect(nav.locator('[aria-current="page"]')).toHaveText("Technical")
  await expect(page.locator(".panel")).toContainText("Documented editions")
  await page.getByText("Back to catalog").click()
  await expect(page).toHaveURL(/#catalog\?q=firefox$/)
  await page.goto("./#resource/yandex-search?section=technical")
  await expect(page.locator(".panel .advisory")).toBeVisible()
  await expect(nav.getByText("Research")).toHaveCount(0)
})

test("ecosystem controls persist and releases reflect the download", async ({page}) => {
  await page.goto("./#ecosystem")
  await page.getByText("120%", {exact:true}).click()
  await page.reload()
  await expect(page.locator(".graph")).toHaveAttribute("style",/120%/)
  await page.goto("./#ecosystem?view=timeline")
  await page.locator("#timeline-year").selectOption("2004")
  await expect(page.locator(".timeline")).toContainText("Firefox 1.0")
  await page.goto("./#ecosystem?view=releases")
  const rows = await (await page.request.get("./downloads/releases.json")).json()
  for (const r of rows) {
    const card = page.locator("main article").filter({hasText:r.label})
    await expect(card).toContainText(r.version || "No observation")
    await expect(card.locator("a.more")).toHaveAttribute("href", r.source)
  }
})

test("Browser DNA separates editions from forks and supports direct links", async ({page}) => {
  await page.goto("./#resource/cromite")
  await page.getByRole("link",{name:"Browser DNA"}).click()
  await expect(page.locator("#dna-browser")).toHaveValue("cromite")
  await expect(page.locator(".panel")).toContainText("is a fork of")
  await page.locator(".panel").getByRole("link",{name:"Bromite",exact:true}).click()
  await expect(page.locator(".panel")).toContainText("Downstream")
  await page.selectOption("#dna-browser","firefox-developer-edition")
  await expect(page).toHaveURL(/browser=firefox-developer-edition/)
  await page.reload()
  await expect(page.locator(".panel")).toContainText("is an edition of")
  await expect(page.locator(".panel")).toContainText("SpiderMonkey")
})

test("Android DNA links to tag observations and back", async ({page}) => {
  await page.goto("./#ecosystem?view=dna&browser=iceraven")
  await expect(page.locator(".panel")).toContainText("Fenix 162.0")
  await page.locator(".panel").getByRole("link",{name:"Release tracker"}).click()
  await expect(page.locator("main article")).toHaveCount(1)
  await expect(page.locator("main article")).toContainText("Iceraven")
  await page.reload()
  await page.locator("main article").getByText("Browser DNA").click()
  await expect(page.locator("#dna-browser")).toHaveValue("iceraven")
})

test("WebKit engine links preserve port scope", async ({page}) => {
  await page.goto("./#ecosystem?view=dna&browser=apple-safari")
  await page.locator(".panel").getByRole("link",{name:"WebKit",exact:true}).click()
  await expect(page.locator("#dna-browser")).toHaveValue("webkit")
  await expect(page.locator(".panel")).toContainText("uses the engine")
  await page.locator(".panel").getByText("Release tracker").click()
  await expect(page.locator("main article")).toContainText("WebKitGTK")
})

test("lifecycle labels survive grid, mobile list, profile and static links", async ({page}) => {
  await page.goto("./#catalog?lifecycle=Outdated&q=IE11")
  const card = page.locator(".card").filter({hasText:"Internet Explorer 11"})
  await expect(card.locator(".life-label")).toHaveCount(2)
  await page.setViewportSize({width:375,height:800})
  await page.goto("./#catalog?lifecycle=Outdated&q=IE11&view=list")
  await expect(card.locator('[data-life="Outdated"]')).toBeVisible()
  await card.getByText("Details").click()
  await expect(page.locator(".panel .life-note")).toContainText("LTSC")
  await expect(page.locator(".panel .life-label")).toHaveCount(2)
  await page.goto("./resources/internet-explorer-11/")
  await expect(page.locator(".life-note").first()).toContainText("IE mode")
})

test("platform glyphs render on mobile, static profiles and tools", async ({page}) => {
  await page.setViewportSize({width:375,height:812})
  await page.goto("./#catalog?q=Lunascape&view=list")
  const badges = page.locator(".card .platforms")
  await expect(badges.getByRole("img",{name:"macOS"})).toBeVisible()
  await expect(badges.locator("svg")).toHaveCount(5)
  await expect.poll(() => badges.locator("svg").evaluateAll(icons =>
    icons.length > 0 && icons.every(el => el.getBBox().width > 0))).toBe(true)
  await page.locator(".card").getByText("Details").click()
  await expect(page.locator(".panel .platforms")).toContainText("iPadOS")
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(375)
  await page.goto("./#resource/linked-helper")
  await expect(page.locator(".panel .platforms span")).toHaveText(["Windows","macOS","Linux"])
  await page.goto("./resources/internet-explorer-11/")
  await expect(page.locator(".platforms span")).toHaveText(["Windows"])
  await expect.poll(() => page.locator(".platforms svg").evaluate(el => el.getBBox().width)).toBeGreaterThan(0)
  await page.goto("./#resource/adobe-flash-player")
  await expect(page.locator(".panel h1")).toHaveText("Adobe Flash Player")
  await expect(page.locator(".panel .platforms")).toContainText("ChromeOS")
  await expect(page.locator(".panel .life-note")).toContainText("2020")
  await page.goto("./#resource/webdriver-bidi")
  await expect(page.locator(".panel h1")).toBeVisible()
  await expect(page.locator(".panel .platforms")).toHaveCount(0)
})

test("country flags retain evidence type and skip uncertain origins", async ({page}) => {
  await page.goto("./#catalog?country=Norway&countryBasis=Headquarters")
  const card = page.locator(".card").filter({hasText:"Vivaldi"})
  await expect(card.locator(".country-flag")).toHaveAttribute("alt",/Headquarters.*Norway/)
  await card.locator(".country-flag").evaluate(img => img.decode())
  await card.getByText("Details").click()
  await expect(page.locator(".country-note")).toContainText("Vivaldi Technologies AS")
  await expect(page.locator(".country-note a")).toHaveAttribute("href","https://vivaldi.com/contact/")
  await page.goto("./resources/kameleo/")
  await expect(page.locator(".country-note").first()).toContainText("Project origin")
  await page.goto("./#resource/chromium")
  await expect(page.locator(".panel h1")).toHaveText("Chromium")
  await expect(page.locator(".panel .country-flag")).toHaveCount(0)
})

test("extension browsers use local marks and independent filters", async ({page}) => {
  await page.goto("./#catalog?host=Firefox&q=Tampermonkey")
  const marks = page.locator(".card .hosts img")
  await expect(marks).toHaveCount(2)
  await marks.evaluateAll(images => Promise.all(images.map(img => img.decode())))
  await page.locator(".card").getByText("Details").click()
  await expect(page.locator(".panel .hosts span")).toHaveText(["Chrome","Firefox"])
  await page.goto("./resources/hunchly/")
  await expect(page.locator(".hosts span")).toHaveText(["Chrome"])
  await expect(page.locator(".platforms:not(.hosts)")).toContainText("Windows")
  await page.goto("./#catalog?host=Firefox&q=Hunchly")
  await expect(page.locator(".card")).toHaveCount(0)
})

test("Russian browser warnings preserve their attribution and edition", async ({page}) => {
  await page.goto("./#catalog?group=browsers&country=Russia")
  await expect(page.locator('.card .advisory[data-kind="Sensitive use warning"]')).toHaveCount(11)
  await page.goto("./#resource/chromium-gost")
  await expect(page.locator(".panel")).toContainText("Contributor address")
  await expect(page.locator(".panel .advisory")).toContainText("Community project")
  await page.goto("./#resource/aurora-browser")
  await expect(page.locator('.panel use[href$="#Aurora-OS"]').first()).toBeAttached()
  await page.goto("./#catalog?q=Internet%40Mail.ru")
  await expect(page.locator(".card").first()).toContainText("Amigo")
})

test("browser artwork loads in both catalog views and profiles", async ({page}) => {
  const ids = ["aurora-browser","atom-browser","chromium-gost","loona-browser","orbitum","rambler-nichrome","sputnik-browser","uran"]
  for (const view of ["grid", "list"]) {
    await page.goto("./#catalog?group=browsers&country=Russia&view=" + view)
    for (const id of ids) {
      const img = page.locator(`.card img[data-mark="${id}"]`)
      await expect(img).toBeVisible()
      await expect(img).toHaveAttribute("src", "assets/marks/browsers/" + id + ".png")
    }
  }
  for (const id of ids) {
    await page.goto("./#resource/" + id)
    const img = page.locator(`.panel img[data-mark="${id}"]`)
    await expect(img).toBeVisible()
    expect(await img.evaluate(async el => {
      await el.decode()
      return Math.min(el.naturalWidth, el.naturalHeight)
    })).toBeGreaterThanOrEqual(90)
  }
})

test("historical engine and player marks stay local across views", async ({page}) => {
  const items = [["gecko", "research-tools/gecko.png"], ["adobe-flash-player", "extensions/adobe-flash-player.svg"]]
  for (const [id, path] of items) {
    for (const route of ["catalog?q=" + id, "catalog?q=" + id + "&view=list", "resource/" + id, "compare?ids=gecko,adobe-flash-player"]) {
      await page.goto("./#" + route)
      const mark = page.locator(`main img[data-mark="${id}"]`).first()
      await expect(mark).toBeVisible()
      await expect(mark).toHaveAttribute("src", "assets/marks/" + path)
      await mark.evaluate(img => img.decode())
    }
  }
  const license = await page.request.get("./assets/gecko-LICENSE.txt")
  expect(license.ok()).toBeTruthy()
  expect(await license.text()).toContain("MOZILLA PUBLIC LICENSE")
})

test("README thumbnails identify the correct edition across views", async ({page}) => {
  const ids = ["browser-harness", "browser-harness-js", "browserbase-mcp-example"]
  for (const id of ids) {
    for (const route of ["catalog?q=" + id, "catalog?q=" + id + "&view=list",
      "compare?ids=" + ids.join(","), "resource/" + id + "?section=sources"]) {
      await page.goto("./#" + route)
      const img = page.locator(`main img[data-artwork="readme"][data-mark="${id}"]`).first()
      await expect(img).toBeVisible()
      await expect(img).toHaveAttribute("src", "assets/marks/automation/" + id + ".png")
      await expect(img).toHaveCSS("object-fit", "cover")
      await img.evaluate(el => el.decode())
    }
    await expect(page.locator(".panel")).toContainText("standalone logo remains unverified")
  }
})

test("in-app profiles expose scoped evidence and distinct host icons", async ({page}) => {
  await page.goto("./#catalog?group=in-app-browsers&hostApp=Instagram")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator('.card img[data-artwork="host"]')).toBeVisible()
  await page.goto("./#resource/instagram-in-app-browser?section=privacy")
  await expect(page.locator(".panel")).toContainText("August 2022")
  await page.goto("./#compare?ids=facebook-in-app-browser,x-in-app-browser")
  await expect(page.locator("table")).toContainText("SFSafariViewController")
  await expect(page.locator("table")).toContainText("Host application")
  const result = await page.request.get("./resources/facebook-in-app-browser/")
  expect(await result.text()).toContain("bundled Chromium-based WebView")
})

test("messaging browsers separate source evidence and host behavior", async ({page}) => {
  await page.goto("./#catalog?group=in-app-browsers&platform=Android&q=Weixin")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("WeChat")
  await page.goto("./#resource/telegram-in-app-browser?section=privacy")
  await expect(page.locator(".panel")).toContainText("remains unresolved")
  await page.goto("./#resource/tiktok-in-app-browser?section=privacy")
  await expect(page.locator(".panel")).toContainText("Clearing cookies")
  await page.goto("./#resource/vk-in-app-browser?section=technical")
  await expect(page.locator(".panel")).toContainText("VK Bridge")
})

test("social browser comparisons preserve platform and date", async ({page}) => {
  await page.goto("./#catalog?group=in-app-browsers&q=FB%20Messenger")
  await expect(page.locator('.card img[data-mark="messenger-in-app-browser"]')).toBeVisible()
  await page.goto("./#compare?ids=linkedin-in-app-browser,reddit-in-app-browser,snapchat-in-app-browser")
  await expect(page.locator("table")).toContainText("16 January 2024")
  await expect(page.locator("table")).toContainText("Android Custom Tabs")
  await expect(page.locator("table")).toContainText("SFSafariViewController")
  await expect(page.locator("table")).toContainText("WEB_VIEW")
})

test("LINE host filter keeps both contexts and isolates LIFF engine evidence", async ({page}) => {
  const route = "./#catalog?group=in-app-browsers&hostApp=LINE"
  await page.goto(route)
  await expect(page.locator(".card")).toHaveCount(2)
  await expect(page.locator('.card img[data-artwork="host"]')).toHaveCount(2)
  await page.goto(route + "&platform=iOS&engine=WebKit")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("LIFF Browser")
  await page.goto("./#compare?ids=line-in-app-browser,liff-in-app-browser")
  await expect(page.locator("table")).toContainText("WKWebView")
  await expect(page.locator("table")).toContainText("ordinary links remains unverified")
})

test("Google search and mail links have separate mobile coverage", async ({page}) => {
  const route = "./#catalog?group=in-app-browsers&platform=iOS&hostApp="
  await page.goto(route + "Google%20app")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Google app")
  await page.goto(route + "Gmail")
  await expect(page.locator(".card")).toHaveCount(0)
  await page.goto(route.replace("iOS", "Android") + "Gmail")
  await expect(page.locator(".card")).toContainText("Gmail")
})

test("mobile browser comparison preserves version and source scope", async ({page}) => {
  await page.goto("./#compare?ids=slack-in-app-browser,discord-in-app-browser,bluesky-in-app-browser")
  for (const evidence of ["Slack 22.05.20", "6 April 2026", "openBrowserAsync"]) {
    await expect(page.locator("table")).toContainText(evidence)
  }
})

test("China and mobile platform filters keep edition boundaries", async ({page}) => {
  const url = "./#catalog?group=browsers&country=China&platform="
  await page.goto(url + "HarmonyOS")
  await expect(page.locator(".card")).toHaveCount(2)
  await expect(page.locator(".card .country-flag")).toHaveCount(2)
  await page.locator(".card img").evaluateAll(images => Promise.all(images.map(i => i.decode())))
  await page.goto(url + "EMUI")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("HUAWEI Browser")
})

test("Chinese host views and provider artwork are labeled separately", async ({page}) => {
  await page.goto("./#catalog?country=China&group=in-app-browsers")
  await expect(page.locator(".card")).toHaveCount(2)
  await expect(page.locator('.card img[data-artwork="host"]')).toHaveCount(2)
  await page.goto("./#resource/arkweb")
  await expect(page.locator('.panel img[data-artwork="provider"]')).toHaveCount(1)
  await expect(page.locator(".panel")).toContainText("A separate component logo remains unverified")
  await page.goto("./#compare?ids=taobao-in-app-browser,alipay-in-app-browser")
  await expect(page.locator("table")).toContainText("2015")
  await expect(page.locator("table")).toContainText("checkout")
})

test("TV evidence survives filters, comparison and static links", async ({page}) => {
  await page.goto("./#catalog?group=device-browsers&integration=Built-in&platform=VIDAA")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Odin Browser")
  await page.goto("./#compare?ids=odin-vidaa,lg-web-browser")
  await expect(page.locator("table")).toContainText("VIDAA U8.5")
  await expect(page.locator("table")).toContainText("TV remote")
  await page.goto("./resources/odin-vidaa/")
  await expect(page.locator("main")).toContainText("Hisense U6SAU")
  await expect(page.locator("main")).toContainText("VIDAA U8.5")
})

test("TV version table scopes browser exceptions and links back to profiles", async ({page}) => {
  await page.goto("./#resource/lg-web-browser")
  await page.getByRole("link", {name:"TV engines by year"}).click()
  await expect(page.locator("tbody tr")).toHaveCount(11)
  await expect(page.locator("tr").filter({hasText:"WebKit 538.2"})).toContainText("Chromium 34")
  await page.getByRole("link",{name:"Tizen",exact:true}).click()
  await expect(page.locator("tbody tr")).toHaveCount(12)
  await page.getByRole("link",{name:"Tizen 10.0"}).click()
  await expect(page.locator("h1")).toContainText("Samsung Browser for TV")
  await page.goto("./#catalog?group=device-browsers&integration=Installable&platform=Android+TV")
  await expect(page.locator(".card")).toHaveCount(3)
  await expect(page.locator(".card")).toContainText(["HiBrowser","JioSphere","TV Bro"])
})

test("Android Automotive profiles compare parking and profile controls", async ({page}) => {
  await page.goto("./#catalog?group=device-browsers&category=Automotive&deviceMaker=Polestar&platform=Android+Automotive+OS")
  await expect(page.locator(".card")).toHaveCount(2)
  await page.locator(".card img.mark").evaluateAll(images => Promise.all(images.map(i => i.decode())))
  await page.goto("./#compare?ids=chrome-automotive,vivaldi-automotive")
  await expect(page.locator("table")).toContainText("Vehicle use")
  await expect(page.locator("table")).toContainText("profile lock")
  await expect(page.locator("table")).toContainText("audio may continue")
  await page.goto("./resources/vivaldi-automotive/")
  await expect(page.locator("main")).toContainText("only while parked")
})

test("manufacturer browser profiles distinguish historical and current evidence", async ({page}) => {
  const route = "./#catalog?group=device-browsers&category=Automotive&integration=Built-in"
  await page.goto(route)
  await expect(page.locator('.card img[data-artwork="provider"]')).toHaveCount(3)
  await page.goto(route + "&lifecycle=Historical")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("BMW ConnectedDrive Internet (2008)")
  await page.goto("./#compare?ids=tesla-model-3-browser,mbux-eqb-browser")
  await expect(page.locator("table")).toContainText("Clear Web Cache Data")
  await expect(page.locator("table")).toContainText("cannot be displayed while driving")
  await expect(page.locator("table")).toContainText("JavaScript control")
})

test("Sony console filters and Xbox comparison retain edition evidence", async ({page}) => {
  await page.goto("./#catalog?group=device-browsers&category=Gaming+Consoles&consoleType=Handheld&deviceMaker=Sony+Interactive+Entertainment")
  await expect(page.locator(".card")).toHaveCount(2)
  await page.locator("img.mark").evaluateAll(images => Promise.all(images.map(i => i.decode())))
  await page.goto("./#compare?ids=edge-xbox,ie-xbox-360")
  await expect(page.locator("table")).toContainText("Home console")
  await expect(page.locator("table")).toContainText("Historical")
  await page.goto("./resources/psp-browser/")
  await expect(page.locator("main")).toContainText("PSP-E1000")
})

test("Nintendo generation, engine and cartridge filters retain scope", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Gaming+Consoles&deviceMaker=Nintendo"
  await page.goto(url + "&engine=NetFront+Browser+NX&consoleType=Handheld")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("New Nintendo 3DS")
  await page.goto(url + "&integration=Physical+media")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Nintendo DS Browser")
  await page.goto("./#compare?ids=nintendo-3ds-browser,new-nintendo-3ds-browser,wii-u-browser")
  await expect(page.locator("table")).toContainText("AppleWebKit/536.30")
  await expect(page.locator("table")).toContainText("AppleWebKit/536.28")
})

test("XR packages preserve engine and headset scope", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=VR+%2F+AR+Browsers&platform=Magic+Leap+2"
  await page.goto(url + "&engine=Chromium")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Wolvic")
  await page.goto(url + "&engine=Gecko")
  await expect(page.locator(".card")).toHaveCount(0)
  await page.goto("./#compare?ids=firefox-reality,wolvic")
  await expect(page.locator("table")).toContainText("XR support")
  await expect(page.locator("table")).toContainText("Oculus Go controller")
})

test("headset filters, profile and comparison keep XR evidence scoped", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=VR+%2F+AR+Browsers"
  await page.goto(url + "&platform=Meta+Quest&integration=Platform+app")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Meta Quest Browser")
  await page.goto("./#resource/safari-visionos")
  await expect(page.locator("main")).toContainText("transient-pointer")
  await page.goto("./#compare?ids=meta-quest-browser,safari-visionos,edge-hololens")
  for (const evidence of ["OculusBrowser", "Look and pinch", "Edge 93"]) {
    await expect(page.locator("table")).toContainText(evidence)
  }
})

test("reader platform filters and comparison distinguish beta and historical scope", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=E-Reader+Browsers"
  await page.goto(url + "&platform=Kobo+eReader")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Kobo Web Browser")
  await page.goto("./#compare?ids=kindle-paperwhite-browser,kobo-web-browser")
  for (const value of ["E-reader features", "Article Mode", "Clara BW", "Beta Features"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("e-reader marks and reading controls survive navigation", async ({page}) => {
  await page.goto("./#catalog?group=device-browsers&category=E-Reader+Browsers")
  const marks = page.locator(".card img.mark")
  await expect(marks).toHaveCount(5)
  await marks.evaluateAll(images => Promise.all(images.map(image => image.decode())))
  await page.goto("./#resource/boox-neobrowser")
  await expect(page.locator("main")).toContainText("Dictionary")
  await page.goto("./#compare?ids=sony-reader-browser,pocketbook-browser,boox-neobrowser")
  for (const value of ["Double-tap", "hardware buttons", "Dictionary"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("Echo Show keeps the retired default separate from Silk and Fire TV", async ({page}) => {
  await page.goto("./#catalog?group=device-browsers&category=Smart+Display+Browsers&platform=Echo+Show")
  await expect(page.locator(".card")).toHaveCount(2)
  await expect(page.locator(".card").filter({hasText:"Firefox"})).toContainText("Historical")
  await page.goto("./#compare?ids=amazon-silk-echo-show,firefox-echo-show")
  for (const value of ["Web access on display", "Alexa, open Silk", "redirect browsing requests"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("smart display access limits and warnings stay on the right product", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Smart+Display+Browsers"
  await page.goto(url)
  const icons = page.locator(".card img.mark")
  await expect(icons).toHaveCount(6)
  await icons.evaluateAll(images => Promise.all(images.map(image => image.decode())))
  await page.goto(url + "&platform=Station+Duo+Max")
  await expect(page.locator(".card .advisory")).toContainText("Russian origin")
  await page.goto("./#resource/yandex-station-duo-max")
  await expect(page.locator(".panel .advisory")).toContainText("Search history")
  await page.goto("./#compare?ids=assistant-display-web,family-hub-internet,stanbyme-browser")
  for (const value of ["SafeSearch", "Samsung account", "excludes China"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("Pi desktop choices stay separate from historical Raspbian", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Single-Board+Computer+Browsers"
  await page.goto(url + "&platform=Raspberry+Pi+OS")
  await expect(page.locator(".card")).toHaveCount(2)
  await page.goto(url + "&platform=Raspbian")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Historical")
  await page.goto("./#compare?ids=chromium-raspberry-pi,firefox-raspberry-pi,epiphany-raspbian")
  for (const value of ["Browser installation", "raspi-config", "epiphany-browser"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("SBC profiles distinguish installer packages and decode local marks", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Single-Board+Computer+Browsers"
  await page.goto(url)
  const marks = page.locator(".card img.mark")
  await expect(marks).toHaveCount(8)
  await marks.evaluateAll(images => Promise.all(images.map(image => image.decode())))
  await page.goto(url + "&platform=Armbian+Debian&engine=Gecko")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Firefox ESR")
  await page.goto(url + "&platform=DietPi")
  await expect(page.locator(".card")).toHaveCount(2)
  await page.goto("./#compare?ids=chromium-armbian,firefox-esr-armbian,epiphany-armbian")
  for (const value of ["ROCK 5B", "riscv64", "epiphany-browser"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("Steam Deck filters and comparison keep package support separate", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Handheld+Device+Browsers&platform=SteamOS"
  await page.goto(url)
  await expect(page.locator(".card")).toHaveCount(3)
  await page.goto(url + "&engine=Gecko")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Firefox on Steam Deck")
  await page.goto("./#compare?ids=firefox-steam-deck,chrome-steam-deck,edge-steam-deck")
  for (const value of ["Handheld use", "Discover", "non-Steam", "Community Flatpak"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("enterprise browser filters separate mixed clients and load handheld icons", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Handheld+Device+Browsers&platform=Android"
  await page.goto(url)
  const icons = page.locator(".card img.mark")
  await expect(icons).toHaveCount(4)
  await icons.evaluateAll(images => Promise.all(images.map(image => image.decode())))
  await page.goto(url + "&handheldType=Enterprise+browser")
  await expect(page.locator(".card")).toHaveCount(3)
  await page.goto(url + "&handheldType=Web+client")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Ivanti Velocity")
  await page.goto("./#compare?ids=zebra-enterprise-browser,datalogic-enterprise-browser,honeywell-enterprise-browser")
  for (const value of ["Handheld application", "scanner", "Favorites", "portal"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("local readers keep standalone and integrated Cardputer editions distinct", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Microcontroller+Browsers&deviceMaker=M5Stack&platform=ESP32-S3"
  await page.goto(url + "&renderingMode=On+device")
  await expect(page.locator(".card")).toHaveCount(2)
  await page.goto(url + "&integration=Built-in")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("PaperOS Browser")
  await page.goto("./#compare?ids=pip-arduino,paperweb,paperos-browser")
  for (const value of ["Page processing", "joystick", "skips CSS", "redirect patterns"]) {
    await expect(page.locator("table")).toContainText(value)
  }
})

test("microcontroller filters distinguish documents from remote pixels", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Microcontroller+Browsers"
  await page.goto(url)
  const marks = page.locator(".card img.mark")
  await expect(marks).toHaveCount(6)
  await marks.evaluateAll(images => Promise.all(images.map(i => i.decode())))
  for (const [mode, platform, title] of [["Gateway+reader", "ESP32-S3", "Microbrowser"],
                                        ["Remote+display", "ESP32-P4", "Tab5 Web Display"]]) {
    await page.goto(url + "&renderingMode=" + mode + "&platform=" + platform)
    await expect(page.locator(".card")).toHaveCount(1)
    await expect(page.locator(".card")).toContainText(title)
  }
  await page.goto("./#compare?ids=babe32,microbrowser,tab5-web-display")
  for (const label of ["On device", "Gateway reader", "Remote display", "Chromium on host"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("dedicated kiosks show store artwork and visitor session controls", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Kiosk+Browsers&kioskType=Dedicated+app"
  await page.goto(url)
  const images = page.locator(".card img.mark")
  await expect(images).toHaveCount(8)
  await images.evaluateAll(items => Promise.all(items.map(i => i.decode())))
  await page.goto(url + "&platform=iPadOS")
  await expect(page.locator(".card")).toHaveCount(2)
  for (const id of ["kiosk-pro-lite", "surefox"]) {
    await expect(page.locator(`.card [data-mark="${id}"]`)).toHaveCount(1)
  }
  await page.goto("./#compare?ids=fully-kiosk-browser,kiosk-browser-lockdown,kiosk-pro-lite")
  for (const label of ["Visitor session", "Guided Access", "default launcher", "clear on reload"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("kiosk modes and managed apps retain distinct scopes on reload", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Kiosk+Browsers"
  await page.goto(url + "&kioskType=Browser+mode")
  await expect(page.locator(".card")).toHaveCount(3)
  await expect(page.locator('.card [data-mark="icab-kiosk"]')).toHaveCount(1)
  await page.goto(url + "&kioskType=Managed+web+app")
  await page.reload()
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("ChromeOS web kiosk")
  await page.goto("./#compare?ids=edge-kiosk,firefox-kiosk,chromeos-web-kiosk")
  for (const label of ["Browser mode", "Managed web app", "Assigned Access", "private window", "microphone"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("Android runtime filtering keeps the system provider separate from GeckoView", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Embedded+Runtimes&platform=Android"
  await page.goto(url)
  for (const id of ["android-system-webview", "geckoview", "tauri"]) {
    await expect(page.locator(`.card img[data-mark="${id}"]`)).toHaveCount(1)
  }
  await page.goto(url + "&runtimeType=Platform+WebView")
  await page.reload()
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Android System WebView")
  await page.goto("./#compare?ids=webview2,wkwebview,amazon-webview")
  for (const label of ["Runtime type", "Evergreen", "WKWebsiteDataStore", "Silk version"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("runtime images decode and Linux ports stay distinct from desktop frameworks", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Embedded+Runtimes"
  await page.goto(url)
  const marks = page.locator(".card img.mark")
  const seen = new Set()
  for (const [number, count] of [[1, 12], [2, 1]]) {
    await page.goto(url + "&page=" + number)
    await expect(marks).toHaveCount(count)
    const ids = await marks.evaluateAll(items => Promise.all(items.map(async i => {
      await i.decode()
      return i.dataset.mark
    })))
    ids.forEach(id => seen.add(id))
  }
  expect(seen.size).toBe(13)
  for (const id of ["webkitgtk", "ultralight", "tauri", "nwjs"]) expect(seen.has(id)).toBe(true)
  await page.goto(url + "&platform=Linux&runtimeType=Embedded+port")
  await expect(page.locator(".card")).toHaveCount(2)
  for (const port of ["WPE WebKit", "WebKitGTK"]) {
    await expect(page.locator(".card").filter({hasText:port})).toHaveCount(1)
  }
  await page.goto("./#compare?ids=cef,qt-webengine,electron")
  for (const label of ["Application framework", "Embeddable library", "Chromium baseline", "Node.js"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("WebKitGTK connects its profile to the port feed and back", async ({page}) => {
  await page.goto("./#resource/webkitgtk")
  await page.getByRole("link", {name:"Release tracker", exact:true}).first().click()
  await expect(page.locator("main article")).toContainText("WebKitGTK")
  await page.getByRole("link", {name:"WebKitGTK profile"}).click()
  await expect(page.locator("main h1")).toHaveText("WebKitGTK")
  await page.goto("./#compare?ids=webkitgtk,wpe-webkit,ultralight")
  await expect(page.locator("table")).toContainText("UltralightCore")
})

test("framework filters match the same platform and engine", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Embedded+Runtimes&runtimeType=Application+framework&platform=Linux"
  await page.goto(url + "&engine=WebKitGTK")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("Tauri")
  await expect(page.locator(".mark-credit")).toContainText("The Tauri Programme")
  await page.goto(url + "&engine=Blink")
  await expect(page.locator(".card")).toHaveCount(2)
  await expect(page.locator(".mark-credit")).toHaveCount(0)
  await page.goto("./#compare?ids=tauri,nwjs,electron")
  for (const label of ["WebView2", "Normal", "Node.js", "JavaScriptCore"]) {
    await expect(page.locator("table")).toContainText(label)
  }
  await expect(page.locator(".mark-credit")).toHaveCount(1)
})

test("Porteus browser selection and iCab mode retain their scope", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Kiosk+Browsers&kioskType=Kiosk+OS"
  for (const engine of ["Blink", "Gecko"]) {
    await page.goto(url + "&engine=" + engine)
    await expect(page.locator(".card")).toHaveCount(engine === "Blink" ? 2 : 1)
    await expect(page.locator('.card [data-mark="porteus-kiosk"]')).toHaveCount(1)
    await expect(page.locator('.card [data-mark="kioware-os"]')).toHaveCount(engine === "Blink" ? 1 : 0)
  }
  await page.goto("./#resource/icab")
  await page.locator('main a[href="#resource/icab-kiosk"]').click()
  await expect(page.locator("main")).toContainText("disable tabs")
  await page.locator('main a[href="#resource/icab"]').click()
  await expect(page.locator("main")).toContainText("iCloud")
})

test("kiosk client filters do not mix engine evidence across platforms", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Kiosk+Browsers&kioskType=Dedicated+app"
  await page.goto(url + "&platform=Windows&engine=WebView2")
  await expect(page.locator(".card")).toHaveCount(1)
  await expect(page.locator(".card")).toContainText("SiteKiosk Online")
  await page.goto(url + "&platform=Android&engine=WebView2")
  await expect(page.locator(".card")).toHaveCount(0)
  await page.goto("./#compare?ids=sitekiosk-online,kioware,surefox")
  for (const label of ["WebView2", "Chromium Embedded Framework", "turning off the screen"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("Classic kiosk evidence stays with its edition", async ({page}) => {
  await page.goto("./#compare?ids=sitekiosk-classic,sitekiosk-online,kioware-classic,kioware")
  const table = page.locator("table")
  for (const label of ["September 15, 2026", "December 31, 2030", "Internet Explorer", "WebView2"]) {
    await expect(table).toContainText(label)
  }
  await page.goto("./#resource/sitekiosk-classic")
  const mark = page.locator('main img[data-mark="sitekiosk-classic"]')
  await expect(mark).toHaveAttribute("src", /sitekiosk-classic\.png$/)
  await mark.evaluate(i => i.decode())
  expect(await mark.evaluate(i => [i.naturalWidth, i.naturalHeight])).toEqual([192, 192])
  await page.goto("./#resource/kioware-classic")
  await expect(page.locator("main")).toContainText("Historical")
  await expect(page.locator("main")).toContainText("7.6.0")
})

test("kiosk artwork spans both pages and SureFox evidence stays dated", async ({page}) => {
  const url = "./#catalog?group=device-browsers&category=Kiosk+Browsers"
  const ids = new Set()
  for (const [number, count] of [[1, 12], [2, 2]]) {
    await page.goto(url + "&page=" + number)
    const marks = page.locator(".card img.mark")
    await expect(marks).toHaveCount(count)
    const keys = await marks.evaluateAll(items => Promise.all(items.map(async i => {
      await i.decode()
      return i.dataset.mark
    })))
    keys.forEach(key => ids.add(key))
  }
  expect(ids.size).toBe(14)
  await page.goto("./#compare?ids=kioware-os,surefox")
  for (const label of ["Debian", "Chromium", "provider unverified", "iOS 2.19 notes mention WKWebView", "3.25.1"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("SureFox exposes Android WebView without matching it on Apple devices", async ({page}) => {
  const url = "./#catalog?group=device-browsers&q=SureFox&engine=Android+WebView&platform="
  await page.goto(url + "Android")
  await expect(page.locator('.card [data-mark="surefox"]')).toHaveCount(1)
  for (const platform of ["iOS", "iPadOS"]) {
    await page.goto(url + platform)
    await expect(page.locator('.card [data-mark="surefox"]')).toHaveCount(0)
  }
  await page.goto("./#resource/surefox?section=technical")
  for (const label of ["android.webkit.WebView", "Google Mobile Services", "AOSP WebView", "active provider unverified"]) {
    await expect(page.locator("main")).toContainText(label)
  }
  await expect(page.locator("main")).toContainText("3.25.1 remains unconfirmed")
})

test("SureFox policy notes do not count as verified WebKit support", async ({page}) => {
  for (const platform of ["iOS", "iPadOS"]) {
    const route = "./#catalog?group=device-browsers&q=SureFox&platform=" + platform
    await page.goto(route)
    const card = page.locator('.card [data-mark="surefox"]')
    await expect(card).toHaveCount(1)
    await page.goto(route + "&engine=WebKit")
    await expect(card).toHaveCount(0)
  }
  await page.goto("./#resource/surefox?section=technical")
  await expect(page.locator("main")).toContainText("Apple generally requires WebKit")
})

test("SureFox separates Play release notes from direct APK evidence", async ({page}) => {
  await page.goto("./#resource/surefox")
  await expect(page.locator("main")).toContainText("Google Play lists cache clearing after Android reboot")
  await expect(page.locator("main")).toContainText("Binary equivalence is unverified")
})

test("SiteKiosk Classic explains when the Windows skins clear storage", async ({page}) => {
  await page.goto("./#resource/sitekiosk-classic")
  const main = page.locator("main")
  await expect(main).toContainText("Only IE offered logout on last window close")
  await expect(main).toContainText("separate DOM storage option with restart")
  await page.goto("./#resource/sitekiosk-online")
  await expect(main).not.toContainText("Only IE offered logout on last window close")
})

test("Classic Android compatibility stays distinct from Windows support", async ({page}) => {
  await page.goto("./#resource/sitekiosk-classic")
  await expect(page.locator("main")).toContainText("up to Android 10")
  await page.goto("./#compare?ids=sitekiosk-classic,sitekiosk-online")
  for (const label of ["no further Android updates", "Windows support ends on December 31, 2030"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("Classic version notices and cleanup limits stay visible", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  await expect(page.locator("main")).toContainText("Classic 7.x defaults remain unverified")
  await page.goto("./#compare?ids=kioware-classic,kioware")
  for (const label of ["7.6.0 (December 2017)", "7.7.0 (December 2018)", "Final builds are unconfirmed"]) {
    await expect(page.locator("table")).toContainText(label)
  }
})

test("The joint KioWare release notice does not add Classic to Android", async ({page}) => {
  const route = "./#catalog?group=device-browsers&q=KioWare&platform="
  const classic = page.locator('.card [data-mark="kioware-classic"]')
  await page.goto(route + "Windows")
  await expect(classic).toHaveCount(1)
  await page.goto(route + "Android")
  await expect(classic).toHaveCount(0)
  await page.goto("./#resource/kioware-classic")
  await expect(page.locator("main")).toContainText("7.6.0 (December 2017)")
})

test("KioWare Classic cache behavior remains separate from factory settings", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  const main = page.locator("main")
  await expect(main).toContainText("Classic 7.x defaults remain unverified for Lite, Basic and Full")
  await expect(main).toContainText("also clears cookies")
  await page.goto("./#resource/kioware")
  await expect(page.locator("main h1")).toContainText("KioWare")
  await expect(main).not.toContainText("also clears cookies")
})

test("Classic trial listing identifies editions without claiming a final build", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  await expect(page.locator("main")).toContainText("7.7.0 for Lite and Basic/Full")
  await expect(page.locator("main")).toContainText("Final builds are unconfirmed")
})

test("Classic comparison qualifies the scope of the 7.2.1 fix", async ({page}) => {
  await page.goto("./#compare?ids=kioware-classic,kioware")
  const table = page.locator("table")
  await expect(table).toContainText("7.2.1 fix did not affect Lite or Basic")
  await expect(table).toContainText("7.7.0")
  await expect(table).toContainText("7.2.1")
})

test("Classic groups Basic and Full under one trial download", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  await expect(page.locator("main")).toContainText("Basic/Full shared a 14.1 MB package")
  await expect(page.locator("main")).not.toContainText("9.1 MB")
})

test("Classic signature status stays with the historical product", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  const main = page.locator("main")
  await expect(main).toContainText("Authenticode signatures remain unverified")
  await page.goto("./#resource/kioware")
  await expect(main.locator("h1")).toContainText("KioWare")
  await expect(main).not.toContainText("Authenticode signatures remain unverified")
})

test("Classic client support is scoped to the historical editions", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  const main = page.locator("main")
  await expect(main).toContainText("Lite, Basic and Full offered optional annual client support")
  await page.goto("./#resource/kioware")
  await expect(main.locator("h1")).toContainText("KioWare")
  await expect(main).not.toContainText("optional annual client support")
})

test("Classic distinguishes idle timeout and print limits from defaults", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  const main = page.locator("main")
  await expect(main).toContainText("A maximum of zero leaves a configured inactivity timer active")
  await expect(main).toContainText("default printer and can miss locked jobs")
  await expect(main).toContainText("defaults remain unverified for Lite, Basic and Full")
})

test("Classic distinguishes shared client features from Full management", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  const main = page.locator("main")
  await expect(main).toContainText("Basic and Full shared client features, including printer retraction")
  await expect(main).toContainText("Full added centralized management through KioWare Server or KioCloud")
  await expect(main).toContainText("defaults remain unverified")
})

test("Classic scopes remote monitoring to the chart and keeps model rights open", async ({page}) => {
  await page.goto("./#resource/kioware-classic")
  const main = page.locator("main")
  await expect(main).toContainText("2019 chart marks remote monitoring for Full only")
  await expect(main).toContainText("separate Remote Monitoring model remain unverified")
})

test("CrawlRoute review links to the versioned queue outside the catalog", async ({page}) => {
  await page.goto("./guide/research/collections/#crawlroute-discovery")
  await expect(page.locator("#crawlroute-discovery")).toBeVisible()
  await expect(page.getByRole("link", {name: "Browse the 102 decisions"}))
    .toHaveAttribute("href", /v1\.75\.0\/reports\/discovery\/crawlroute\.md$/)
  await expect(page.locator("body")).toContainText("Unmatched candidates")
})

test("cloud infrastructure cards and details keep the same local marks", async ({page}) => {
  const ids = ["browserbase","anchor-browser","browsercloud","steel","kernel","adscrawl","remote-browser","lexmount-browser","headlessbrowserapi","stealthbrowser","surfsky","scrapeless"]
  const seen = new Set()
  const catalog = await (await page.request.get("./downloads/catalog.json")).json()
  const cloudIds = catalog.records.filter(r => r.group === "cloud-browsers").map(r => r.id)
  for (let number = 1; number <= Math.ceil(cloudIds.length / 12); number++) {
    await page.goto("./#catalog?group=cloud-browsers&page=" + number)
    const images = page.locator(".card img.mark")
    await expect(images).toHaveCount(Math.min(12, cloudIds.length - (number - 1) * 12))
    for (const image of await images.all()) {
      await image.evaluate(el => el.decode())
      seen.add(await image.getAttribute("data-mark"))
    }
  }
  expect(seen).toEqual(new Set(cloudIds))
  for (const id of ids) {
    expect(seen.has(id)).toBe(true)
    await page.goto("./#resource/" + id)
    const image = page.locator(".panel img.mark")
    await expect(image).toHaveAttribute("data-mark", id)
    await image.evaluate(el => el.decode())
  }
})

test("agent profiles link to scoped DNA evidence with local icons", async ({page}) => {
  for (const [id, evidence] of [
    ["browser-use", "recommended migration path from"],
    ["browser-use-cloud", "Managed Chrome connection"],
    ["notte", "Local browser framework"],
    ["clawengine", "One supported OpenClaw browser option"],
    ["stagehand", "Optional hosted browser in Stagehand v4"]
  ]) {
    await page.goto("./#resource/" + id)
    const mark = page.locator('.panel img[data-mark="' + id + '"]')
    await expect(mark).toHaveAttribute("src", "assets/marks/automation/" + id + (id === "browser-use-cloud" ? ".ico" : ".png"))
    await mark.evaluate(el => el.decode())
    await page.getByRole("link", {name:"Browser DNA"}).click()
    await expect(page.locator("#dna-browser")).toHaveValue(id)
    await expect(page.locator(".panel")).toContainText(evidence)
    await expect(page.locator(".panel")).not.toContainText("is a fork of")
  }
  await page.locator(".panel").getByRole("link", {name:"Browserbase", exact:true}).click()
  await page.reload()
  await expect(page.locator("#dna-browser")).toHaveValue("browserbase")
  await expect(page.locator(".panel")).toContainText("Archived MCP server example")
})

test("published parser sample gives the HTML5 control counts", async ({page}) => {
  await page.goto("./guide/extraction/parsers/#recovering-malformed-html")
  const sample = page.locator("article pre").filter({hasText:"outside?"})
  const observation = await sample.evaluate(el => {
    const doc = new DOMParser().parseFromString(el.textContent, "text/html")
    return ["table > div", "table > tbody", "p i"].map(q => doc.querySelectorAll(q).length)
      .concat(doc.querySelector("td").textContent)
  })
  expect(observation).toEqual([0, 1, 2, "Café & 東京"])
})

test("crawler and parser profiles use local marks and link to the correct chapter", async ({page}) => {
  const tools = ["crawl4ai", "scrapling", "crawlee-python", "drissionpage", "feapder", "scrapy-redis"]
  for (const id of [...tools, "selectolax", "jsoup", "nokogiri", "goquery", "parsel"]) {
    await page.goto("./#resource/" + id)
    const panel = page.locator(".panel")
    const chapter = tools.includes(id) ? "ecosystem" : "parsers"
    await expect(panel.getByRole("link", {name:"Read the guide"})).toHaveAttribute("href",
      new RegExp("guide/extraction/" + chapter + "/$"))
    if (["scrapy-redis", "goquery", "parsel"].includes(id)) {
      await expect(panel.locator(".topic svg")).toBeVisible()
    } else {
      const mark = panel.locator('img[data-mark="' + id + '"]')
      const group = id === "drissionpage" ? "automation" : "scraping"
      await expect(mark).toHaveAttribute("src", "assets/marks/" + group + "/" + id + ".png")
      await mark.evaluate(el => el.decode())
    }
  }
})

test("local capture control distinguishes viewport, document and expanded content", async ({page}) => {
  await page.setViewportSize({width:800, height:480})
  await page.goto("./guide/preservation/screenshots/")
  await page.locator('article a[href$="examples/bookmarks.html"]').first().click()
  const height = async fullPage => (await page.screenshot({fullPage, scale:"css"})).readUInt32BE(20)
  expect(await height(false)).toBe(480)
  const collapsed = await height(true)
  await page.getByRole("button", {name:"Show 97 more"}).click()
  expect(await height(true)).toBeGreaterThan(Math.max(480, collapsed))
})

test("screenshot filters, local marks and comparison distinguish the two ScreenshotAPI services", async ({page}) => {
  const url = "./#catalog?group=research-tools&category=Screenshot+API"
  await page.goto(url)
  const icons = page.locator(".card img[data-mark]")
  await expect(icons).toHaveCount(6)
  await icons.evaluateAll(items => Promise.all(items.map(img => img.decode())))
  for (const [query, count] of [["pdfOutput=Documented",4], ["captureSchedule=External",2],
    ["captureSchedule=Built-in+%28eligible+plans%29",1]]) {
    await page.goto(url + "&" + query)
    await expect(page.locator(".card")).toHaveCount(count)
  }
  await expect(page.locator('.card img[data-mark="screenshotapi-net"]')).toHaveCount(1)
  await page.goto("./#compare?ids=screenshotapi-to,screenshotapi-net")
  const schedule = page.locator("tr").filter({hasText:"Scheduled capture"})
  await expect(schedule).toContainText("External")
  await expect(schedule).toContainText("Built-in (eligible plans)")
  await page.goto("./#resource/screenshotapi-to?section=technical")
  await expect(page.locator(".panel")).toContainText("Change detection")
})

test("visual extraction exercise preserves list membership before URL deduplication", async ({page}) => {
  await page.goto("./guide/extraction/web-data/")
  const guide = page.locator("article")
  const expected = await guide.locator("table").filter({hasText:"Distinct destinations"}).locator("tbody tr").evaluateAll(rows =>
    rows.map(row => Array.from(row.cells).slice(1).map(cell => Number(cell.innerText))))
  expect(expected).toEqual([[13,12],[110,109]])
  await guide.getByRole("link", {name:"synthetic bookmark page"}).click()
  for (const [count, unique] of expected) {
    const rows = await page.locator("ol a").evaluateAll(links =>
      links.map(link => ({list:link.closest("ol").id, url:link.href})))
    expect(rows).toHaveLength(count)
    expect(new Set(rows.map(r => r.url)).size).toBe(unique)
    expect(rows.filter(r => r.url.endsWith("/007")).map(r => r.list)).toEqual(["browsers","reading"])
    if (count === 13) await page.getByRole("button", {name:"Show 97 more"}).click()
  }
})

test("visual tasks and web APIs filter, compare and export by workflow", async ({page}) => {
  await page.goto("./#catalog?group=scraping&category=Visual+extraction")
  const icons = page.locator(".card img[data-mark]")
  await expect(icons).toHaveCount(9)
  await icons.evaluateAll(items => Promise.all(items.map(img => img.decode())))
  await page.goto("./#catalog?group=scraping&category=Web+data+API&extractionWorkflow=Search+and+extract")
  await expect(icons).toHaveCount(3)
  for (const id of ["context-dev","nimble","tavily"]) {
    await expect(page.locator('.card img[data-mark="' + id + '"]')).toHaveCount(1)
  }
  await page.goto("./#catalog?group=scraping&resultType=Rows")
  await expect(icons).toHaveCount(9)
  await page.goto("./#compare?ids=scrapegraphai-api,jina-reader")
  const flow = page.locator("tr").filter({hasText:"Extraction workflow"})
  await expect(flow).toContainText("Extraction API")
  await expect(flow).toContainText("Reader API")
  const csv = await (await page.request.get("./downloads/catalog.csv")).text()
  const row = csv.split("\n").find(line => line.startsWith('"jina-reader",'))
  expect(row).toContain('"Reader API","Page content"')
  await page.goto("./resources/parse-bot/")
  await expect(page.locator("body")).toContainText("January 15, 2027")
})

test("HTTP guide links to JSON with distinct false, null and missing values", async ({page}) => {
  await page.goto("./guide/extraction/http-data/")
  const link = page.getByRole("link", {name:"sample response", exact:true})
  const url = await link.evaluate(a => a.href)
  expect(new URL(url).origin).toBe(new URL(page.url()).origin)
  const response = await page.request.get(url)
  expect(response.status()).toBe(200)
  expect(response.headers()["content-type"]).toContain("application/json")
  const {records} = await response.json()
  expect(records).toEqual([{id:"a",active:true},{id:"b",active:false},{id:"c",active:null},{id:"d"}])
})

test("GET defaults filter HTTP clients and leave jq outside the client set", async ({page}) => {
  const url = "./#catalog?group=scraping&category=HTTP+client"
  for (const [mode, ids] of [["Opt-in", ["curl","httpx"]], ["Automatic", ["requests","aiohttp"]]]) {
    await page.goto(url + "&getRedirects=" + mode)
    await expect(page.locator(".card")).toHaveCount(2)
    for (const id of ids) await expect(page.locator('.card img[data-mark="' + id + '"]')).toHaveCount(1)
  }
  await page.goto("./#compare?ids=httpx,aiohttp,curl,requests")
  const timeouts = page.locator("tr").filter({hasText:"Default timeout policy"})
  for (const term of ["5 seconds", "300 seconds", "--max-time", "No timeout"]) {
    await expect(timeouts).toContainText(term)
  }
  for (const id of ["httpx","aiohttp","curl","jq"]) {
    await page.goto("./#resource/" + id)
    const mark = page.locator('.panel img[data-mark="' + id + '"]')
    await expect(mark).toHaveAttribute("src", new RegExp("^assets/marks/scraping/" + id + "[.](png|svg)$"))
    await mark.evaluate(img => img.decode())
    await expect(page.locator(".panel").getByText("GET redirects", {exact:true})).toHaveCount(id === "jq" ? 0 : 1)
  }
  await page.goto("./guide/extraction/http-data/#when-a-page-needs-more-work")
  await expect(page.locator("#when-a-page-needs-more-work")).toBeVisible()
})

test("glossary supports shared queries, abbreviations, reset and hidden cross-links", async ({page}) => {
  await page.goto("./#library")
  await page.getByRole("link", {name:"Browser glossary", exact:true}).first().click()
  const input = page.getByLabel("Search terms and definitions")
  const count = page.locator(".glossary-search [role=status]")
  await expect(count).toHaveText("49 of 49 terms")
  await input.fill("retrieval augmented")
  await expect(page.locator("article h3:visible")).toHaveCount(1)
  await expect(page.locator("#rag")).toBeVisible()
  await page.reload()
  await expect(input).toHaveValue("retrieval augmented")
  await input.fill("cDp")
  await expect(count).toHaveText("1 of 49 terms")
  await expect(page.locator("#cdp")).toBeVisible()
  await page.locator('article a[href="#bidi"]:visible').first().click()
  await expect(page.locator("#bidi")).toBeInViewport()
  await expect(input).toHaveValue("")
  await expect(page).toHaveURL(/glossary\/#bidi$/)
  await input.fill("no-such-term-11877")
  await expect(count).toContainText("No terms found")
  await input.press("Escape")
  await expect(page.locator("article h3:visible")).toHaveCount(49)
  await input.fill("http 429")
  await expect(page.locator("#http-429")).toBeVisible()
  await page.getByRole("button", {name:"Clear", exact:true}).filter({visible:true}).first().click()
  await expect(input).toBeFocused()
})

test("glossary navigation works on narrow screens and with scripts disabled", async ({page, browser}) => {
  await page.setViewportSize({width:375,height:700})
  await page.goto("./guide/research/glossary/")
  await page.locator('.glossary-letters a[href="#x"]').click()
  await expect(page.locator("#xpath")).toBeInViewport()
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(375)
  await page.locator("#x .glossary-back").click()
  await expect(page.locator("#browser-glossary")).toBeInViewport()
  const plain = await browser.newPage({javaScriptEnabled:false})
  try {
    await plain.goto(page.url())
    await plain.locator('article a[href="#r"]').first().click()
    await expect(plain.locator("#r")).toBeInViewport()
    await expect(plain.locator("article h3")).toHaveCount(49)
  } finally { await plain.close() }
})

test("category names and counts stay inside the sidebar at both desktop widths", async ({page}) => {
  await page.goto("./")
  const device = page.locator('aside nav a[href*="group=device-browsers"]')
  await expect(device).toBeVisible()
  await page.evaluate(() => document.fonts.ready)
  for (const selected of [false,true]) {
    if (selected) {
      await device.click()
      // Wait for the hash route to replace the sidebar before measuring its links.
      await expect(device).toHaveAttribute("aria-current","true")
    }
    for (const width of [1440,1191,1190,1024,791]) {
      await page.setViewportSize({width,height:900})
      await expect(device).toContainText("Embedded & Device Browsers")
      const overflow = await page.locator("aside nav a").evaluateAll(links => links.filter(link => {
        const counter = link.querySelector("span").getBoundingClientRect()
        const box = link.getBoundingClientRect()
        return link.scrollWidth > link.clientWidth || counter.right > box.right - 6 ||
          counter.left < link.querySelector("svg").getBoundingClientRect().right
      }).map(link => link.textContent.trim()))
      expect(overflow, "sidebar width " + width).toEqual([])
      expect(await device.evaluate(link => link.clientHeight)).toBeLessThanOrEqual(70)
    }
  }
  for (const width of [790,375,320]) {
    await page.setViewportSize({width,height:800})
    await expect(page.locator("#group")).toHaveValue("device-browsers")
    await expect(page.locator(".results > .toolbar h2")).toContainText("Embedded & Device Browsers")
    expect(await page.locator(".mobile-group").evaluate(el => el.scrollWidth <= el.clientWidth)).toBeTruthy()
  }
})

test("Release Tracker separates publisher events, archive labels and channel observations", async ({page}) => {
  await page.goto("./#ecosystem?view=releases")
  await page.getByRole("link", {name:/Product updates ·/}).click()
  const events = page.locator(".release-event")
  await expect(events).toHaveCount(12)
  await expect(page.locator(".event-results > h3")).toHaveText("164 events")
  await page.getByRole("link", {name:"Next →"}).click()
  await expect(page.locator(".event-results")).toContainText("Page 2 of")
  const filter = key => page.locator('[data-event-filter="' + key + '"]')
  await filter("product").selectOption("browserless")
  await expect(events).toHaveCount(3)
  await expect(events.first()).toContainText("Publication month 2026-12")
  await expect(events.first()).toContainText("Discovered 2026-12-30")
  await expect(events.first()).toContainText("Verified 2026-12-30")
  await filter("month").selectOption("2026-11")
  await page.reload()
  await expect(events).toHaveCount(1)
  await expect(events).toContainText("Archive addition")
  await expect(events.getByText("Official source ↗")).toHaveAttribute("href", "https://www.browserless.io/changelog/2026-11")
  await filter("kind").selectOption("security")
  await expect(page.locator(".event-results")).toContainText("No events")
  await page.getByText("Reset filters", {exact:true}).click()
  await filter("scope").selectOption("other")
  await expect(events).toHaveCount(1)
  await expect(filter("product")).toHaveValue("")
  await expect(filter("month")).toHaveValue("")
  await expect(filter("kind")).toHaveValue("")
  await expect(events).toContainText("Perplexity")
  await expect(events).not.toContainText("Archive addition")
})

test("product history opens on mobile and matches the event API", async ({page}) => {
  await page.setViewportSize({width:360,height:800})
  await page.goto("./#resource/selectolax")
  await page.locator(".panel").getByRole("link", {name:"Product updates"}).click()
  const events = page.locator(".release-event")
  await expect(events).toHaveCount(4)
  await expect(events.first()).toContainText("First PyPI upload 2026-10-22")
  await page.locator('[data-event-filter="scope"]').selectOption("versioned")
  await page.locator('[data-event-filter="kind"]').selectOption("engine")
  await expect(events).toHaveCount(1)
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360)
  const all = await (await page.request.get("./downloads/release-events.json")).json()
  const row = all.find(r => r.product === "selectolax" && r.kind === "engine")
  const api = await page.request.get("./api/v1/release-events/" + row.id + ".json")
  expect(await api.json()).toEqual(row)
  await expect(events).toContainText(row.summary)
  await expect(events.getByText("Release evidence ↗")).toHaveAttribute("href", row.evidence)
})

test("use case counts respect filters and profiles link back to full scenarios", async ({page}) => {
  await page.goto("./#catalog?group=cloud-browsers&page=2")
  const picker = page.locator(".case-picker")
  await picker.locator("summary").click()
  await expect(picker.locator("a")).toHaveCount(10)
  const cloud = picker.getByRole("link",{name:/Run remote browsers/})
  const catalog = await (await page.request.get("./downloads/catalog.json")).json()
  await expect(cloud).toContainText(String(catalog.records.filter(r => r.group === "cloud-browsers").length))
  await cloud.click()
  await expect(page).toHaveURL(/group=cloud-browsers&useCase=cloud$/)
  await page.locator('[data-act="filter"]').click()
  await expect(page.locator('select[name=useCase]')).toHaveValue("cloud")
  await page.locator('select[name=hosting]').selectOption("Self-hosted")
  await page.locator('select[name=api]').selectOption("Hosted API")
  await page.getByRole("button",{name:"Apply filters"}).click()
  await page.reload()
  await page.locator('.card a[href^="#resource/steel?"]').first().click()
  await expect(page.locator(".panel").getByText("Documentation",{exact:true})).toHaveAttribute("href","https://steel.dev/docs")
  await expect(page.locator(".profile-cases a")).toHaveCount(2)
  await page.locator(".profile-cases").getByRole("link",{name:"Run remote browsers"}).click()
  await expect(page).toHaveURL(/#catalog\?useCase=cloud$/)
  await expect(page.locator(".case-note")).toContainText("infrastructure")
  await page.locator(".chips a").filter({hasText:"Run remote browsers"}).click()
  await expect(page.locator(".case-note")).toHaveCount(0)
})

test("use case navigation fits a narrow screen and supports keyboard selection", async ({page}) => {
  await page.setViewportSize({width:320,height:640})
  await page.goto("./#catalog")
  await page.locator(".case-picker summary").press("Enter")
  const nav = page.getByRole("navigation",{name:"Browse by use case"})
  await expect(nav).toBeVisible()
  expect(await nav.evaluate(n => n.scrollWidth <= n.clientWidth && n.getBoundingClientRect().right <= innerWidth)).toBeTruthy()
  await nav.getByRole("link",{name:/Historical browsers/}).press("Enter")
  const catalog = await (await page.request.get("downloads/catalog.json")).json()
  const past = catalog.records.filter(r => ["browsers","device-browsers","in-app-browsers","antidetect"].includes(r.group)
    && r.details.lifecycle?.includes("Historical"))
  await expect(page.locator(".results > .toolbar h2")).toContainText(String(past.length))
})

test("downloads separates scheduled review reports from published records", async ({page}) => {
  await page.goto("./#downloads")
  const review = page.getByRole("region",{name:"Scheduled checks"})
  await expect(review).toContainText("manual verification")
  const base = "https://github.com/bormaxi8080/browsers-antidetect/"
  for (const [name,path] of [["Discovery runs","actions/workflows/discovery.yml"],
    ["Source checks","actions/workflows/maintenance.yml"],["Review guide","blob/main/scripts/discovery/README.md#scheduled-review"]]) {
    await expect(review.getByRole("link",{name})).toHaveAttribute("href",base+path)
  }
})

test("quality audit links to matching fields, profiles and specialties", async ({page}) => {
  await page.goto("./#quality")
  const {audit} = await (await page.request.get("./downloads/quality.json")).json()
  const section = page.getByRole("region",{name:"Field evidence summary"})
  await expect(section).toContainText("v"+audit.comparison.base+" → v"+audit.version)
  await expect(section.locator(".audit-states a")).toHaveCount(6)
  await section.locator("summary").click()
  await expect(section.locator("li a[href*='category=']")).toHaveCount(Object.keys(audit.byCategory).length)
  await section.locator(".audit-states a").filter({hasText:"Unknown"}).click()
  await page.locator('[data-act="filter"]').click()
  await page.locator('select[name="qualityField"]').selectOption("channels")
  await page.getByRole("button",{name:"Apply filters"}).click()
  await page.reload()
  const {records} = await (await page.request.get("./downloads/catalog.json")).json()
  const matches = records.filter(r => r.fieldStatus.channels === "Unknown")
  const checkResults = async () => {
    await expect(page.locator(".results > .toolbar h2 .count")).toHaveText(String(matches.length))
    const cards = page.locator(".card h3 a")
    await expect(cards.first()).toBeVisible()
    for (const name of await cards.allTextContents()) expect(matches.some(r => r.name === name)).toBeTruthy()
  }
  await checkResults()
  await page.locator(".card h3 a").first().click()
  await page.locator(".panel .audit-box summary").click()
  const channel = page.locator(".panel .audit-box li").filter({hasText:"Channels"})
  await channel.getByRole("link",{name:"Unknown"}).click()
  await expect(page).toHaveURL(/qualityField=channels&fieldStatus=Unknown/)
  await checkResults()
})

test("product background, history and alternatives preserve navigation context", async ({page}) => {
  await page.goto("./#resource/mozilla-firefox?q=firefox")
  const profile = page.getByRole("region",{name:"Product background"})
  await expect(profile).toContainText("Mozilla Foundation")
  await expect(profile).toContainText("Firefox 1.0")
  await page.setViewportSize({width:375,height:800})
  const docLabel = profile.locator("dt").filter({hasText:"Documentation"})
  expect(await docLabel.evaluate(el => el.clientHeight < 2 * parseFloat(getComputedStyle(el).lineHeight))).toBeTruthy()
  await page.setViewportSize({width:1280,height:900})
  await expect(profile.locator("a").first()).toHaveAttribute("href",/governance/)
  const nav = page.getByRole("navigation",{name:"Profile sections"})
  await nav.getByText("History").click()
  await page.reload()
  await expect(nav.locator("[aria-current]")).toHaveText("History")
  await expect(page.locator(".edit-log")).toContainText("Product background · Developer")
  await nav.getByText("Overview").click()
  const alternatives = page.getByRole("region",{name:"Alternatives to compare"})
  await alternatives.getByText("Compare with Google Chrome").click()
  await expect(page.locator(".compare-view")).toContainText("Google Chrome")
  await expect(page.locator(".compare-view")).toContainText("Mozilla Firefox")
  await page.goto("./#resource/mozilla-firefox?q=firefox&section=history")
  await page.getByText("Back to catalog").click()
  await expect(page).toHaveURL(/#catalog\?q=firefox$/)
})

test("static profile and API share attributed ownership without scripts", async ({browser,baseURL}) => {
  const page = await browser.newPage({javaScriptEnabled:false,baseURL,viewport:{width:375,height:850}})
  try {
    const data = await (await page.request.get("./api/v1/products/dia.json")).json()
    await page.goto("./resources/dia/")
    await expect(page.locator("main")).toContainText(data.profileFacts.Owner.value)
    await expect(page.locator("main")).toContainText(data.profileFacts.Owner.scope)
    await expect(page.locator("main")).toContainText("Profile history")
    await expect(page.locator("main a").filter({hasText:"Source"}).first()).toBeVisible()
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
  } finally { await page.close() }
})

test("pricing links, combined filters and shared product views", async ({page}) => {
  await page.setViewportSize({width:375,height:800})
  await page.goto("./#catalog")
  await page.locator(".pricing-mobile").click()
  await expect(page.locator("h1")).toHaveText("Pricing & access")
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
  await page.getByRole("link",{name:/No registration required/}).click()
  await page.locator('[data-act="filter"]').click()
  await page.locator('select[name="card"]').selectOption("Not required")
  await page.getByRole("button",{name:"Apply filters"}).click()
  await page.reload()
  await expect(page.locator(".card h3")).toHaveCount(1)
  await page.locator(".card h3 a").click()
  await page.locator(".profile-sections").getByText("Pricing").click()
  await page.reload()
  await expect(page.locator(".offer").first()).toContainText("Matches filters")
  await expect(page.locator(".offer").last()).toContainText("EUR 59 / month")
  await expect(page.locator(".offer a").first()).toHaveAttribute("href","https://kameleo.io/pricing")
  await page.goto("./#compare?ids=firecrawl,tavily")
  await expect(page.locator("tr").filter({hasText:"Pricing & access"})).toContainText("USD 0.008 / credit")
})

test("access terms on permanent pages keep account citations and price scope", async ({page}) => {
  await page.goto("./resources/mozilla-firefox/")
  await expect(page.getByText("Account policy",{exact:true})).toHaveAttribute("href","https://www.mozilla.org/en-GB/privacy/faq/")
  await page.goto("./resources/browserless/")
  await expect(page.locator("main")).toContainText("USD 25 / month billed annually")
})

for (const colorScheme of ["light","dark"]) {
  test("mobile artwork and badge navigation in " + colorScheme, async ({page}) => {
    await page.setViewportSize({width:320,height:720})
    await page.emulateMedia({colorScheme})
    await page.goto("./#quality")
    const nav = page.getByRole("navigation",{name:"Artwork and badges"})
    await expect(nav.locator("a")).toHaveCount(5)
    await nav.getByText("Topic symbol").click()
    await expect(page.locator(".card .topic").first()).toBeVisible()
    await expect(page.locator(".card img.mark")).toHaveCount(0)
    for (const [key,width] of [["bing",144],["mojeek",156],["wii-u-browser",0],["steel",0]]) {
      await page.goto("./#resource/"+key)
      const panel = page.locator(".panel")
      await expect(panel.locator("img.mark")).toHaveAttribute("src",new RegExp("/"+key+"[.]"))
      if (width) expect(await panel.locator("img.mark").evaluate(async img => {
        await img.decode()
        return img.naturalWidth
      })).toBe(width)
      if (key === "wii-u-browser") await expect(panel.locator(".country-note")).toContainText("Japan")
      if (key === "steel") await expect(panel.locator(".platforms").first()).toContainText("Docker")
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320)
    }
  })
}

test("follow Arc through its developer to the acquisition and back", async ({page}) => {
  await page.goto("./#resource/arc")
  await page.locator(".org-links a").click()
  const org = page.locator(".organizations")
  await expect(org.locator("h3").first()).toContainText("The Browser Company")
  await expect(org.locator(".control-history time")).toHaveText(["2025-10-20","2025-09-04"])
  await org.locator("dd a").filter({hasText:"Atlassian Corporation"}).click()
  await page.reload()
  await expect(org.locator("h3").first()).toHaveText("Atlassian Corporation")
  await expect(org.locator("dl")).toContainText("Delaware")
  await org.getByRole("link",{name:"Dia",exact:true}).click()
  await expect(page.locator("h1")).toHaveText("Dia")
})

test("ownership timeline and collaborators fit narrow screens", async ({page}) => {
  await page.setViewportSize({width:320,height:740})
  await page.emulateMedia({colorScheme:"dark"})
  await page.goto("./#ecosystem?view=ownership")
  const org = page.locator(".organizations")
  await expect(org.locator(".control-history time")).toHaveCount(5)
  await org.getByRole("link",{name:"Mullvad VPN AB"}).click()
  await expect(org.locator("dl")).toContainText("Amagicom AB")
  await expect(org.locator("dl")).not.toContainText("Tor Project")
  await expect(org.locator(".control-history time")).toHaveCount(0)
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320)
  await org.getByRole("link",{name:"Mullvad Browser"}).click()
  await expect(page.locator(".org-links a")).toHaveCount(2)
  await page.goto("./#ecosystem?view=ownership&company=constructor")
  await expect(page.locator("main")).toContainText("Unknown organization")
})

test("DNA history preserves filters and separates corporate events from code ancestry", async ({page}) => {
  await page.goto("./#ecosystem?view=dna&browser=arc")
  await expect(page.locator(".panel")).toContainText("Atlassian Corporation")
  await expect(page.locator(".panel")).toContainText("recommended replacement for")
  await page.locator(".dna-options summary").click()
  await page.selectOption("#dna-filters [name=developer]","The Browser Company of New York Inc.")
  await page.selectOption("#dna-filters [name=period]","2025")
  await page.locator("#dna-filters button").click()
  await expect(page.locator("#dna-browser option")).toHaveCount(2)
  await page.getByRole("link",{name:"Event history",exact:true}).click()
  await page.reload()
  await expect(page.locator(".panel time")).toHaveText(["2025-09-04","2025-10-20"])
  await page.locator(".panel").getByRole("link",{name:"Dia",exact:true}).first().click()
  await expect(page.locator("#dna-browser")).toHaveValue("dia")
  await expect(page.locator("#dna-filters [name=period]")).toHaveValue("2025")
})

test("mobile DNA filters, empty state and runtime reverse links", async ({page}) => {
  await page.setViewportSize({width:320,height:740})
  await page.emulateMedia({colorScheme:"dark"})
  await page.goto("./#ecosystem?view=dna&engine=Blink&runtime=SpiderMonkey")
  await expect(page.locator("main")).toContainText("No profiles match")
  await page.getByText("Reset DNA filters").click()
  await page.selectOption("#dna-browser","google-chrome")
  await expect(page.locator(".panel")).toContainText("iOS edition only")
  await page.locator(".panel").getByRole("link",{name:"V8",exact:true}).click()
  await expect(page.locator("#dna-browser")).toHaveValue("v8")
  await expect(page.locator(".panel")).toContainText("uses the JavaScript runtime")
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320)
})

test("graveyard filters connect product, ownership history and DNA", async ({page}) => {
  await page.goto("./#resource/arc")
  await page.getByText("Browser graveyard · Arc for macOS and Windows").click()
  await expect(page.locator(".archive-list article")).toHaveCount(1)
  await page.getByText("Related events",{exact:true}).click()
  await expect(page.locator(".timeline li")).toHaveCount(3)
  await expect(page.locator(".timeline")).toContainText("Acquisition closed")
  await page.locator("#timeline-year").selectOption("2026")
  await page.reload()
  await expect(page.locator(".timeline li")).toHaveCount(1)
  await page.locator(".timeline").getByText(/Related history/).click()
  await page.locator(".archive-list").getByText("Browser DNA").click()
  await expect(page.locator("#dna-browser")).toHaveValue("arc")
})

test("mobile graveyard separates legacy engines and browser wars", async ({page}) => {
  await page.setViewportSize({width:320,height:740})
  await page.emulateMedia({colorScheme:"dark"})
  await page.goto("./#ecosystem?view=graveyard")
  await page.getByLabel("Historical engine").selectOption("Gecko")
  await page.reload()
  await expect(page.locator(".archive-list article")).toHaveCount(3)
  await expect(page.locator(".archive-list")).toContainText("Camino")
  await page.getByLabel("Transition type").selectOption("Engine transition")
  await expect(page.locator("main")).toContainText("No transitions match")
  await page.getByText("All transitions",{exact:true}).click()
  await page.getByLabel("Historical engine").selectOption("Presto")
  await expect(page.locator(".archive-list article")).toHaveCount(1)
  await expect(page.locator(".archive-list")).toContainText("Opera")
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320)
  await page.getByText("Browser wars",{exact:true}).click()
  await expect(page.locator(".timeline")).toContainText("Microsoft suit")
  await page.getByText("1990s",{exact:true}).click()
  await expect(page.locator(".timeline li")).toHaveCount(2)
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320)
})

test("channel filters isolate architecture and keep archives and syndication", async ({page}) => {
  await page.goto("./#ecosystem?view=releases")
  const filter = key => page.locator('[data-event-filter="'+key+'"]')
  await filter("browser").selectOption("microsoft-edge")
  await filter("channel").selectOption("Dev")
  await filter("platform").selectOption("Linux x64")
  await page.reload()
  await expect(page.locator("main article")).toHaveCount(1)
  await expect(page.locator("main article")).toContainText("Edge · Dev · Linux x64")
  await page.locator(".channel-history summary").click()
  await expect(page.locator(".channel-history")).toContainText("Edge · Dev · Linux x64")
  await expect(page.locator(".channel-history")).not.toContainText("Windows")
  await expect(page.locator(".channel-history a").first()).toHaveAttribute("href",/channel-archive/)
  for (const name of ["RSS","Atom"]) await expect(page.getByRole("link",{name,exact:true})).toBeVisible()
  await filter("channel").selectOption("Nightly")
  await expect(page.locator("main")).toContainText("No channels match")
})

test("mobile release calendar retains exact dates and clears invalid day filters", async ({page}) => {
  await page.setViewportSize({width:320,height:740})
  await page.emulateMedia({colorScheme:"dark"})
  await page.goto("./#ecosystem?view=releases")
  await page.getByRole("link",{name:"Calendar",exact:true}).click()
  await page.getByLabel("Publication month").selectOption("2026-10")
  await page.getByLabel("Calendar product").selectOption("kernel")
  await page.locator(".release-month a").filter({hasText:"16"}).first().click()
  await page.reload()
  await expect(page.locator(".calendar-agenda article")).toHaveCount(1)
  await expect(page.locator(".calendar-agenda")).toContainText("API key policies")
  await expect(page.locator(".calendar-agenda time")).toHaveText("2026-10-16")
  await expect(page.getByText("Download full calendar (ICS)")).toHaveAttribute("href","downloads/releases.ics")
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320)
  await page.getByLabel("Publication month").selectOption("2026-12")
  await expect(page).not.toHaveURL(/day=/)
  await expect(page.locator(".calendar-agenda")).toContainText("2026-12-17")
})

test("BSD platforms and the Camino archive lead to standalone profiles", async ({page}) => {
  await page.goto("./#catalog?group=browsers&platform=BSD")
  await expect(page.locator(".card h3")).toContainText([/Dillo/, /Luakit/i])
  await page.locator(".card h3 a").filter({hasText:"Dillo"}).click()
  await expect(page.locator(".panel .platforms").first()).toContainText("BSD")
  await page.goto("./#resource/camino")
  await expect(page.locator(".panel .life-note")).toContainText("2013")
  await page.getByText("Browser graveyard · Camino for Mac").click()
  await expect(page.locator(".archive-list article")).toHaveCount(1)
  await expect(page.locator(".archive-list")).toContainText("Camino for Mac")
})

test("manifest filters and IDs resolve one host at a time", async ({page}) => {
  const id = "mpiodijhokgodhhofbcjdecpffjipkle"
  await page.goto("./#catalog?group=extensions&host=Firefox&manifest=MV3&q=" + id)
  await expect(page.locator(".card")).toHaveCount(0)
  await page.goto("./#catalog?group=extensions&host=Chrome&manifest=MV3&q=" + id)
  await expect(page.locator(".card h3")).toHaveText("SingleFile")
  await page.locator(".card h3 a").click()
  const table = page.getByRole("region",{name:"Package comparison"})
  await expect(table.locator("thead th").nth(1)).toContainText("MV3")
  await expect(table.locator("thead th").nth(2)).toContainText("MV2")
  await expect(table.getByRole("link",{name:"Privacy policy"})).toHaveCount(2)
  await expect(table).toContainText("<all_urls>")
  await page.setViewportSize({width:375,height:812})
  await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(375)
  await page.goto("./resources/single-file/")
  await expect(page.locator("main")).toContainText(id)
  await expect(page.locator("main")).toContainText("Firefox · 1.52.0 · MV2")
})

test("extension comparison keeps unreviewed hosts distinct", async ({page}) => {
  await page.goto("./#compare?ids=single-file,sidebery")
  const region = page.getByRole("region",{name:"Comparison"})
  const chrome = region.getByRole("row").filter({hasText:"Chrome package"})
  await expect(chrome.locator("td").last()).toHaveText("Not verified")
  await expect(region).toContainText("Firefox package")
  await expect(region.getByRole("link",{name:"GitHub",exact:false}).first()).toBeVisible()
})

test("automation profiles link to compatible execution choices", async ({page}) => {
  await page.goto("./#resource/moon?section=technical")
  await page.locator(".automation-configs").getByRole("link",{name:"WebDriver",exact:true}).click()
  await expect(page.locator(".card h3")).toContainText([/Moon/,/Selenium Grid/])
  await expect(page.locator(".card")).not.toContainText([/BrowserStack/])
  await page.goto("./#compare?ids=moon,browsercat,playwright-python")
  const row = page.locator("tr").filter({hasText:"Execution · compatibility"})
  await expect(row.locator("td")).toContainText(["Self-hosted","Hosted","Local"])
  await page.goto("./resources/cloudflare-browser/")
  await expect(page.locator("main")).toContainText("Playwright, Puppeteer")
})

test("research library keeps filters and links complete citations", async ({page}) => {
  await page.setViewportSize({width:375,height:812})
  await page.goto("./#library?view=papers")
  await page.getByLabel("Available material").selectOption({label:"Dataset"})
  await page.getByRole("combobox",{name:"Year",exact:true}).selectOption("2025")
  await page.getByRole("searchbox").fill("10.56553/popets-2025-0038")
  await expect(page.locator(".paper")).toHaveCount(1)
  await page.locator(".paper").click()
  await expect(page.locator(".research-note")).toContainText("8,400")
  await expect(page.locator(".research-note a").filter({hasText:"Dataset"})).toHaveAttribute("href",/aberke/)
  await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(375)
  await page.getByText("Back to publications").click()
  await page.reload()
  await expect(page.locator(".paper")).toHaveCount(1)
  await expect(page.getByRole("combobox",{name:"Year",exact:true})).toHaveValue("2025")
  await expect(page.getByRole("link",{name:"CSL JSON"})).toHaveAttribute("href","downloads/references.csl.json")
  await page.goto("./resources/popets-2025-0038/")
  await expect(page.locator("main")).toContainText("10.56553/popets-2025-0038")
  await page.goto("./#resource/amiunique")
  await page.locator('a[href="#resource/popets-2025-0038?section=research"]').click()
  await expect(page.locator(".research-note")).toContainText("Limitations")
})

test("external sources filter, search and return to the same review", async ({page}) => {
  await page.goto("./#library")
  await page.getByRole("link",{name:"External sources"}).click()
  const cards = page.locator(".source-review")
  await expect(cards).toHaveCount(6)
  await expect(cards.locator("li")).toHaveCount(36)
  await expect.poll(() => cards.locator("img").evaluateAll(images => images.every(i => i.naturalWidth > 0))).toBe(true)
  await page.locator('[data-paper="decision"]').selectOption("added")
  await expect(cards.locator("li")).toHaveCount(7)
  await page.locator("#query").fill("Lighthouse")
  await cards.getByRole("link",{name:"Catalog record · Lighthouse",exact:true}).click()
  await page.getByRole("link",{name:"Back to sources"}).click()
  await expect(page.locator("#query")).toHaveValue("Lighthouse")
  await expect(page.locator('[data-paper="decision"]')).toHaveValue("added")
  await page.getByRole("link",{name:"Reset filters"}).click()
  await page.locator("#query").fill("nightwatch")
  await expect(cards.locator("li")).toHaveCount(1)
  await expect(cards.locator("li strong")).toHaveText("excluded")
  await expect(cards.locator('a[href^="#resource"]')).toHaveCount(0)
  await page.setViewportSize({width:360,height:740})
  await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360)
})

test("privacy evidence scopes, historical fixes, isolated lab results and API", async ({page}) => {
  await page.goto("./#library?view=privacy")
  const cards = page.locator(".evidence-card")
  await expect(cards).toHaveCount(12)
  await page.locator("#query").fill("CVE-2024-9680")
  await expect(cards).toHaveCount(1)
  await expect(cards).toContainText("128.3.1")
  await cards.locator("h3 a").click()
  await expect(page.locator(".finding").first()).toContainText("131.0.2")
  await page.getByText("Back to evidence").click()
  await expect(page.locator("#query")).toHaveValue("CVE-2024-9680")
  await page.goto("./#library?view=privacy&topic=Signature&platform=Firefox")
  await expect(cards).toHaveCount(9)
  await page.locator("#query").fill("expired chain")
  await expect(cards).toHaveCount(1)
  await page.setViewportSize({width:360,height:740})
  await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360)
  await page.getByText("Lab observations",{exact:true}).click()
  await expect(cards).toContainText("Tampermonkey")
  await cards.locator("h3 a").click()
  await expect(page.locator("details[open] .finding")).toContainText("blocked connection")
  const api = await (await page.request.get("./api/v1/products/wayback-machine.json")).json()
  const rows = await (await page.request.get("./downloads/privacy.json")).json()
  expect(rows.filter(r => r.product === api.id).map(({product,...item}) => item)).toEqual(api.privacyEvidence)
})

test("database downloads and reversible release membership", async ({page}) => {
  await page.goto("./#downloads")
  await page.locator('main a[href="#database"]').click()
  await expect(page.locator(".database h1")).toHaveText("Browser Intelligence Database")
  await expect(page.locator(".snapshot-total")).toContainText("418 →")
  await expect.poll(() => page.locator(".database .files img").evaluateAll(images =>
    images.length === 2 && images.every(i => i.naturalWidth > 0))).toBe(true)
  await page.locator('[data-snapshot="from"]').selectOption("1.99.0")
  await expect(page.locator(".snapshot-total")).toContainText("546 →")
  await page.locator('[data-snapshot="to"]').selectOption("1.98.0")
  await expect(page.locator(".snapshot-total")).toContainText("0 added · 2 removed")
  await page.reload()
  await expect(page.locator(".database .row")).toHaveCount(2)
  await page.setViewportSize({width:360,height:740})
  await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360)
  await page.locator('[data-snapshot="from"]').selectOption("1.98.0")
  await expect(page.locator(".database")).toContainText("same IDs")
  const db = await (await page.request.get("./api/v2/catalog.sqlite")).body()
  expect(db.subarray(0,15).toString()).toBe("SQLite format 3")
})

test("research dashboard links tasks, products and quality filters", async ({page}) => {
  await page.goto("./#library")
  await page.getByRole("link",{name:"Research Dashboard"}).click()
  const register = await (await page.request.get("./downloads/backlog.json")).json()
  await expect(page.locator(".research-stats strong").first()).toHaveText(String(register.pending))
  await page.locator(".trend summary").click()
  await expect(page.locator(".trend meter")).toHaveCount(6)
  await page.locator("#query").fill("B1305")
  await expect(page.locator(".task")).toHaveCount(1)
  await expect(page.locator(".task")).toContainText("2027-01-16")
  await page.locator('.task a[href^="#resource/parse-bot"]').click()
  await page.getByRole("link",{name:"Back to research"}).click()
  await expect(page.locator("#query")).toHaveValue("B1305")
  await page.locator("#query").fill("Madify")
  await page.locator('[data-task="kind"]').selectOption("lab")
  await expect(page).toHaveURL(/kind=lab/)
  await page.reload()
  await expect(page.locator(".task").first()).toContainText("Lab work")
  await page.setViewportSize({width:360,height:740})
  await page.locator(".trend summary").click()
  await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360)
  await page.getByRole("link",{name:/Missing artwork/}).click()
  await expect(page).toHaveURL(/researchGap=Missing/)
  await expect(page.locator(".results .toolbar h2").first()).toContainText("28")
  await page.goto("./#resource/madify")
  await page.getByRole("link",{name:/Research tasks/}).click()
  await expect(page.locator(".task").first()).toContainText("Madify")
  await page.locator("#query").fill("<img src=x>")
  await expect(page.locator("#results")).toContainText("No tasks match")
  await expect(page.locator("img[src=x]")).toHaveCount(0)
})

test("profile coverage, project links and edition evidence", async ({page}) => {
  await page.goto("./#resource/falkon")
  await expect(page.locator(".identity")).toContainText("QupZilla")
  await expect(page.locator(".profile-coverage meter")).toBeVisible()
  await expect(page.getByRole("link", {name:"GitLab",exact:true}).first()).toHaveAttribute("href", /invent.kde.org/)
  await page.goto("./#resource/google-chrome?section=releases")
  const channels = page.getByRole("region", {name:"Channel observations"})
  await expect(channels).toContainText("Stable")
  await expect(channels).toContainText("Checked")
  await page.goto("./#resource/vieb?section=releases")
  await expect(page.locator(".identity a").first()).toHaveAttribute("href", /releases\/tag\//)
  await page.goto("./#resource/helium?section=privacy")
  await expect(page.locator(".identity")).toContainText("Privacy notice")
  await page.goto("./resources/falkon/")
  await expect(page.locator("meter").first()).toBeVisible()
  await expect(page.locator("body")).toContainText("QupZilla")
})

test("Compare 2.0 preserves scoped editions, differences, citations and named sets", async ({page}) => {
  await page.goto("./#compare?ids=google-chrome,mozilla-firefox&q=private")
  const table = page.locator(".compare-view table")
  const row = name => table.locator("tbody tr").filter({has:page.getByRole("rowheader",{name,exact:true})})
  await page.getByLabel("Hide empty rows").check()
  await expect(table.getByText("Extension browsers")).toBeHidden()
  await page.getByLabel("Edition for Google Chrome").selectOption({label:"iOS · Unknown engine · Unknown runtime"})
  await page.getByLabel("Edition for Mozilla Firefox").selectOption({label:"Linux · Gecko · SpiderMonkey"})
  await expect(row("Status")).toBeVisible()
  await page.getByLabel("Differences only").check()
  await expect(table.getByText("Status",{exact:true})).toBeHidden()
  const engine = table.locator("tr").filter({hasText:"Engine notes"})
  await expect(engine.locator("td").first()).toContainText("Unknown engine")
  await expect(engine.locator("td").last()).toContainText("Gecko")
  await expect(engine.locator("small")).toHaveText("Different")
  await expect(engine.locator("td a").first()).toHaveAttribute("href",/^https:/)
  await page.getByLabel("Set name").fill("Mobile vs Linux")
  await page.getByText("Save set",{exact:true}).click()
  const first = page.getByRole("link",{name:"Mobile vs Linux"})
  expect(await first.getAttribute("href")).not.toContain("private")
  await page.getByLabel("Differences only").uncheck()
  await page.getByLabel("Set name").fill("Full table")
  await page.getByText("Save set",{exact:true}).click()
  await page.goto("./#compare")
  await page.reload()
  await first.click()
  await expect(page.getByLabel("Differences only")).toBeChecked()
  await expect(page.getByLabel("Edition for Mozilla Firefox")).toHaveValue(/Linux/)
  await page.getByLabel("Delete set Full table").click()
  await expect(first).toBeVisible()
  await expect(page.getByRole("link",{name:"Full table"})).toHaveCount(0)
  for (const format of ["Markdown","CSV"]) {
    await page.getByLabel("Export results").click()
    const ready = page.waitForEvent("download")
    await page.getByText("Download "+format,{exact:true}).click()
    const text = await (await import("node:fs/promises")).readFile(await (await ready).path(),"utf8")
    expect(text).toContain("Linux · Gecko")
    expect(text).toContain("https://")
    expect(text).not.toContain("Extension browsers")
    expect(text).not.toContain("Mobile vs Linux")
  }
})

test("four-column comparison stays scrollable on mobile and expands for PDF", async ({page}) => {
  await page.setViewportSize({width:1280,height:820})
  await page.goto("./#compare?ids=google-chrome,mozilla-firefox,brave,waterfox,arc")
  const selectors = page.locator(".compare-view thead select")
  await expect(selectors).toHaveCount(4)
  await page.evaluate(() => document.fonts.ready)
  const heights = await selectors.evaluateAll(nodes => nodes.map(el => el.getBoundingClientRect().top))
  expect(Math.max(...heights) - Math.min(...heights)).toBeLessThan(2)
  await page.setViewportSize({width:375,height:812})
  const region = page.getByRole("region",{name:"Comparison",exact:true})
  await expect(region.locator("thead th")).toHaveCount(5)
  await expect(region.locator("thead th").last()).toHaveCSS("position","sticky")
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(375)
  await page.emulateMedia({media:"print"})
  await expect(region).toHaveCSS("max-height","none")
  await expect(page.locator("#save-set")).toBeHidden()
  const pdf = await page.pdf({preferCSSPageSize:true})
  expect(pdf.subarray(0,4).toString()).toBe("%PDF")
})

test("curated lists use canonical records, dated criteria and distinct share cards", async ({page}) => {
  const lists = await (await page.request.get("./downloads/collections.json")).json()
  const sitemap = await (await page.request.get("./sitemap.xml")).text()
  const pictures = new Set()
  await page.goto("./")
  await page.locator('aside a[href="collections/"]').click()
  await expect(page.locator("main article")).toHaveCount(lists.length)
  for (const list of lists) {
    const path = "collections/"+list.slug+"/"
    const canonical = "https://browsers.osintech.dev/"+path
    expect(sitemap).toContain(canonical)
    const html = await (await page.request.get("./"+path)).text()
    expect(html).toContain('rel="canonical" href="'+canonical+'"')
    expect(html).toContain('property="og:image" content="'+canonical+'preview.png"')
    expect(html).toContain(list.reviewed)
    expect(html).toContain("Selection criteria")
    const schema = JSON.parse(html.match(/<script type="application\/ld\+json">(.+?)<\/script>/)[1])
    expect(schema.mainEntity.itemListElement.map(i => i.url)).toEqual(list.items.map(id =>
      "https://browsers.osintech.dev/resources/"+id+"/"))
    const image = await (await page.request.get("./"+path+"preview.png")).body()
    expect([image.readUInt32BE(16),image.readUInt32BE(20)]).toEqual([1200,630])
    pictures.add((await import("node:crypto")).createHash("sha256").update(image).digest("hex"))
  }
  expect(pictures.size).toBe(lists.length)
})

test("mobile static collections keep artwork, warning labels and backlinks without JavaScript", async ({browser,baseURL}) => {
  const page = await browser.newPage({baseURL, javaScriptEnabled:false, viewport:{width:375,height:812}})
  try {
    await page.goto("./collections/historical-browsers/")
    await expect(page.locator("article .life-label").filter({hasText:"Historical"})).toHaveCount(4)
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(375)
    await page.goto("./collections/osint-research-toolkit/")
    await expect(page.locator("article").filter({hasText:"Yandex Browser"}).first()).toContainText("Sensitive use warning")
    await page.goto("./collections/open-source-browsers/")
    await expect(page.locator('img[src$="/qutebrowser.svg"]')).toBeVisible()
    await page.getByRole("link",{name:"qutebrowser",exact:true}).click()
    await expect(page.getByRole("link",{name:"Open Source Browsers",exact:true})).toBeVisible()
  } finally {
    await page.close()
  }
})
