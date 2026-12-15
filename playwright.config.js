import {defineConfig} from "@playwright/test"

export default defineConfig({
  testDir: "./tests",
  testMatch: "*.spec.js",
  workers: 1,
  use: {
    baseURL: "http://127.0.0.1:4173/browsers-antidetect/",
    browserName: "chromium",
    channel: process.env.CHROME_CHANNEL || undefined,
    viewport: {width: 1440, height: 960}
  },
  webServer: {
    command: "python3 -m scripts.preview",
    url: "http://127.0.0.1:4173/browsers-antidetect/",
    timeout: 15000
  }
})
