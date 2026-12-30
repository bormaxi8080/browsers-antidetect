# Browsers & Antidetect

What can a site observe about a browser? What can a browser observe about a site? This guide explains how to check the evidence behind both answers.

[Browse the resource catalog](research/catalog.md) for sources, repository links, related chapters and review dates.

## Start with a question

| I want to… | First step | Follow-up |
| --- | --- | --- |
| Evaluate a privacy claim | [Trace profile data between devices](antidetect/profile-boundaries.md) | [Interpret a uniqueness percentage](fingerprinting/reading-a-study.md) |
| Choose a browser for a test | [Identify the engine and product](browsers/engines-and-products.md) | [Report what a WebKit test covered](automation/webkit-and-safari.md) |
| Check a collection for omissions | [Investigate a missing 97 links](research/dashboard-coverage.md) | [Choose the right representation](extraction/html-or-browser.md) |
| Verify someone else’s result | [Compare a capture and a replay](preservation/verify-a-capture.md) | [Read the underlying research](research/reading-list.md) |

Try the [static article](examples/article.html) and [interactive bookmark list](examples/bookmarks.html) with invented data. When reading on GitHub, download the HTML files to open them in a browser.

## Reference guides

| Start from | Follow the evidence |
| --- | --- |
| A product name | [Browser directory](browsers/directory.md) → [Versions and release dates](browsers/releases.md) → [Engine manuals](browsers/engine-documentation.md) |
| A profile or sync claim | [Antidetect browser directory](antidetect/directory.md) → [Storage boundaries](antidetect/profile-boundaries.md) |
| A diagnostic result | [Browser signals](fingerprinting/browser-signals.md) → [JA3 and JA4](fingerprinting/ja3-ja4.md) → [Interpreting the sample](fingerprinting/reading-a-study.md) |

**Example.** If a report names DuckDuckGo, first identify the platform and app version. Then check the relevant web component. A network fingerprint describes a connection seen by an observer and cannot substitute for the browser build number.

## More field guides

| Area | Chapters |
| --- | --- |
| **Browser ecosystems** | [Browser family tree](browsers/family-tree.md) · [Browser engine matrix](browsers/engine-matrix.md) · [Embedded browsers](browsers/embedded.md) · [Mobile browsers](browsers/mobile.md) |
| **Engine families** | [Chromium](browsers/chromium.md) · [Firefox](browsers/firefox.md) · [WebKit](browsers/webkit.md) · [Independent engines](browsers/independent.md) |
| **History and trust** | [Release timeline](browsers/timeline.md) · [Browser graveyard](browsers/graveyard.md) · [Ownership map](browsers/ownership.md) · [Security advisories](browsers/security-advisories.md) · [Browser supply chain](browsers/supply-chain.md) |
| **Privacy reviews** | [Profile storage](browsers/profile-storage.md) · [Managed browser architecture](antidetect/architecture.md) · [Browser privacy comparison](fingerprinting/privacy-comparison.md) · [Research tools](fingerprinting/research-tools.md) · [Updates and maintenance](browsers/update-maintenance.md) |
| **Profile research** | [Product comparison](antidetect/comparison.md) · [Evidence labels](antidetect/terminology.md) · [Profile security](antidetect/profile-security.md) · [Profile update review](antidetect/update-security.md) |
| **Product reviews** | [Kameleo](antidetect/products/kameleo.md) · [CloakBrowser Manager](antidetect/products/cloakbrowser.md) · [AliasMode](antidetect/products/aliasmode.md) · [AdsPower](antidetect/products/adspower.md) · [GoLogin](antidetect/products/gologin.md) · [Multilogin](antidetect/products/multilogin.md) · [Octo Browser](antidetect/products/octo-browser.md) · [Incogniton](antidetect/products/incogniton.md) · [Dolphin Anty](antidetect/products/dolphin-anty.md) · [Donut Browser](antidetect/products/donut-browser.md) |
| **Fingerprinting reference** | [Web observations](fingerprinting/web-observations.md) · [Headers and locale](fingerprinting/headers-locale.md) · [Rendering and audio](fingerprinting/rendering.md) · [Hardware and permissions](fingerprinting/permissions.md) · [Network observation points](fingerprinting/network.md) · [Measuring distinctiveness](fingerprinting/measurement.md) · [Browser glossary](research/glossary.md) |
| **Browser automation** | [Remote and cloud browsers](automation/remote-browsers.md) · [Automation frameworks](automation/frameworks.md) · [Protocol map](automation/protocols.md) · [AI browsers, agents and MCP](automation/agents-and-mcp.md) |
| **Automation and data quality** | [Selecting a runtime](automation/runtime-comparison.md) · [Agent review](automation/agent-review.md) · [HTML parsers](extraction/parsers.md) · [Data quality](extraction/data-quality.md) · [Source selection](extraction/source-types.md) |
| **Web intelligence** | [Scraping ecosystem](extraction/ecosystem.md) · [Research extensions](research/extensions.md) · [Web archiving](preservation/archiving.md) · [Screenshots and rendering](preservation/screenshots.md) · [Change monitoring](preservation/monitoring.md) · [Visual extraction and web data APIs](extraction/web-data.md) · [HTTP and data processing](extraction/http-data.md) · [Content extraction](extraction/content.md) · [Research data formats](preservation/formats.md) · [Evidence and reproducibility](preservation/evidence.md) |
| **Web research practice** | [Historical web research](research/web-intelligence.md) · [Public data extraction](research/public-data.md) · [Website technology evidence](research/technology-evidence.md) · [Extension provenance](research/extension-review.md) · [Evidence provenance](research/provenance.md) · [Report template](research/report-template.md) |
| **Research methods** | [Catalog privacy review](research/privacy-review.md) · [Privacy and supply chain advisories](research/privacy-advisories.md) · [Choosing a browser for OSINT](research/osint-browsers.md) · [Search engines and indexes](research/search-engines-and-indexes.md) · [The Hound](browsers/products/the-hound.md) · [Research methodology](research/methodology.md) · [Research sources](research/collections.md) · [Annotated bibliography](research/bibliography.md) · [BibTeX](research/references.bib) |

