// Render the project's own vector at installation sizes, including a padded maskable icon.
import {chromium} from "@playwright/test"
import {readFile} from "node:fs/promises"

const logo = await readFile("web/brand.svg","utf8")
const browser = await chromium.launch({channel:process.env.CHROME_CHANNEL || undefined})
try {
  for (const [size,pad,name] of [[192,12,"app-192"],[512,32,"app-512"],[512,82,"app-maskable"],[180,15,"apple-touch"]]) {
    const page = await browser.newPage({viewport:{width:size,height:size}})
    await page.route("**/*",route=>route.abort())
    await page.setContent(`<body style="margin:${pad}px;background:#f2faf6">${logo}</body>`)
    await page.screenshot({path:"web/assets/"+name+".png"})
    await page.close()
  }
} finally { await browser.close() }
