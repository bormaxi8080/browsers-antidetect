import {test,expect} from "@playwright/test"

test("local world map retains evidence and links to products and companies",async ({page})=>{
  const remote = []
  page.on("request",req=>{if (!req.url().startsWith("http://127.0.0.1")) remote.push(req.url())})
  await page.goto("./#ecosystem?view=world")
  await expect(page.locator(".world h3")).toContainText("All countries")
  await page.getByText("Zoom to Europe").click()
  await expect(page.locator(".world>svg")).toHaveAttribute("viewBox",/^460/)
  await page.locator(".world>svg a[aria-label^='Iceland']").locator("circle").click()
  await expect(page.locator(".world h3")).toContainText("Iceland")
  await expect(page.locator(".world-cards")).toContainText("Regional presence")
  await expect(page.locator(".world-cards a").first()).toHaveAttribute("href","#resource/vivaldi")
  await expect(page.locator(".world-cards a").last()).toHaveAttribute("href",/^https:/)
  await page.locator('[data-world="basis"]').selectOption("Parent registration")
  await expect(page.locator(".world-cards")).toContainText("Alphabet Inc.")
  await page.reload()
  await expect(page.locator('[data-world="basis"]')).toHaveValue("Parent registration")
  await page.locator('.world-cards a[href*="company=alphabet"]').first().click()
  await expect(page.locator(".organizations")).toContainText("Alphabet Inc.")
  expect(remote).toEqual([])
})

test("historical map filters fit a phone and handle no matching evidence",async ({page})=>{
  await page.setViewportSize({width:360,height:820})
  await page.goto("./#ecosystem?view=world&kind=browsers&past=1")
  await expect(page.locator(".world-cards article").first()).toContainText("Historical")
  await expect.poll(()=>page.evaluate(()=>document.documentElement.scrollWidth)).toBeLessThanOrEqual(360)
  await page.locator('[data-world="basis"]').selectOption("Regional presence")
  await expect(page.locator(".world-cards")).toContainText("No matching records")
  await page.goto("./#ecosystem?view=world&place=constructor")
  await expect(page.locator(".world h3")).toContainText("All countries")
})