## Tool and project index

The index groups projects by the question they can help answer. Entries link to upstream sources. The starting collection came from the [OSINTech Dashboard](https://start.me/p/nRz81L/osintech-dashboard). This selection prioritizes projects used in the guide and records important naming or scope differences. Sources were reviewed on 15 December 2026.

### Browser behavior and privacy

| Project | Use in the guide |
| --- | --- |
| [Chromium](https://www.chromium.org/blink/), [Mozilla Gecko](https://source.firefox.dev/docs/overview/gecko.html), [WebKit](https://webkit.org/project/) | Identify the rendering engine behind a browser claim. |
| [Tor Browser](https://support.torproject.org/tor-browser/features/fingerprinting-protections/), [Brave](https://brave.com/privacy-updates/4-fingerprinting-defenses-2.0/), [Firefox](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning) | Compare standardization, scoped variation and storage partitioning. |
| [Kameleo, GoLogin, AdsPower and Octo Browser](antidetect/profile-boundaries.md) | Compare four vendors’ documentation on storage, synchronization and team access. |
| [OpenWPM](https://github.com/openwpm/OpenWPM), [PrivacyTests](https://github.com/privacytests/privacytests) | Inspect measurement methods and the limits of browser comparisons. |
| [isbot](https://github.com/omrilotan/isbot) | Understand the scope of a user-agent classifier. This project occurred in both browser and parser bookmarks. |

### Compatibility and automation

| Project | Use in the guide |
| --- | --- |
| [Browserslist](https://github.com/browserslist/browserslist) and its [query site](https://browsersl.ist/) | Describe target browser versions. A version query cannot certify compatibility. |
| [MDN compatibility data](https://github.com/mdn/browser-compat-data), [web-platform-tests](https://github.com/web-platform-tests/wpt) | Compare recorded feature support with individual test assertions. |
| [Playwright](https://playwright.dev/docs/browsers), [Puppeteer](https://pptr.dev/faq), [Selenium](https://www.selenium.dev/documentation/webdriver/bidi/) | Identify browser builds and control protocols. |
| [Lightpanda](https://github.com/lightpanda-io/browser), [ROM](https://github.com/Rxflex/rom) | Evaluate independent runtimes against a defined workload. |
| [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp), [ExecuteAutomation MCP](https://github.com/executeautomation/mcp-playwright) | Identify two projects with similar names and different maintainers. |
| [CUAWright](https://github.com/microsoft/CUAWright) | The project formerly called Webwright now covers browser and desktop tasks. |

### Extraction, monitoring and preservation

| Project | Use in the guide |
| --- | --- |
| [Requests](https://requests.readthedocs.io/en/latest/), [Colly](https://github.com/gocolly/colly), [Scrapy](https://docs.scrapy.org/en/latest/topics/dynamic-content.html), [Crawlee](https://crawlee.dev/js/docs/quick-start) | Distinguish HTTP access, crawling, HTML parsing and browser rendering. |
| [Readability](https://github.com/mozilla/readability), [Trafilatura](https://github.com/adbar/trafilatura), [WebMainBench](https://github.com/opendatalab/WebMainBench) | Compare article extraction with known expected content. |
| [Firecrawl Simple](https://github.com/devflowinc/firecrawl-simple) and [Firecrawl](https://github.com/firecrawl/firecrawl) | The dashboard’s FireCrawl bookmark points to the reduced project. Check feature claims against the intended repository. |
| [Xberg](https://github.com/xberg-io/xberg) | The former Kreuzberg repository covers document formats beyond HTML. |
| [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer), [Huginn](https://github.com/huginn/huginn) | Distinguish observed content from a change-monitoring workflow. |
| [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox), [Browsertrix Crawler](https://github.com/webrecorder/browsertrix-crawler), [WACZ](https://specs.webrecorder.net/wacz/1.2.0/) | Compare capture outputs, packaging and replay checks. |

### Historical references

GitHub marked [Selenium Wire](https://github.com/wkeeling/selenium-wire), the [Browserbase MCP example](https://github.com/browserbase/mcp-server-browserbase), [Index](https://github.com/lmnr-ai/index) and [Scrapinghub’s article benchmark](https://github.com/scrapinghub/article-extraction-benchmark) as archived at review time. Use them to interpret older work. Recheck maintenance status before selecting a dependency.

For broader discovery, consult [HeadlessBrowsers](https://github.com/dhamaniasad/HeadlessBrowsers), [Awesome Web Scraping](https://github.com/lorien/awesome-web-scraping) and [Awesome Browser Extensions for OSINT](https://github.com/osinttoolsio/Awesome-Browser-Extensions-for-OSINT). Follow each lead to its primary source before relying on it.
