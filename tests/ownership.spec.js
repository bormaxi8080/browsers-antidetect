import {test,expect} from "@playwright/test"

test("ownership directory shows local icons and precise corporate evidence",async ({page})=>{
  await page.setViewportSize({width:320,height:800})
  await page.goto("./#ecosystem?view=ownership")
  const org=page.locator(".organizations")
  const icons=org.locator(".org-grid img")
  await expect(org.locator(".org-grid li")).toHaveCount(12)
  await expect(icons).toHaveCount(8)
  await icons.evaluateAll(images=>Promise.all(images.map(i=>i.decode())))
  expect(await page.evaluate(()=>document.documentElement.scrollWidth)).toBeLessThanOrEqual(320)
  await org.locator(".org-grid").getByText("Atlassian Corporation").click()
  await expect(org.locator(".milestones time")).toHaveText(["2025-10-20","2025-09-04","2022-09-30"])
  await expect(org.locator(".milestones")).toContainText("USD 488.3 million")
  await expect(org.locator(".milestones")).toContainText("USD 610 million")
  await expect(org.locator(".control-history time")).toHaveCount(2)
  await page.goto("./#ecosystem?view=ownership&company=amagicom")
  await expect(org.locator(".milestones")).toContainText("VPN operations")
  await expect(org.locator(".control-history")).toHaveCount(0)
})

test("infrastructure and extension roles link back to each profile",async ({page})=>{
  for(const [company,product] of [["mozilla-corporation","facebook-container"],["microsoft","playwright"],
    ["cloudflare","cloudflare-browser"],["google","chrome-versionhistory-api"]]){
    await page.goto("./#ecosystem?view=ownership&company="+company)
    await page.locator('.org-products a[href="#resource/'+product+'"]').click()
    await page.locator(".org-links a").click()
    await expect(page).toHaveURL(new RegExp("company="+company+"$"))
  }
})
