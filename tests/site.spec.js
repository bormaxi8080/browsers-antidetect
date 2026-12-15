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
