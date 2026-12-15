import {test, expect} from "@playwright/test"

test("search, open, save, reload and follow the guide link", async ({page}) => {
  const errors = []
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
  await page.reload()
  await expect(page.getByRole("button", {name:"Unsave Kameleo"})).toBeVisible()
  await page.getByRole("link", {name:"Read the guide"}).click()
  await expect(page).toHaveURL(/browsers-antidetect\/guide\/antidetect\//)
  await page.getByRole("link", {name:"← Catalog"}).click()
  await page.getByRole("link", {name:"Saved resources"}).click()
  await expect(page.locator(".card")).toHaveCount(1)
  expect(errors).toEqual([])
})

test("article search links to the matching section", async ({page}) => {
  await page.goto("./#library?q=Wilson")
  await page.locator(".item").filter({hasText:"observable"}).first().click()
  await expect(page).toHaveURL(/measurement\/#/)
  expect(await page.evaluate(() => !!document.querySelector(":target"))).toBe(true)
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
  await page.getByText("Timeline",{exact:true}).click()
  await page.getByText("2000s",{exact:true}).click()
  await expect(page.locator(".timeline")).toContainText("Firefox 1.0")
  await page.getByText("Statistics",{exact:true}).click()
  await page.locator(".bar").filter({hasText:"Antidetect"}).click()
  await expect(page.locator(".results > .toolbar h2")).toContainText("Antidetect")
})
