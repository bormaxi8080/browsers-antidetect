# OSINTech Dashboard · Browser research inventory

15 December 2026 · English editorial notes · [Read the project concept](browser-field-guide.md)

[OSINTech Dashboard](https://start.me/p/nRz81L/osintech-dashboard) supplied the initial reading list. Each row below records a bookmark and a proposed editorial decision. The notes are questions for research unless they identify a specific check. The brief links to primary evidence for the main claims.

## How the list was reviewed

I used DuckDuckGo to expand bookmark groups, read their titles and destinations, and collapse them again. The count covers **3,576 bookmark occurrences across 108 lists**. I reviewed the full lists in eight widgets (379 entries) and screened names and addresses in another 100 (3,197 entries) for relevant English and Russian terms. An opaque product name can evade that screen. I did not follow every destination, recurse through linked directories, install extensions or test products.

| Full widget review | Entries | Treatment |
| --- | ---: | --- |
| Browsers & Browsing Automation | 107 | B001–B107 below |
| Parsers, Scrapers & Orchestration | 33 | P001–P033 below |
| Browser Extensions for OSINT | 13 | E001–E013 below |
| Domains, IP, Urls & Fingerprint | 58 | Selected research and diagnostic leads |
| Wayback Machines & Internet Archives | 37 | Preservation and replay |
| Some OSINT Tools on GitHub | 33 | Extraction leads and scope exclusions |
| Proxies & VPN | 46 | Network context and service overlap |
| Social Media, News & Web Monitoring | 52 | Change monitoring |

The first three widgets contain **153 entries and 152 distinct host-and-path combinations**. B053 and P009 refer to the same project. Matching by host and path ignores query strings and fragments. Different addresses can still represent one product. For example, a website, a GitHub organization and a repository can describe different parts of the same project.

IDs retain the position in the expanded widget on the review date. The tables group entries by editorial purpose. Linked names are selected reference destinations, sometimes normalized to the maintainer’s current address or English documentation. Other rows preserve a label or project identifier for triage. A few sensitive or out-of-scope entries are recorded by category only. The board’s opinion labels were removed. Inclusion implies no endorsement.

## What the surrounding widgets add

| Source area | Relevant examples | How to use them |
| --- | --- | --- |
| Fingerprinting and privacy | [Blacklight](https://themarkup.org/blacklight), [CreepJS source](https://github.com/abrahamjuliot/creepjs), Browser Fingerprinting, Fingerprint Detector, Sannysoft | Contrast a site scan, a browser diagnostic and population research. Keep the unit of analysis visible. |
| Browser reference data | BrowserForge, Browsersl.ist, WhatIsMyBrowser, useragents.me, httpbin headers | Cross-reference B015 and B018. A header observation belongs to a specific request. |
| Storage and analytics | EditThisCookie, Just the Browser, Matomo, Plausible, Redmorph | Keep storage inspection, enterprise policy, analytics and privacy claims separate. Check extension publisher identity. |
| Archives | [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox), Internet Archive, [Perma.cc](https://perma.cc/), Library of Congress Web Archives, Archive.today variants, Ghostarchive, Kiwix, Pagefreezer, Stillio, Wallabag, Webcitation | Distinguish a snapshot, a reading copy, a preservation service and an archive that supports replay. Consolidate repeated Wayback and Resurrect Pages links. |
| Finding earlier copies | Pagecached, Time Travel for Web, The Time Machine, Quick Cache and Archive Search, Wayback Machine, Wayback Tweets | Establish whether a capture covers the requested time, page state and resources. |
| Change monitoring | [Huginn](https://github.com/huginn/huginn), Visualping, Page Deltas, Monitory, Iona, Opoint | Explain the difference between detecting a change and preserving enough information to verify it. |
| Network context | mitmproxy, Oxylabs, Thordata, listed VPN providers | Keep network observations separate from browser state. Merge duplicate provider listings. Exclude proxy inventories and service rankings. |
| More extension sources | BrowserExt Lookup, Chrome Web Store, InVID & WeVerify, RevEye, Browser Focused GIS Tools | Verify publisher, extension ID, purpose, requested access and review date. Domain-specific tools belong in an appendix. |
| Additional extraction leads | WebSift, Telegram Scraper, ODCrawler, Channel Crawler, Scrape Creators, SUDRF Scraper, SatNow Scraper | Specialized collection tools are outside the initial general-purpose comparison. Verify scope and provenance before citing. |
| Agents and workflow | [Index](https://github.com/lmnr-ai/index), Celery | GitHub marks Index archived. Celery concerns task execution. Neither replaces a content parser. |

## Corrections to preserve

- [Firecrawl Simple](https://github.com/devflowinc/firecrawl-simple) describes a reduced feature set. Its bookmark title reads FireCrawl. Track [Firecrawl](https://github.com/firecrawl/firecrawl) independently.
- [CUAWright](https://github.com/microsoft/CUAWright) documents its former name Webwright. The old Kreuzberg repository now points to [Xberg](https://github.com/xberg-io/xberg).
- [ExecuteAutomation’s MCP server](https://github.com/executeautomation/mcp-playwright) and [Microsoft’s Playwright MCP](https://github.com/microsoft/playwright-mcp) have different maintainers. [Browserbase’s old server](https://github.com/browserbase/mcp-server-browserbase) explicitly describes its historical scope.
- [Selenium Wire](https://github.com/wkeeling/selenium-wire) is archived. [isbot](https://github.com/omrilotan/isbot) describes user-agent classification. Give the latter one canonical record with two board references.
- The [Browserslist repository](https://github.com/browserslist/browserslist) describes target selection. The [query site](https://browsersl.ist/) is a related resource. A target query cannot certify browser behavior.

## Browsers & Browsing Automation · 107

### Browser products

| ID | Source | Editorial use |
| --- | --- | --- |
| B001 | 360 Extreme Browser · browser.360totalsecurity.com | Check the exact edition and distribution channel before assigning an engine. |
| B007 | Arc · arc.net | Add a dated maintenance note and distinguish Arc from Dia. |
| B008 | AOL Desktop Gold · aol.com | Decide whether integrated desktop suites belong in the browser matrix. |
| B010 | Basilisk · basilisk-browser.org | Resolve fork lineage and confirm the upstream engine version. |
| B011 | Blisk · blisk.io | Evaluate the claimed testing workflow separately from engine coverage. |
| B013 | [Brave](https://brave.com/download) | Contrast site-scoped randomization with standardization. |
| B014 | Bromite · bromite.org | Check the latest upstream security release before mentioning as a current option. |
| B029 | CCleaner Browser · ccleaner.com | Verify the publisher’s update policy. Remove unsupported safety labels. |
| B032 | Comodo IceDragon · comodo.com | Check the date of the last shipping build before treating IceDragon as current. |
| B036 | [DuckDuckGo](https://duckduckgo.com/app) | Use the browser product page. The board link points to the search homepage. |
| B037 | [Microsoft Edge](https://www.microsoft.com/en-us/edge) | Use an English product page and pin the branded channel in test reports. |
| B039 | Epic Privacy Browser · epicbrowser.com | Turn each privacy promise into a separate question with a named observer. |
| B040 | [Firefox](https://www.firefox.com/en-US) | Compare Firefox release telemetry with instrumented research builds. |
| B041 | Floorp · floorp.app | Check which settings differ from upstream and whether they affect tests. |
| B042 | Free Browser · woheller69/browser | Keep the repository owner in the record because the product name is generic. |
| B043 | [GNOME Web (Epiphany)](https://apps.gnome.org/Epiphany/) | Use to explain why two products sharing WebKit can differ by port and OS. |
| B045 | [Google Chrome](https://www.google.com/chrome) | Distinguish the shipped browser from Chromium and Chrome for Testing. |
| B047 | Helium · helium.computer | Review project defaults alongside the date of the underlying engine release. |
| B050 | iCab · icab.de | Specify mobile or desktop before citing support for a feature. |
| B051 | IceCat · icecatbrowser.org | Check distribution provenance against GNU’s own site. |
| B055 | [Ladybird](https://ladybird.org/) | Use to explain why engine coverage needs independent evidence. |
| B056 | [LibreWolf](https://librewolf.net/) | Record upstream browser and project-specific defaults separately. |
| B058 | Lunascape · lunascape.org | Confirm which generation of the product a multi-engine claim describes. |
| B059 | Lynx · lynx.browser.org | Text-only browsing makes a useful counterexample to screenshot-centric tests. |
| B060 | Maxthon · maxthon.com | Compare local state and the optional account sync boundary. |
| B062 | Min · minbrowser.org | Document the embedded runtime separately from the application version. |
| B066 | NetSurf · netsurf-browser.org | A candidate for testing how a reduced feature set affects content availability. |
| B069 | Nook Browser · nook-browser/Nook | Check which builds are distributed and which platforms they cover. |
| B070 | Nyxt · nyxt.atlas.engineer | Consider the distinction between a programmable browser UI and a driver. |
| B072 | Onion Browser · onionbrowser.com | Describe the mobile product on its own terms. Keep separate from Tor Browser. |
| B074 | [Opera](https://www.opera.com/) | Set a baseline for any comparison with the GX edition. |
| B075 | [Opera GX](https://www.opera.com/gx) | Identify a concrete feature difference before creating a separate page. |
| B076 | Orion by Kagi · kagi.com | Compare the browser’s extension support with support for the underlying web APIs. |
| B077 | Pale Moon · palemoon.org | Track browser and engine releases separately when recording compatibility. |
| B084 | qutebrowser · qutebrowser.org | Check the rendering backend in the installed package. |
| B087 | [Safari](https://www.apple.com/safari) | Reserve Safari claims for tests of the shipped product. |
| B091 | SeaMonkey · seamonkey-project.org | Limit coverage to the browsing component of the suite. |
| B092 | SRWare Iron · srware.net | Retain the corrected product spelling and date any privacy claims. |
| B096 | [The Chromium Projects](https://www.chromium.org/chromium-projects) | Use the upstream project as a reference for product lineage. |
| B097 | [Tor Browser](https://www.torproject.org/download) | Read the project’s explanation of grouping users and compatibility trade-offs. |
| B098 | UC Browser · ucweb.com | Record platform and region. Avoid extrapolating desktop behavior to mobile. |
| B100 | Ungoogled Chromium · ungoogled-software.github.io | Document who built a binary separately from who maintains the source. |
| B101 | [Vivaldi](https://vivaldi.com/) | Review profile separation and sync as independent features. |
| B103 | Waterfox · BrowserWorks/waterfox | Use the project repository to track divergence from upstream releases. |
| B106 | Yandex Browser · browser.yandex.ru | Use neutral wording. Assess each claim against a dated source. |
| B107 | Zen · zen-browser.app | Separate workspace organization in the interface from persistent data isolation. |

### Reference data

| ID | Source | Editorial use |
| --- | --- | --- |
| B017 | browsers.fyi · browsers.fyi | Check whether listed browser names correspond to distinct engines. |
| B018 | [Browsersl.ist](https://browsersl.ist/) | Interactive target query tool. Cross-reference B046 and the fingerprinting widget. |
| B022 | Browser Release Calendar · browsercalendar.com | Use only as a lead for release dates. Cite upstream releases. |
| B024 | Browser versions · patrickbrosset.com | Discovery aid for version history. Check against upstream release notes. |
| B025 | Browsers.wiki · browsers.wiki | Secondary directory. Trace each capability back to primary documentation. |
| B046 | [Browserslist](https://github.com/browserslist/browserslist) | The board links to an organization. The project targets browser versions for other tools. |
| B052 | [Chromium Dash](https://chromiumdash.appspot.com/releases) | Replace the announcement thread with the live release history when publishing. |

### Profile management

| ID | Source | Editorial use |
| --- | --- | --- |
| B002 | [AdsPower](https://www.adspower.com/download) | Review cloud sync and team roles. Vendor documentation is linked in the brief. |
| B003 | [AliasMode](https://github.com/aliasmode/aliasmode) | The maintainer describes local storage with optional team sync. Verify each mode separately. |
| B035 | Donut Browser | The board owner path now resolves to donutbrowser/donutbrowser. |
| B044 | [GoLogin](https://support.gologin.com/en/articles/14404855-profile-synchronization) | The board points to an SDK. Use product support as the source for storage claims. |
| B054 | [Kameleo](https://kameleo.io/) | Ask which profile mode the storage claim covers. |
| B071 | [Octo Browser](https://octobrowser.net/) | Distinguish the mobile storage documentation from the desktop product. |

### Antidetect research

| ID | Source | Editorial use |
| --- | --- | --- |
| B005 | GitHub topic for antidetect browsers | A discovery page spanning multiple repositories. Keep separate from product records. |
| B006 | Antidetect tools collection | Collection of mixed-purpose tools. Exclude operational material. |
| B012 | BotBrowser | Record the publisher’s claims and the date. No effectiveness verdict. |
| B015 | BrowserForge | Research context for synthetic data. Distinguish generated values from observations. |
| B026 | Excluded bypass project | Exclude instructions for evading access controls. |
| B027 | Camofox Browser | Preserve the distinction between this project and B028. |
| B028 | Camoufox | A separate case for reviewing fork provenance, update cadence and evidence. |
| B030 | Cloak Browser | Assess maintenance and provenance before any mention in a comparison. |
| B078 | Patchright | Review as a derivative project. Keep protocol comparisons on upstream documentation. |
| B093 | Stealth Browser MCP | Exclude operational material. Discuss agent permissions using upstream examples. |
| B099 | Modified Chrome driver | Exclude operational material. Reference standard WebDriver documentation instead. |

### Automation

| ID | Source | Editorial use |
| --- | --- | --- |
| B079 | [Playwright](https://playwright.dev/) | Document which binaries were tested. Link to its context isolation model. |
| B081 | [Puppeteer](https://pptr.dev/) | Compare protocol defaults for Chrome and Firefox. |
| B082 | [Puppeteer Official Examples](https://github.com/puppeteer/examples) | Useful source of examples. Check each example against a pinned release. |
| B083 | PyDoll · autoscrape-labs/pydoll | Compare its control protocol with the APIs exposed by higher-level frameworks. |
| B088 | SeleniumBase · seleniumbase/SeleniumBase | Distinguish a testing framework from the underlying driver. |
| B089 | [Selenium](https://www.selenium.dev/) | Compare classic WebDriver with BiDi support by feature. |
| B090 | [Selenium Wire](https://github.com/wkeeling/selenium-wire) | GitHub marks this repository archived. Retain for historical citations. |

### Remote browsers and testing

| ID | Source | Editorial use |
| --- | --- | --- |
| B019 | [Browserless](https://github.com/browserless/browserless) | Discuss where the browser runs and what session data a provider retains. |
| B020 | Browser.lol · browser.lol | Identify which party operates the remote session. |
| B021 | Browserling · browserling.com | Separate remote access from the actual browser and OS used. |
| B049 | HyperBrowser · hyperbrowser.ai | Ask which traces and artifacts persist after a hosted run. |
| B065 | n.eko · neko.m1k1o.net | Distinguish shared remote viewing from independent browser contexts. |
| B067 | NetworkChuck Cloud Browser · browser.networkchuck.com | Check the hosting model and lifetime of a session. |
| B095 | TestMu AI · testmu.ai | Compare supported environments separately from vendor test counts. |

### Agents and interfaces

| ID | Source | Editorial use |
| --- | --- | --- |
| B004 | [Alibaba Page Agent](https://github.com/alibaba/page-agent) | Compare a page agent’s view of the UI with a browser test. |
| B009 | Atlas · chatgpt.com | Use as a product example when discussing agent permissions. |
| B016 | Browser Harness · browser-use/browser-harness | Check the current parent project before describing this separately. |
| B031 | Comet · perplexity.ai | Review what page context reaches an assistant and when approval is needed. |
| B033 | Dia · efficient.app | The board points to a third-party review. Find a primary source first. |
| B038 | ego (lite) · lite.ego.app | Check whether a task uses an existing profile or a clean environment. |
| B048 | HyperAgent · hyperbrowserai/HyperAgent | Document what the agent observes and what it can change. |
| B061 | Mini-browser for agents · runablehq/mini-browser | Compare its page representation with a full browser’s rendered output. |
| B063 | [Playwright MCP by ExecuteAutomation](https://github.com/executeautomation/mcp-playwright) | This is executeautomation/mcp-playwright. Microsoft maintains a separate project. |
| B064 | [Browserbase MCP server](https://github.com/browserbase/mcp-server-browserbase) | The maintainer archived this example. It describes an earlier implementation. |
| B068 | [Noi](https://github.com/bormaxi8080/Noi) | The board points to the owner’s fork. Preserve upstream attribution to lencx/Noi. |
| B073 | OpenTabs · opentabs-dev/opentabs | Consider how logged-in browser state changes an agent’s permissions. |
| B080 | playwright-computer-use · invariantlabs-ai/playwright-computer-use | Compare visual interaction with structured browser control. |
| B094 | Tandem Browser · hydro13/tandem-browser | Review where the user can intervene in a running task. |
| B104 | Web-Use · CursorTouch/Web-Use | Confirm the current repository and project scope before citing. |
| B105 | [CUAWright (formerly Webwright)](https://github.com/microsoft/CUAWright) | The board label reads Webriight. Microsoft renamed Webwright to CUAWright. |

### Specialized runtimes

| ID | Source | Editorial use |
| --- | --- | --- |
| B034 | dnSurfer · nadchif/dnSurfer | Experimental networking project. Keep outside the baseline matrix. |
| B057 | [Lightpanda](https://github.com/lightpanda-io/browser) | The maintainer describes an independent headless browser. Require workload details for performance claims. |
| B086 | [ROM](https://github.com/rxflex/rom) | The repository describes a browser-like runtime. Check task-specific compatibility. |

### HTTP and diagnostics

| ID | Source | Editorial use |
| --- | --- | --- |
| B053 | [isbot](https://github.com/omrilotan/isbot) | A user-agent classifier. Same destination as P009. |
| B085 | [Requests](https://requests.readthedocs.io/en/latest/) | Move to the HTTP client section. Requests does not render JavaScript. |
| B102 | Wannabrowser · wannabrowser.net | Check what this diagnostic actually reports before citing it. |

### Outside scope

| ID | Source | Editorial use |
| --- | --- | --- |
| B023 | Excluded browser data tool | Out of scope for a public guide to browser research. |

## Parsers, Scrapers & Orchestration · 33

### Crawling and parsing

| ID | Source | Editorial use |
| --- | --- | --- |
| P003 | [Crawlee](https://crawlee.dev/) | Compare HTTP parsing with browser rendering within one framework. |
| P006 | [Colly](https://github.com/gocolly/colly) | Go example for crawling and structured extraction. |
| P008 | hrequests · daijro/hrequests | Verify the project’s maintenance status and scope before comparison. |
| P017 | [Pipet](https://github.com/bjesus/pipet) | Compact example for distinguishing HTML and JSON parsing. |
| P025 | [Scrapy](https://www.scrapy.org/) | Use the upstream guide on dynamically loaded content. |
| P027 | SpiderSuite · spidersuite.io | Verify which outputs represent links, documents or extracted records. |

### Extraction and feeds

| ID | Source | Editorial use |
| --- | --- | --- |
| P005 | [Firecrawl Simple](https://github.com/devflowinc/firecrawl-simple) | The bookmark points to Firecrawl Simple. The main Firecrawl project is a separate record. |
| P011 | [Xberg (formerly Kreuzberg)](https://github.com/xberg-io/xberg) | The old Kreuzberg path now resolves to xberg-io/xberg. Useful for document extraction. |
| P018 | Public API Lists · public-api-lists/public-api-lists | Useful for discovering documented data feeds. Verify each provider’s terms. |
| P019 | [RSSHub](https://github.com/DIYgod/RSSHub) | Distinguish a published feed from a derived one. |
| P021 | [ScrapeGraph AI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) | Ask whether extracted fields can be traced to the input. |
| P022 | [ScrapeServ](https://github.com/goodreasonai/ScrapeServ) | The repository is ScrapeServ. Contrast its page capture with structured records. |

### Orchestration and agents

| ID | Source | Editorial use |
| --- | --- | --- |
| P002 | [Apify](https://apify.com/) | Keep the service separate from the open-source Crawlee framework. |
| P015 | NanoBrowser · nanobrowser/nanobrowser | Check extension permissions before discussing delegated browsing. |
| P026 | [Skyvern](https://github.com/Skyvern-AI/skyvern) | Compare human review and reproducibility in agent-driven workflows. |
| P029 | Thunderbit · thunderbit.com | Check whether data leaves the browser and who stores it. |
| P031 | Vibetest MCP · browser-use/vibetest-use | Separate exploratory testing from a repeatable assertion. |
| P032 | Zapier · zapier.com | General workflow glue. Keep outside the parser comparison. |
| P033 | ZennoLab · zennolab.com | Vendor example. Split orchestration claims from browser claims. |

### Hosted services

| ID | Source | Editorial use |
| --- | --- | --- |
| P016 | Oxylabs.io · oxylabs.io | Also listed under Proxies & VPN. Keep one service record. |
| P020 | Scraping APIs for Devs · cporter202/scraping-apis-for-devs | A list of APIs. Cite the service provider for product claims. |
| P023 | SearchApi · searchapi.io | Distinguish search results from the full underlying document. |
| P024 | Scrapfly · scrapfly.io | Compare data retention and response formats with self-hosted alternatives. |
| P028 | Thordata · thordata.com | Also under Proxies & VPN. Keep one service record. |

### Adjacent resources

| ID | Source | Editorial use |
| --- | --- | --- |
| P001 | AIL Project · ail-project.org | Specialized analysis platform. Consider only if a later chapter covers downstream analysis. |
| P007 | HeroBaza | Verify the service’s purpose before assigning it to a parser category. |
| P010 | KillBot channel | Channel. Follow claims to a dated primary source. |
| P012 | Melissa | Check the project spelling, authorship and intended dataset. |
| P013 | Monstro | Keep the product listing distinct from its channel at P014. |
| P014 | Monstro Telegram Channel | A channel and product listing need separate source types. |
| P030 | Vektor T13 channel | Use for discovery only. Trace technical claims to original publications. |

### Antidetect research

| ID | Source | Editorial use |
| --- | --- | --- |
| P004 | Fingerprint Suite | Research lead on synthetic data. Keep the provenance of generated samples explicit. |

### HTTP and diagnostics

| ID | Source | Editorial use |
| --- | --- | --- |
| P009 | [isbot](https://github.com/omrilotan/isbot) | Merge with B053. Preserve both widget names as provenance. |

## Browser Extensions for OSINT · 13

### Extension discovery

| ID | Source | Editorial use |
| --- | --- | --- |
| E001 | OSINT-Extensions by OSINT Research · start.me | Directory of directories. External boards were outside this review. |
| E002 | [Awesome Browser Extensions for OSINT](https://github.com/osinttoolsio/Awesome-Browser-Extensions-for-OSINT) | The original osintambition path resolves to osinttoolsio. |
| E003 | Chrome extension source viewer · chromewebstore.google.com | Use to discuss extension provenance and access permissions. |

### Capture and archiving

| ID | Source | Editorial use |
| --- | --- | --- |
| E005 | [Hunchly](https://hunch.ly/) | Useful candidate for a page capture and provenance case. |
| E007 | Internet Archive · chromewebstore.google.com | Check publisher and extension ID before merging with E010. |
| E008 | Resurrect Pages · addons.mozilla.org | Also in the archives widget. Keep one reference. |
| E010 | Wayback Machine · chromewebstore.google.com | Same extension ID appears in the archives widget. |
| E011 | Web Archive · chromewebstore.google.com | Verify the developer and requested permissions before listing. |
| E012 | Web Investigation Assistant · chromewebstore.google.com | Check which records are retained and whether they can be exported. |
| E013 | [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer) | Research example for distinguishing viewed content from complete platform coverage. |

### Outside scope

| ID | Source | Editorial use |
| --- | --- | --- |
| E004 | ForensiX | Browser forensics is a separate domain from web content extraction. |
| E006 | InsE | Personal-data collection falls outside the proposed scope. |
| E009 | Ubikron · chromewebstore.google.com | Purpose needs independent verification before inclusion. |
