# Where does the browser actually run?

A browser window on your laptop can display a session running on a provider’s machine. Record where the page executed, who could interact with it and which copies of the session survive. These are three separate questions.

## Seven starting points

The descriptions reflect project and vendor documentation reviewed on 15 December 2026. The questions in the last column are checks for a particular deployment. No provider’s deletion policy was tested.

| Source | What the product offers | What to check |
| --- | --- | --- |
| [Browserless](https://docs.browserless.io/) | Browser sessions for software clients. The [open-source project](https://github.com/browserless/browserless) also describes a self-hosted option. | Which party operates this deployment? Can a later task reconnect to a session? |
| [Browser.lol](https://browser.lol/en) | A cloud browser accessible from another browser. | Does closing the viewer end the remote process? |
| [Browserling](https://www.browserling.com/) | Interactive testing in remote browser and OS combinations. | Which browser version is running inside the viewer? |
| [Hyperbrowser](https://www.hyperbrowser.ai/docs/home) | Hosted browsers and other remote environments for software and agents. | Which parts of a run are recorded, how long are they kept and who can read them? |
| [n.eko](https://neko.m1k1o.net/) | A self-hosted, shared browser presented through WebRTC. | Are two people viewing one browser or using independent sessions? |
| [NetworkChuck Cloud Browser](https://browser.networkchuck.com/) | Cloud-hosted browser workloads in containers. | Does any workspace storage outlive a container? |
| [TestMu AI](https://www.testmuai.com/cross-browser-testing/) | Interactive and automated testing across browser and device configurations. | Was the result from a real device, an emulator or a desktop viewport? |

## Cloud browser infrastructure

These 12 entries were reviewed on 30 December 2026 using provider documentation. A session is a running browser. A saved profile can carry state into another session. A replay is a separate record of earlier activity. An API returning rendered HTML may expose neither a browser window nor a reusable session.

| Service | Documented capabilities | Question for deployment review |
| --- | --- | --- |
| [Browserbase](https://www.browserbase.com/) · [Reference](https://docs.browserbase.com/platform/browser/core-features/contexts) | Hosted browser sessions with reusable contexts for cookies and application data. The platform is separate from the Browserbase MCP example. | Who can reuse a context after its original session ends? |
| [Anchor Browser](https://anchorbrowser.io/) · [Reference](https://docs.anchorbrowser.io/introduction) | Managed browser sessions with live viewing, reusable profiles and optional persistent volumes. | Which files survive when a volume is detached? |
| [BrowserCloud](https://browsercloud.io/) · [Reference](https://browsercloud.io/docs/playwright) | Cloud Chrome sessions accessible through Playwright or Puppeteer. The provider describes separate containers for concurrent sessions. | When are session containers and their logs removed? |
| [Steel](https://steel.dev/) · [Reference](https://steel.dev/docs) | Hosted Chromium sessions with live handoff and reusable profiles. Steel Browser is also available for self-hosting. | Do hosted and self-managed deployments retain the same artifacts? |
| [Kernel](https://www.kernel.sh/) · [Reference](https://www.kernel.sh/docs) | Cloud browsers with visible or headless sessions, reusable profiles and support for CDP and WebDriver BiDi. | Who can attach a saved profile to a new session? |
| [AdsCrawl](https://www.adscrawl.net/) · [Reference](https://docs.adscrawl.net/concepts/cloud-browsers) | Cloud browsers with saved profiles, live previews and interactive handoff. Stopping a browser can leave the profile available for reuse. | How long does profile data remain after deletion is requested? |
| [Remote Browser](https://remote-browser.dev/) · [Reference](https://remote-browser.dev/architecture) | Hosted Chromium with a separate pod for each session and optional profiles for recurring work. | Which parts of browsing history survive a profile reset? |
| [Lexmount Browser](https://browser.lexmount.com/) · [Reference](https://docs.browser.lexmount.com/overview) | Browser sessions with a choice of Moli or Chromium. Recorded Chromium sessions can be replayed, and saved profiles can be reused. | Can a recording survive deletion of the associated profile? |
| [HeadlessBrowserAPI](https://headlessbrowserapi.com/) · [Reference](https://headlessbrowserapi.com/documentation/) | A rendering API that returns page HTML, screenshots or PDFs. Its documentation lists Puppeteer and PhantomJS endpoints. | How long are rendered documents and request parameters retained? |
| [StealthBrowser](https://www.stealthbrowser.cloud/) · [Reference](https://www.stealthbrowser.cloud/privacy-policy) | Hosted browser sessions with API control. The vendor describes a dedicated virtual machine for each browser instance. | What happens to the virtual disk when a session ends? |
| [Surfsky](https://surfsky.io/) · [Reference](https://docs.surfsky.io/) | Managed browsers for automation clients including Playwright, Puppeteer and Selenium. | Which cookies and session artifacts can be reused after disconnecting? |
| [Scrapeless](https://www.scrapeless.com/en) · [Reference](https://docs.scrapeless.com/en/docs/developer-tools/sdks/overview/) | Agent Browser sessions with live viewing, saved profiles and replay controls. The Node.js SDK has its own license. | Which recording settings apply to each client and who can access a replay? |

### Reading repository licenses

[Browserbase](https://github.com/browserbase/sdk-python) and [Scrapeless](https://github.com/scrapeless-ai/sdk-node) publish client SDKs. The [Browserbase MCP example](https://github.com/browserbase/mcp-server-browserbase) is a separate integration. [Anchor Browser](https://github.com/anchorbrowser/skills) publishes agent skills and [Kernel](https://github.com/kernel/kernel-images) publishes browser images. [Moli](https://github.com/lexmount/moli) is one of the engines Lexmount offers. [Steel Browser](https://github.com/steel-dev/steel-browser) can be deployed independently. Check the scope of each license before drawing conclusions about a hosted service.

The [CrawlRoute disclosure](https://crawlroute.com/disclosure/) identifies AdsCrawl as a related product. We used provider pages for these descriptions and did not test performance, deletion or isolation.

## A test for session continuity

Use a synthetic page your team is permitted to host. The [bookmark example](../examples/bookmarks.html) has a visible state change and stores no login data. A remote browser cannot ordinarily read files on your laptop. Use an approved test deployment for remote trials.

1. Open the page in session A and expand the list to 107 links. Record the remote build and the session start time.
2. If supported, disconnect the viewer and reconnect to the same session. Check whether the list is still expanded.
3. Start a fresh session B. Its initial list should contain ten links. Compare that with a fresh navigation in A.
4. End the test. Check the provider’s run history separately for any screenshots, recordings or traces. Record *unknown* if you cannot verify deletion.

An expanded list after reconnection is evidence of page continuity. It does not prove which storage was written to disk. Conversely, a fresh list cannot prove that old recordings were removed. The [profile boundary exercise](../antidetect/profile-boundaries.md) tests persistence separately.

## Record the observer

In an interactive test, the laptop’s screenshot can include the viewer controls. A remote screenshot can contain only the tested page. Record both the capture location and the viewport before comparing layouts. For a network observation, name the connection being measured using the [JA3 and JA4 guide](../fingerprinting/ja3-ja4.md).

[Browser releases](../browsers/releases.md) · [Testing WebKit and Safari](webkit-and-safari.md) · [Source inventory](https://github.com/bormaxi8080/browsers-antidetect/blob/main/drafts/2026-12-15/osintech-source-inventory.md#remote-browsers-and-testing)

## Additional integration choices

These rows cover selected documented configurations. Verify the exact client version, provider and deployment before comparing results.

| Product | Compatibility | Interface | Deployment |
| --- | --- | --- | --- |
| [BrowserStack Automate](https://www.browserstack.com/docs/automate/selenium) | Selenium WebDriver | WebDriver | Hosted |
| [Sauce Labs Selenium](https://docs.saucelabs.com/web-apps/automated-testing/selenium/) | Selenium WebDriver | WebDriver | Hosted |
| [BrowserCat](https://www.browsercat.com/docs) | Playwright and CDP clients | Playwright, CDP | Hosted |
| [Cloudflare Browser Run](https://developers.cloudflare.com/browser-rendering/) | Playwright, Puppeteer and CDP clients | HTTP, CDP, Playwright, Puppeteer | Hosted |
| [Selenium Grid](https://www.selenium.dev/documentation/grid/) | WebDriver nodes | WebDriver | Self-hosted |
| [Moon](https://aerokube.com/moon/latest/) | Selenium, Playwright and Puppeteer | WebDriver, Playwright, Puppeteer | Self-hosted |
