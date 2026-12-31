# TODO

Use the [roadmap](ROADMAP.md) for released work. Keep the [dated drafts](drafts/README.md) intact. The generated [bookmark tracker](drafts/STATUS.md) lists each open source with its review question.

## Research register

[Dashboard](https://browsers.osintech.dev/#research) · [Machine-readable register](https://browsers.osintech.dev/downloads/backlog.json)

Each new unchecked item needs a trailing HTML comment. For example, use `<!-- B3000 research P2 open mozilla-firefox -->`. Allocate a fresh ID above the existing range. Preserve IDs when moving, editing or closing tasks. Mark the checkbox complete and retain its comment. Historical completions before this register have no IDs.

- Use `research` for source checks, `lab` for controlled experiments and `development` for implementation. Classify mixed work by its next action. Lab items are deferred unless explicitly scheduled.
- P1 covers near-term milestones and priority evidence gaps, P2 routine review and P3 later investigations. These are editorial priorities, not risk ratings.
- Use `open`, `planned`, `deferred` or `recheck`. List confirmed product IDs separated by commas or use a dash for general work. An optional final ISO date schedules a recheck at the first release on or after that date. A date never authorizes a lab test.
- Run `python -m unittest discover -s tests -p test_backlog.py` before committing. The build rejects missing annotations, duplicate IDs, duplicate titles and broken product references.

## Delivery plan through 2.24.0

Start from [v2.0.0](https://github.com/bormaxi8080/browsers-antidetect/tree/v2.0.0). The roadmap sets the order. The research queues below retain the questions and evidence. Record partial work explicitly. A release does not close every related research question.

### I. Quality and user tools

- [x] **2.1.0 — Research Backlog & Data Quality 3.0.** Consolidate outdated and overlapping tasks. Give questions stable IDs, priorities, statuses and explicit product links. Separate documentary research, lab work and development. Publish machine-readable data and a Research Dashboard with open counts, coverage, progress, missing documentation, review dates and repeat checks. Filter by Needs research, Missing metadata, Missing artwork and Unverified evidence. <!-- B0001 development P1 planned - -->
- [x] **2.2.0 — Product Profiles 3.0.** Extend 100 profiles first. Separate developer, publisher, legal entity, parent, origin, jurisdiction, founding and launch dates, acquisitions and renames. Link official sites, docs, GitHub and GitLab. Cover licensing, platforms, pricing, free limits, privacy, latest confirmed releases and alternatives. Show completeness and cite each material claim. <!-- B0002 development P1 planned - -->
- [x] **2.3.0 — Compare 2.0.** Keep four products. Compare editions and platforms, show differences only, hide empty rows, pin headers and highlight changes with text and color. Cite cells, save multiple sets, share permanent links and export Markdown, CSV and printable PDF. <!-- B0003 development P1 planned - -->
- [x] **2.4.0 — Collections & Curated Lists.** Publish permanent URLs, criteria, descriptions, review dates, canonical cards and individual previews. Launch Open Source Browsers, Privacy-Oriented Browsers, Browsers for Developers, Independent Browser Engines, Web Archiving Toolkit, Browser Research Toolkit, AI Browser Agents, Historical Browsers, Browser Diagnostics, Academic Research Resources, Chromium Alternatives, Browsers without Google Services, Lightweight Browsers, Terminal Browsers and Self-Hosted Browser Infrastructure. <!-- B0004 development P1 planned - -->
- [x] **2.5.0 — Personal Workspace.** Store private collections, favorites, notes, tags, saved queries, comparison history and reading lists in IndexedDB without accounts. Validate JSON backups and imports. Handle duplicates, retired IDs and recovery. Keep private state out of URLs and remote services. <!-- B0005 development P1 planned - -->
- [x] **2.6.0 — Offline Mode & PWA.** Offer installation and optional offline data, documentation and images. Show cached versions and available updates. Provide manual refresh, cache clearing, safe rollback and recovery from stale records or interrupted upgrades. <!-- B0006 development P1 planned - -->

### II. Browser intelligence and visual analysis

- [x] **2.7.0 — Browser World Map.** Use local geography and SVG. Distinguish origin, developer location, registration, headquarters, parent, regional presence, engine distribution and historical projects. Link country selections to products, companies and evidence. <!-- B0007 development P2 planned - -->
- [x] **2.8.0 — Browser Family Tree.** Add chronological zoom and family filters alongside the DNA graph. Distinguish forks, shared code, engine dependencies, component integration, succession, renaming and acquisitions. Include text equivalents. <!-- B0008 development P2 planned - -->
- [x] **2.9.0 — Ownership Intelligence 2.0.** Extend 11 company profiles with dated parent and subsidiary relationships, acquisitions, legal names, jurisdiction changes and documented financing. Link each company to browsers, infrastructure and extensions in both directions. <!-- B0009 development P2 planned - -->
- [ ] **2.10.0 — Browser Independence.** Publish a dependency matrix for engines, upstream updates, distribution, hosted services, sync, third-party components and source access. Require a reproducible methodology and limitations before scoring. <!-- B0010 development P2 planned - -->
- [ ] **2.11.0 — Release Tracker 3.0.** Reach 75+ channels and 300+ events. Extend calendar, engine transitions, cadence, upstream lag and end-of-support coverage. Distinguish Stable, Beta, Dev, Nightly, ESR, regional editions and actual rollout. Revisit Chromium, Vivaldi, Safari, WebKit and Opera. Offer static RSS and Atom selections. <!-- B0011 development P2 planned - -->
- [ ] **2.12.0 — Browser Change Monitor.** Compare 7, 30 or 90 days, custom dates or two releases. Show before and after values and sources for ownership, licensing, engine, status, pricing, platform, warnings and documentation changes. Distinguish corrections from product changes. <!-- B0012 development P2 planned - -->

### III. Catalog expansion

- [ ] **2.13.0 — Browser Catalog Expansion 2.0.** Seek 150+ standalone browsers. Review independent engines, regional, European and Asian projects, Linux and BSD, terminal, experimental, enterprise, historical, discontinued and mobile browsers. Verify official artwork, origin, licensing and primary sources. <!-- B0013 development P2 planned - -->
- [ ] **2.14.0 — Embedded & Device Browsers 2.0.** Revisit 47 open questions and seek 120+ records. Cover Smart TV, automotive, consoles, VR/AR, e-readers, smart displays, single-board computers, handhelds, microcontrollers, kiosks, embedded runtimes, industrial panels and specialist devices. <!-- B0014 development P2 planned - -->
- [ ] **2.15.0 — In-App Browsers 2.0.** Seek 40+ entries across social, messaging, mail, banking, marketplaces, enterprise platforms and mini apps. Compare Android and iOS separately, distinguishing WebViews, system components, privacy settings and external links. <!-- B0015 development P2 planned - -->
- [ ] **2.16.0 — Extensions Intelligence 2.0.** Recheck the 19 single-host entries first. Seek 75+ extensions. Match official Chrome, Firefox and other stores. Compare manifest versions, permissions, publisher, source, license, privacy, updates and maintenance per edition. <!-- B0016 development P2 planned - -->
- [ ] **2.17.0 — Automation, AI & Cloud 2.0.** Seek 100+ automation and AI records and 35+ cloud browsers. Cover agents, SDKs, testing frameworks, MCP, self-hosting, protocols, free limits, session retention, local and hosted editions. <!-- B0017 development P2 planned - -->

### IV. Research and security

- [ ] **2.18.0 — Privacy Intelligence 2.0.** Triage the 268 initial product questions. Start with data collection, telemetry, crashes, retention, accounts, sync, deletion, transfers and independent studies. Filter confirmed risks. Require source, date, scope and evidence strength. Keep lab work separate. <!-- B0018 development P2 planned - -->
- [ ] **2.19.0 — Security Advisories & Supply Chain 2.0.** Index official bulletins, CVEs, affected and fixed builds, dates, distribution, signing, provenance, update policies, support windows and public incidents. Automate free source checks with editorial approval before publishing warnings. <!-- B0019 development P2 planned - -->
- [ ] **2.20.0 — Research Library 3.0.** Reach 100+ publications across papers, preprints, conference proceedings, reports, standards, datasets, replication and independent research. Link works, authors, institutions, studies and products in a graph. Preserve BibTeX, RIS and CSL JSON. <!-- B0020 development P2 planned - -->
- [ ] **2.21.0 — Browser Glossary 2.0.** Reach 250+ terms. Add synonyms, acronyms, difficulty levels, illustrations and diagrams. Link products, documentation and research. Offer definitions on hover, focus and touch in profiles. <!-- B0021 development P2 planned - -->

### V. Open research platform

- [ ] **2.22.0 — Public Data API 2.1.** Extend the static v2 API with resources, browsers, engines, companies, relationships, extensions, platforms, countries, releases, advisories, publications, collections, history, glossary, snapshots and schemas. Add OpenAPI, JSON Schema for every envelope, dated bundles including channel observations, checksums, Python and JavaScript examples, SQLite views and compatibility tests. Reproduce historical full records only with evidence. <!-- B0022 development P2 planned - -->
- [ ] **2.23.0 — Community & Open Research.** Add CITATION.cff, SECURITY.md, CONTRIBUTORS.md, EDITORIAL_POLICY.md and docs/architecture.md. Prepare GitHub Issue Forms for additions, updates, factual corrections, broken links, discontinued products, publications, artwork, source questions and site bugs. Plan Discussions and Releases with tested datasets, notes, licenses and checksums. <!-- B0023 development P2 planned - -->
- [ ] **2.24.0 — Accessibility, SEO & Performance.** Audit WCAG 2.2 AA, keyboard, VoiceOver, NVDA, mobile layouts, images, lazy loading, indexing, Schema.org, product previews, permanent links and legacy URLs. Benchmark 1,000+ resources. Report physical device checks separately from automation. <!-- B0024 development P2 planned - -->

### Reserve ideas for 2.x

Evaluate independently. Related milestones above own implementation where scope overlaps.

| Idea | Research or design question |
| --- | --- |
| Browser Observatory | Which indicators summarize the ecosystem without double-counting products? |
| Browser Market Share | Compare licensed browser and engine usage series with sampling and historical coverage notes. |
| Alternative To | Match verified features and explain why each alternative qualifies. |
| Browser Picker | Select by platform, licensing and user requirements. |
| Browser Timeline Explorer | Explore key events interactively across families. |
| Browser Graveyard 2.0 | Verify closures, final releases by platform and successors. |
| Browser Standards Explorer | Connect standards and web features to documented support. |
| Browser Company Explorer | Navigate from a producer to its product ecosystem. |
| Browser License Explorer | Separate component, repository and product licensing. |
| Browser Update Lag | Measure documented upstream and downstream release intervals with comparable dates. |
| Research Watchlist | Follow selected products locally. |
| Source Reliability | Classify provenance and strength with explicit criteria. |
| Dataset Explorer | Inspect and filter published datasets in the browser. |
| Browser Sustainability | Track maintenance, activity and retirement history. |
| Browser Atlas | Connect geography, history, ownership and technical lineage. |

### Editorial targets for 2.24.0

These are goals, not release gates. Preserve uncertainty and count distinct identities.

| Measure | 2.0.0 | Goal |
| --- | ---: | ---: |
| Resources | 546 | 800+ |
| Standalone browsers | 100 | 150+ |
| Device browsers | 88 | 120+ |
| In-app browsers | 22 | 40+ |
| Extension products | 41 | 75+ |
| Automation and AI | 61 | 100+ |
| Cloud browsers | 25 | 35+ |
| Publications | 55 | 100+ |
| Extended profiles | 29 | 200+ |
| Pricing and access | 31 | 150+ |
| Company profiles | 11 | 75+ |
| Release channels | 47 | 75+ |
| Release events | 164 | 500+ |
| Project artwork | 94.9% | 98%+ |
| Verified applicable fields | 27.6% | 75%+ |

### Cost and delivery

Keep incremental cost at zero. Use static GitHub Pages, public standard Actions runners within free allowances, YAML, JSON, SQLite, IndexedDB, Service Worker and Cache API. Prefer local search, SVG, D3.js, Leaflet with local geography or Cytoscape.js when needed. Use Zensical, Playwright, Python unittest, axe-core and Lighthouse. Prefer open RSS, Atom and publisher sources. Support JSON, CSV, SQLite, Markdown and print-to-PDF. Avoid paid APIs, paid models, commercial datasets, external analytics, mandatory accounts and dedicated servers. Test, document, commit, push and verify each release. Keep the project in English. Do not play videos.

## Delivery plan through 2.0.0

Baseline: [v1.85.0](https://github.com/bormaxi8080/browsers-antidetect/tree/v1.85.0). Use these milestones for sequencing and the topic queues below for evidence and unresolved questions. Keep historical checkpoints intact. Use English, static GitHub Pages, standard public GitHub Actions runners, free libraries, local search and browser storage. No paid APIs, mandatory backend or external analytics. Target incremental cost: $0/month. Test, document, tag and verify each published release. Require editorial review before promoting discoveries. Defer studies needing dedicated labs or devices. Do not play videos.

### Phase I — Catalog quality

- [x] **1.86.0 — Catalog Data Quality 2.0.** Audit all 418 profiles, reconcile duplicate and completed tasks, and report coverage by category. Distinguish Verified, Unknown, Not applicable, Unverified, Conflicting and Outdated. Filter by field and state together and compare coverage across releases.
- [x] **1.87.0 — Product Profiles 2.0.** Connect official sites, developers, legal entities, owners, parents, origin, jurisdiction, launch and retirement years, repositories, licenses, documentation, distribution channels, platforms and alternatives. Show field sources, verification dates and profile history.
- [x] **1.88.0 — Pricing & Access.** Separate free, freemium, trials, paid, subscriptions and pay-as-you-go from open-source licensing and self-hosting. Verify optional or required registration and payment cards. Record edition, price, currency, date and pricing URL.
- [x] **1.89.0 — Artwork & Platform Coverage.** Revisit 33 topic symbols, historical logos, rights and image quality. Verify flags, platform badges and regional differences. Test small screens and dark mode. Retain unresolved artwork questions.

### Phase II — Browser intelligence

- [x] **1.90.0 — Browser Ownership Intelligence.** Create linked company profiles with legal names, headquarters, jurisdiction, founding date, parents, subsidiaries, acquisitions, products, official sites, GitHub organizations and evidence. Map ownership changes over time.
- [x] **1.91.0 — Browser DNA 2.0.** Distinguish forks, upstream bases, engines, runtimes, development, ownership, acquisitions, succession and replacement. Add historical views, accessible text and filters for engine, country, developer, period and status.
- [x] **1.92.0 — Browser History & Graveyard.** Connect the timeline, browser wars, historical engines, acquisitions, mergers and discontinued products. Document shutdown reasons, final versions, successors and archived sources.
- [x] **1.93.0 — Release Tracker 2.0.** Revisit the [39 held events](reports/discovery/updates.md). Expand official monitoring, dated archives, platform histories, latest confirmed updates and Stable, Beta, Dev, Canary, Nightly and ESR channels. Add a calendar and ICS. Retain the existing RSS and Atom feeds. Never infer abandonment from release age alone.

### Phase III — Catalog expansion

- [x] **1.94.0 — Browser Catalog Expansion.** Aim for 100–120 standalone browsers. Cover independent engines, Chromium and Firefox alternatives, Linux and BSD, text and terminal, enterprise, developer, historical and regional browsers.
  - [x] Reach 100 standalone profiles, including two newly documented discontinued desktop products. Record all 16 image sources and hashes.
  - [ ] Continue toward 120+. Check BSD release availability per distribution, Ghostery Desktop's exact end date and publisher country evidence before adding more flags. <!-- B1027 research P2 open - -->
  - [ ] Source current NAVER Whale desktop engine details and per-mode rendering for Opera Mini, Dolphin and Puffin. Separate device and server behavior. Verify other mobile editions independently. <!-- B1028 research P2 open naver-whale,opera-mini,dolphin-browser,puffin -->
- [x] **1.95.0 — Extensions Intelligence.** Aim for 40–60 extensions covering archiving, metadata, evidence capture, privacy, accessibility, developer tools, translation, tabs, research and monitoring. Compare Chrome and Firefox store IDs, permissions, manifest versions, publishers, repositories and privacy policies.
  - [x] Document 41 extensions across 63 packages. Exclude the discovery list and Flash Player from this count.
  - [ ] Recheck the 19 single-host records for other official editions. Verify Chrome listings for WebScrapBook, Copyfish, Link Gopher and LocalCDN against publisher links before pairing. Keep uBlock Origin Lite separate from uBlock Origin. <!-- B1031 research P1 open webscrapbook,copyfish,link-gopher,localcdn,ublock-origin -->
  - [ ] Resolve missing store publisher names, privacy links, repository scope and license evidence per edition. Check maintenance of older Firefox builds including Update Scanner and PageProbe. Check4Change needs confirmed artwork beyond the generic store icon. <!-- B1032 research P1 open update-scanner,pageprobe -->
  - [ ] Review content script matches, permissions granted at runtime, actual transfers and signing separately. Keep the dated network and signature studies scoped to their original builds. <!-- B1033 lab P3 deferred - -->
- [x] **1.96.0 — Automation, AI & Cloud Infrastructure.** Reach 60+ automation and AI resources and 25+ cloud browsers. Compare AI browsers, agents, SDKs, MCP servers, testing frameworks, remote browsers, infrastructure, rendering and browser-as-a-service by compatibility, API, license and deployment.
  - [x] Review 89 configurations for 60 automation and AI resources and 25 cloud and infrastructure resources. Include specifications and retired examples as distinct filter values.
  - [ ] Review more client and server combinations by version. Document plan-specific limits, data residency, recording defaults and pricing separately. Validate session cleanup and actual compatibility later in authorized environments. <!-- B1036 research P2 open - -->
  - [ ] Look for dedicated marks for BrowserGym, Chrome DevTools MCP, Playwright for Python, Selenium Grid, Browser Run, Automate, Sauce Labs Selenium and Vitest Browser Mode. Verify Capybara artwork and TestingBot documentation before adding them. <!-- B1037 research P2 open - -->
- [x] **1.97.0 — Research Library 2.0.** Expand from eight to 50+ publications. Include DOI, authors, affiliations, year, venue, abstract, methods, results, limitations, datasets, code and related products. Validate BibTeX, RIS and CSL JSON exports.
  - [x] Publish 55 entries with 49 DOI links, 51 full text links, 11 code links and four verified dataset links. Validate BibTeX, RIS and CSL JSON with shared IDs.
  - [ ] Check missing affiliations in the W3C fingerprinting note, Ethical Web Principles, FP-STALKER, Taming the Shape Shifter and Missed by Filter Lists. Use publication-time records. Check the three remaining source icons separately. <!-- B1040 research P2 open - -->
  - [ ] Broaden the sample beyond PoPETs. Verify alternate full texts, persistent identifiers, disclosures, author name boundaries, related editions and sampling frames against originals. Keep unclassified artifacts separate from datasets and source code. A missing DOI does not imply one was assigned. <!-- B1041 research P2 open - -->
- [x] **1.98.0 — External Sources & Discovery.** Review the six [directory leads](#crawlroute-follow-up-plan) independently. Check scope, terms, reuse, attribution, bias and duplicates before importing any candidate.

### Phase IV — Privacy and user tools

- [x] **1.99.0 — Privacy & Supply Chain Intelligence.** Organize notices, advisories, telemetry, retention, account requirements, provenance, signatures, update infrastructure, dependencies and incidents. Record evidence strength, affected builds, platforms, dates and fixes. Keep lab work separate.
- Scope of 1.100.0 transferred to 2.3.0 and 2.4.0.
- Scope of 1.101.0 transferred to 2.5.0 and 2.6.0.
- Scope of 1.102.0 transferred to 2.22.0.

### Phase V — Publication and migration

- Scope of 1.103.0 transferred to 2.23.0.
- Scope of 1.104.0 transferred to 2.24.0.
- [ ] Extend the [privacy evidence register](https://browsers.osintech.dev/#library?view=privacy) with complete affected ranges for historical bulletins and the Leo sharing fix, a dated fixed Android build for the Local Mess finding, pinned Brave release references and additional downstream dependency mappings. Do not infer exposure from a shared engine. <!-- B1055 research P1 open brave,yandex-browser -->
- [ ] Keep lab follow-up separate. Check actual deletion after telemetry opt-out, live revocation and newly distributed signed packages only in a future approved environment. Preserve earlier digests and audit dates when replacing builds. Document policy changes and unverified retention windows before adding more platform-specific claims. <!-- B1056 lab P3 deferred mozilla-firefox -->
- [x] **2.0.0 — Browser Intelligence Database.** Publish the data model, stable identifiers, historical snapshots, migration guide and field mappings. Verify API compatibility and complete a full quality audit before any breaking change.

- [ ] Follow the [2.0 quality audit](https://browsers.osintech.dev/api/v2/audit.json). Resolve the 528 unknown and 1,678 unverified field states using product-specific evidence. Prioritize extension metadata and in-app browsers. Revisit the 28 topic symbols when dedicated artwork is verified. <!-- B1059 research P1 open - -->
- [ ] Reconstruct earlier full product snapshots only where the tagged data and transformations can be reproduced. Membership alone cannot establish past field values. Plan explicit tombstones before retiring a stable API ID. <!-- B1060 development P1 open - -->

### Editorial targets for 2.0

These are targets, not release gates. Count unique records and prioritize documented evidence.

| Measure | 1.85.0 | Target |
| --- | ---: | ---: |
| Resources | 418 | 600+ |
| Standalone browsers | 84 | 120+ |
| Embedded and device browsers | 88 | 100+ |
| In-app browsers | 22 | 35+ |
| Extensions | 13 | 50+ |
| Automation and AI | 40 | 70+ |
| Cloud browsers | 19 | 25+ |
| Publications | 8 | 50+ |
| Release events | 161 | 300+ |
| Tracked channels | 35 | 60+ |
| Project image coverage | 92.1% | 97%+ |
| Pending start.me bookmarks | 12 | 0 |

### Additional ideas to evaluate

- Tracked under 2.7.0. **Browser World Map.** Explore publisher and product geography with separate origin and headquarters evidence.
- Consolidated into the reserve ideas. **Browser Market Share.** Compare historical browser and engine usage with licensed sources and sampling notes.
- Tracked under 2.8.0. **Browser Family Tree.** Offer a chronological lineage view of the DNA data.
- Tracked under 2.12.0. **Browser Change Monitor.** Trace field-level product changes and their sources.
- Tracked under 2.10.0. **Browser Independence Index.** Propose transparent measures of dependence on Chromium, Gecko and WebKit. Document limitations before scoring.
- Tracked under 2.1.0. **Research Dashboard.** Show progress, missing evidence and freshness.
- Tracked under 2.12.0. **What’s New.** Filter catalog history to 7, 30 and 90 days.
- Consolidated into the reserve ideas. **Alternative To.** Find alternatives using verified features and explicit matching criteria.

## Embedded & Device Browsers

- [x] Introduce the Smart TV category with Samsung, LG, Amazon and Hisense device evidence.
- [ ] Check standalone LG and Odin launcher icons against official firmware artwork. Check the current Silk icon by region and generation. <!-- B1095 research P2 open - -->
- [x] Add Android TV apps and a version table for Tizen and webOS TV. Keep platform engines distinct from verified browser binaries.
- [x] Document Chrome and Vivaldi on Android Automotive OS with Polestar 2 as a common example.
- [ ] Verify availability by country and software build for Polestar and Volvo. Check account removal and storage across vehicle profiles in a later device review. <!-- B1098 research P2 open - -->
- [x] Document Tesla Model 3, Mercedes-Benz EQB and the historical German BMW ConnectedDrive option separately from Play Store apps.
- [ ] Locate model-specific launcher artwork for Tesla, MBUX and the 2008 BMW browser. Keep manufacturer marks labeled until then. <!-- B1100 research P2 open - -->
- [ ] Check the exact Tesla browser restrictions by build, the platform and installation mode for Vivaldi in the Mercedes E-Class, and the end of the 2008 BMW internet option. Confirm engines and user agents independently. Keep parked-device and multi-profile tests for a later lab review. <!-- B1101 lab P3 deferred - -->
- [x] Add Sony and Microsoft console browsers. Separate Xbox 360 Internet Explorer from Edge.
- [ ] Check PS5 web views separately. The [launch FAQ](https://blog.playstation.com/2020/11/09/ps5-the-ultimate-faq/) describes no dedicated app. Verify current firmware and check for higher-resolution Sony artwork and Xbox-specific tiles. <!-- B1103 research P2 open - -->
- [x] Separate six Nintendo editions, their historical distribution channels and the original and New 3DS specifications.
- [ ] Find square launcher marks for DS, DSi and Wii. Check for a distinct New 3DS icon. Preserve original product art until confirmed. <!-- B1105 research P2 open - -->
- [ ] Verify remaining online compatibility, storage behavior and regional agent strings by firmware in a later lab review. [Nintendo Switch](https://www.nintendo.com/ph/support/qa/detail/34190) has no general browser according to Nintendo. Review restricted system views and Switch 2 separately. <!-- B1106 research P2 open - -->
- [x] Document Firefox Reality and Wolvic with edition-specific XR evidence.
- [ ] Check Lynx builds and regional stores separately. Verify headset permissions, passthrough and storage on hardware in a later review. <!-- B1108 research P2 open - -->
- [x] Compare Meta Quest Browser, Safari on visionOS and Edge on HoloLens 2.
- [ ] Check PICO Browser, Samsung Internet for Gear VR, Android XR Chrome and VIVE Browser against first-party package and retirement records. Seek higher-resolution headset-specific artwork and verify current immersive modes separately by build. <!-- B1110 research P2 open - -->
- [x] Document Kindle and Kobo browser scope and reading features.
- [ ] Check newer Kindle generations, Kobo firmware 6.x and exact rendering engines by model. Look for browser-specific artwork for Kindle and Kobo. Keep hardware checks separate. <!-- B1112 research P2 open kindle-paperwhite-browser -->
- [x] Document PocketBook Verse Pro, Sony PRS-T2 and BOOX NeoBrowser. Record Kobo’s hotspot instructions separately from browser availability.
- [ ] Locate the NeoBrowser launcher icon and higher-resolution Sony and PocketBook marks. Confirm engine versions, current website compatibility and post-reset storage on specific firmware. Review NOOK and tolino by generation before adding them. <!-- B1114 research P2 open - -->
- [x] Compare Amazon Silk and the historical Firefox edition on Echo Show.
- [ ] Check Echo Show launcher changes by generation and region. Verify the shipped Firefox engine against release evidence. The archived debug target alone cannot identify it. <!-- B1116 research P2 open - -->
- [x] Cover Assistant web access, Samsung Family Hub Internet, LG StanbyME and Yandex Station Duo Max. Separate product specifications from hardware observations.
- [ ] Verify model and firmware coverage for Nest Hub, third-party Assistant screens and Gemini for Home. Check Meta Portal, SberPortal and Lenovo separately. Find dedicated browser marks for Assistant and StanbyME. <!-- B1118 research P2 open - -->
- [ ] Confirm Family Hub 8.5 availability by region and browser engines by firmware. Test shared history, profile changes and deletion on physical displays later, including local query history on Duo Max. <!-- B1119 research P2 open - -->
- [x] Document Chromium and Firefox selection on Raspberry Pi OS and the historical Raspbian Epiphany package.
- [ ] Verify exact browser packages by dated Full image and architecture. Compare the OS edition table with the release announcement before inferring preinstallation. Check current Vivaldi ARM64 support on Pi separately from its older ARMhf guide. Confirm NetSurf in specific RISC OS Pi images. <!-- B1121 research P2 open - -->
- [x] Compare Armbian desktop tiers and DietPi browser choices. Record ROCK 5B, Orange Pi 5, VisionFive 2 and ODROID-N2 as hardware examples.
- [ ] Verify installed package versions and browser artwork on dated images. Check graphics acceleration, display sessions and profile persistence on hardware later. Review DietPi kiosk mode separately from desktop installation. <!-- B1123 research P2 open - -->
- [x] Document three desktop browsers on Steam Deck. Keep handheld console records in Gaming Consoles.
- [ ] Verify current SteamOS first-launch prompts, installed Flatpak revisions and per-user data retention on hardware. Check ROG Ally and Legion Go against vendor-specific guidance. <!-- B1125 research P2 open - -->
- [x] Distinguish Android enterprise browsers and Velocity web sessions from Steam Deck desktop packages.
- [ ] Check current scanner SDKs, Android WebView versions and the reset of cookies and saved credentials between shifts on physical terminals. Confirm Honeywell and Datalogic rendering engines by package. <!-- B1127 research P2 open - -->
- [ ] Review [Web Crawler for Flipper Zero](https://github.com/jblanked/WebCrawler-FlipperZero) as an HTTP client. Its documentation describes saving responses through external hardware. Establish interactive page navigation before classifying it as a browser. Review historical Palm and Pocket PC browsers separately. <!-- B1128 research P2 open - -->
- [x] Trace PIP, PaperWeb and the PaperOS browser to primary sources. Separate standalone and integrated editions.
- [ ] Find a dedicated PIP logo and a standalone PaperWeb mark. Confirm current board compatibility, link navigation and SD file retention on hardware. Verify PicoCalc and Raspberry Pi Pico W candidates separately. <!-- B1130 research P2 open - -->
- [x] Distinguish local rendering, gateway reading and remote displays. Include project artwork and document its origin.
- [ ] Verify the missing Babe32 license file, find dedicated Microbrowser and Tab5 Web Display marks and check the supported physical panel revisions. Confirm link navigation in signalwerk/mini-browser before inclusion. <!-- B1132 research P2 open - -->
- [x] Compare dedicated kiosk applications for Android and iPad with edition-specific store artwork.
- [ ] Verify the current Kiosk Pro Lite engine after the version 12 changes. Test exit restrictions, idle resets and storage on managed devices before making isolation claims. <!-- B1134 research P2 open - -->
- [x] Separate browser modes and managed ChromeOS web deployments from dedicated applications.
- [ ] Verify download retention, crash recovery, permission prompts and relaunch on managed hardware. <!-- B1136 lab P3 deferred - -->
- [x] Compare Porteus Kiosk with iCab kiosk mode on macOS. Record the two Porteus browser choices separately.
- [ ] Verify persistence after timeout and restart on physical kiosks. Check iCab 6 tab controls and session cleanup with a fresh Mac profile. <!-- B1138 lab P3 deferred - -->
- [x] Compare SiteKiosk Online, KioWare for Windows and Android, and SureFox for Android and Apple mobile devices.
- [x] Record the October 2026 SureFox Android WebView cache note and WKWebView support in iOS 2.19.
- [x] Confirm the platform WebView subclass in the official SureFox 16.00000 Android package. Check the universal iPhone and iPad listing for release 3.25.1.
- [x] Map Android WebView defaults for Google Mobile Services and stock AOSP, including the older Chrome fallback rules.
- [ ] Record the current WebView package and version per Android build and verify the loaded provider inside SureFox. <!-- B1143 lab P3 deferred surefox -->
- [x] Compare the 42Gears Android manifest against the US Play listing and record the direct APK certificate fingerprint.
- [ ] Compare an authorized Play installation of SureFox 16.00000 (base and any splits) with direct build 4000. Verify version code, signer lineage, WebView usage and cache behavior after reboot on each channel. <!-- B1145 lab P3 deferred surefox -->
- [x] Compare SureFox 3.25.1 metadata in the US, Germany and Japan against Apple’s regional engine rules.
- [ ] Obtain a version-specific 42Gears statement or authorized build evidence for iPhone and iPad separately. Check the view class, engine and any regional entitlement for 3.25.1 or a named successor. Keep platform policy out of confirmed engine filters. <!-- B1147 research P2 open surefox -->
- [x] Compare the documented logout triggers and HTML5 storage controls of the SiteKiosk Classic Windows Chrome and IE skins.
- [ ] Test a named Classic Windows build per supported skin with synthetic data. Compare last-window close, logout, screensaver and restart. Record cookie, cache and DOM storage settings, then check cookies, HTTP cache, localStorage, IndexedDB and service worker caches where supported. Check Android separately. <!-- B1149 lab P3 deferred sitekiosk-classic -->
- [x] Trace the SiteKiosk Classic icon to the Android launcher resource in build 8554.
- [x] Separate SiteKiosk Classic and KioWare Classic from the current product profiles.
- [x] Check SiteKiosk Classic Android compatibility and update policy independently of the sales cutoff.
- [ ] Find a dated vendor policy for assistance under existing Classic Android contracts. Keep the Windows 2030 deadline separate. <!-- B1153 research P2 open sitekiosk-classic -->
- [x] Trace Classic 7.4.0 through 7.6.0 announcements, the IE support policy and historical session-end options.
- [x] Disambiguate the Android Lite reference in the 2017 announcement and check the annual support renewal rule.
- [x] Trace Arquivo.pt’s 2020 vendor feed, 2021 Classic order form and 2022 mobile redirect. Distinguish the mobile 404 from the www download category.
- [x] Recover the www KWClassic trial page in CC-MAIN-2020-05 with edition-specific sizes and versions.
- [x] Match the public 7.7.0 trial listings to the manual filenames and exclude the separate Classic Browser 7.3.0 download.
- [x] Compare nine vendor trial listings and trace the September 2021 redirect to Windows 8.29. Keep the redirect separate from retirement dates.
- [ ] Find a vendor-published digest and Authenticode report for each 7.7.0 trial, Lite (`KioWareLiteSetup.exe`) and shared Basic/Full (`KioWareSetup.exe`). Match the exact build, signer, timestamp and verification date. No installer signature has been established from the archived pages. <!-- B1160 research P2 open kioware-classic -->
- [x] Identify the legacy Lite help paths from the archived guide index link and vendor FAQ. Record archive coverage in the [guide](docs/browsers/device-browsers.md#finding-the-original-lite-manual).
- [x] Retry both archives. The Common Crawl API timed out, but the public cluster indexes and WARC ranges yielded vendor histories and trial metadata.
- [ ] Revisit Wayback Machine for independent captures when available. The December 30 retry returned HTTP 429. <!-- B1163 research P2 recheck kioware-classic -->
- [x] Corroborate both Dutch IFV version references against the [vendor histories](docs/browsers/device-browsers.md#common-crawl-release-evidence). The requirements alone do not establish installations.
    - [IFV 2019, p. 27, item 11](https://arquivo.pt/noFrame/replay/20210224011701id_/https://ifv.nl/examens/documents/20190805-uitvoeringregeling-accreditatie.pdf#page=27) lists Lite 7.2.1 alongside Windows 7 and IE9. PDF SHA-256 `61a9a1ffa5a955c05557a8ebf4e1e2273c224a3b401ce21348832119233744a7`.
    - [IFV 2020, p. 21, item 11](https://arquivo.pt/noFrame/replay/20210224011616id_/https://ifv.nl/examens/documents/202007-uitv-reg-accreditatie-brandweeronderwijs.pdf#page=21) lists Lite 7.7.0 alongside Windows 10 and IE11. The Lite trial listing independently confirms this version. PDF SHA-256 `095275c7da7ab1ba6deed71ff988240c62405d866f83ef5c083419e0757ca60f`.
    - [IFV 2021, p. 21, item 11](https://arquivo.pt/noFrame/replay/20210911140544id_/https://ifv.nl/examens/documents/202105-uitvoeringsregeling-accreditatie-brwonderwijs.pdf#page=21) recommends a Chromium-based KioWare option without a Classic version.
- [x] Confirm Windows Lite 7.6.0 in the dedicated Lite version history.
- [ ] Determine whether 7.2.1 had its own Lite installer. The release entry excludes Lite and Basic from the fix. <!-- B1169 research P2 open kioware-classic -->
- [x] Compare the 2018 and 2021 Classic pricing sheets with the two support FAQs. Separate Full client coverage from KioCloud and server maintenance.
- [ ] Confirm the final build and a dated end-of-support notice for each Classic edition. Check whether contracts for Classic Basic and Full explicitly include the general 30-day period. Neither purchase coverage nor IE desktop retirement dates establish Classic retirement. <!-- B1171 research P2 open kioware-classic -->
- [x] Separate historical cache options, session duration and attract screen behavior from Classic factory settings.
- [x] Locate the [original installation and session chapters](docs/browsers/device-browsers.md#original-windows-manuals-and-trial-packages). Verify selective cache rules and automatic cookie removal when clearing cache.
- [x] Verify [Classic Basic and Full client features](docs/browsers/device-browsers.md#classic-basic-and-full-licenses) against both product pages and distinguish XML configuration from central management.
- [x] Check the Lite, Basic and Full Configuration Tool descriptions for initial cleanup values. Only the required start page is identified.
- [ ] Confirm factory settings in clean 7.7.0 configurations for Lite, Basic and Full separately. The manual images are examples. <!-- B1176 lab P3 deferred kioware-classic -->
- [ ] Lite 7.5.0 — verify which cache and cookie options were enabled by default. <!-- B1177 research P2 open kioware-classic -->
- [ ] Basic 7.6.0 — find a factory settings record for cache and cookie removal and exceptions, independent of Lite. <!-- B1178 research P2 open kioware-classic -->
- [ ] Full 7.6.0 — verify initial cache and cookie settings before any management policy or imported configuration. <!-- B1179 research P2 open kioware-classic -->
- [x] Compare [7.7.0 session controls](docs/browsers/device-browsers.md#session-timers-and-reset-behavior) across the Lite and shared Basic/Full manuals, including timer interactions, session-end redirects and default printer limitations.
- [x] Compare [Classic monitoring](docs/browsers/device-browsers.md#remote-monitoring-in-classic) in the 2019 Windows chart with the license selector and server settings. Separate printer output, queue monitoring, PJL status and paper retraction.
- [ ] Locate an order sheet or license matrix naming Remote Monitoring as a separate model. Verify local client features, reports, content delivery and server rights independently. <!-- B1182 research P2 open kioware-classic -->
- [ ] Match each [Classic printer](docs/browsers/device-browsers.md#classic-printer-support) to driver versions, connection types, sensor support and retraction. Keep network PJL support open for any documented exceptions. <!-- B1183 research P2 open kioware-classic -->
- [ ] Find edition-specific initial values for duration, inactivity, print queue and session-end URL. Keep runtime retention and server logout tests separate from documentation review. <!-- B1184 research P2 open kioware-classic -->
- [x] Document KioWare OS for Linux separately with its Chromium browser and configurable session-end actions.
- [ ] Verify current Linux image versions, browser builds and cleanup on hardware. Clarify ChromeOS packaging before adding a deployment profile. Check current KioWare client engines against the vendor example. <!-- B1186 lab P3 deferred kioware-os,kioware -->
- [x] Cover Android System WebView, GeckoView, WKWebView, Microsoft Edge WebView2 and Amazon WebView as components.
- [x] Compare Chromium embedding in CEF, Electron and Qt WebEngine with the WPE port of WebKit for embedded Linux.
- [ ] Check vendor backports and downstream WPE builds on specific devices. Verify the distribution of Qt WebEngine modules and licenses per build. Look for a dedicated module mark. <!-- B1189 research P2 open - -->
- [x] Add WebKitGTK and Ultralight with a WebKit port comparison and a link to the existing WebKitGTK release channel.
- [ ] Find dedicated WebKitGTK artwork. Verify distribution backports, Ultralight console SDK availability by target and storage behavior in current host builds. <!-- B1191 research P2 open - -->
- [x] Compare Tauri 2 system WebViews and the Windows fixed runtime option with NW.js SDK and Normal builds.
- [ ] Verify runtime overrides and data-store locations in packaged Tauri and NW.js apps. Keep results specific to the host version, OS and packaging method. <!-- B1193 lab P3 deferred tauri,nwjs -->
- [ ] Confirm current Amazon WebView coverage and update paths per Fire OS build. Check host-specific profile isolation and storage removal on physical devices. Find dedicated WKWebView and AWV artwork if published. <!-- B1194 research P2 open - -->
- [ ] Confirm whether HiBrowser and Odin share code. Check the regional availability of JioSphere and TV Bro package variants. <!-- B1195 research P2 open - -->
- [ ] Check exact firmware builds, JavaScript capabilities, user agents, update paths and storage only with model-specific evidence. Defer device lab work. <!-- B1196 research P2 open - -->

## In-App Browsers

- [x] Third group, part one. Compare Google app search links and Gmail message links. Keep app identity separate from the browser provider.
- [x] Third group, part two. Check Slack, Discord and Bluesky mobile link routes against release notes and source revisions.
- [x] Confirm ordinary LINE link handoff parameters and their LIFF exclusion. Keep the default engine open.
- [ ] Seek current mobile evidence for Slack on Android and Discord on iOS. Check Bluesky release mapping before inferring browser state from Expo documentation. <!-- B1203 research P2 open slack-in-app-browser -->

- [ ] Resolve Telegram’s no-history statement against the pinned Android non-bot WebView history writer. Map source to signed build before testing persistence, restart, cache clearing and private state in an isolated environment. Keep iOS separate. <!-- B1205 research P2 open telegram-in-app-browser -->
- [ ] Seek a VK publisher reference for ordinary outbound links, including iOS. Confirm the underlying engines of current Instagram and WeChat builds. Separate Mini Apps from regular navigation. <!-- B1206 research P2 open vk-in-app-browser -->

- [x] Complete the first group with TikTok, Telegram, WeChat and VK. Check mobile implementations separately.
- [x] Review Messenger, LinkedIn, Reddit and Snapchat. Retain the date and platform for each implementation claim.
- [ ] Confirm Snapchat Android link handling outside ads and recheck current versions of Messenger, LinkedIn and Reddit before updating historical observations. <!-- B1210 research P2 open snapchat-in-app-browser -->
- [x] Review LINE and LIFF, KakaoTalk and Viber. Distinguish the two LINE contexts under a single host filter.
- [ ] Verify the ordinary LINE browser engine independently of LIFF. Confirm Viber link settings per OS and build, and check KakaoTalk account-dependent behavior. Defer runtime experiments. <!-- B1212 research P2 open line-in-app-browser,liff-in-app-browser -->
- [ ] Verify current app versions, user agents, cookie boundaries, history, external handoff and script behavior per platform. Do not infer monitoring from the presence of a WebView. <!-- B1213 lab P3 deferred - -->

## Chinese browsers and embedded components

- [x] Add ArkWeb, Tencent X5, UC Kernel, mPaaS, AMPE, WindVane and the Alipay and Taobao web views. Scope the evidence to the documented integration.
- [ ] Look for standalone marks for ArkWeb, UCCORE, mPaaS, AMPE and WindVane. The catalog labels the original organization or host artwork. <!-- B1218 research P2 open - -->
- [ ] Find current Taobao and Alipay documentation for arbitrary external links. The available material covers shopping or payment pages. Verify the actual runtime per signed build in a later lab review. <!-- B1219 research P2 open taobao-in-app-browser,alipay-in-app-browser -->

- [x] Publish Huawei, Lenovo, Mi, Quark, QQ and the two 360 desktop lines. Keep UC Browser as its own record.
- [ ] Verify Lenovo mobile distribution, QQ per-platform runtimes and 360 regional builds. Look for larger edition-specific artwork for both 360 products. <!-- B1222 research P2 open lenovo-browser,qq-browser -->

- [ ] Check edition and distribution per region for [HUAWEI Browser](https://consumer.huawei.com/en/mobileservices/browser/) and [Mi Browser](https://trust.mi.com/docs/miui-privacy-white-paper-global/4/7/). The Xiaomi source covers MIUI 13. Verify current builds separately. <!-- B1224 research P2 open huawei-browser -->
- [x] Review [Lenovo Browser](https://lestore.lenovo.com/detail/L80050) for Windows 10 and later. Do not apply the Chromium claim to mobile software.
- [x] Compare [Quark](https://www.quark.cn/documents/help/get-started) with the existing [UC Browser](https://www.ucweb.com/) entry. Check [Alibaba’s positioning](https://home.alibabagroup.com/en-US/document-1837325276262957056) and avoid sharing engine evidence between products.
- [ ] Verify [QQ Browser](https://www.tencent.com/zh-cn/products/qq-browser/) by edition. Document [Tencent X5](https://x5.tencent.com/) and [Huawei Web components](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/web-component-overview) separately. An available SDK does not establish the runtime of a particular host. <!-- B1227 research P2 open qq-browser,arkweb,tencent-x5 -->
- [x] Review [360 Secure Browser](https://browser.360.cn/) by desktop edition. Distinguish it from 360 Extreme Browser.
- [x] Follow [Alibaba Cloud’s UC to mPaaS migration notice](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/uc-key-stop-service-and-mpaas-kernel-replacement-announcement) by SDK version before attributing a kernel to an application.
- [x] Separate [Alipay Mini-Program Engine](https://open.alipay.com/channel/ampe.htm) from ordinary web links in Alipay. Limit both in-app profiles to documented web entry points.

## Browser provenance follow-up

- [ ] Confirm the Loona shutdown year, Orbitum maintenance status, the last Rambler build and the Atom end date from publisher archives. Check whether Internet@Mail.ru warrants a separate edition record. <!-- B1234 research P1 open loona-browser,orbitum -->
- [ ] Check upstream licenses and current distribution for Aurora Browser and Chromium-Gost. Seek independent project-origin evidence before broadening the latter’s contributor attribution. Keep binary and network testing separate from these editorial precautions. <!-- B1235 research P2 open - -->
- [x] Replace eight browser placeholders with local product artwork. See [edition evidence](web/ASSETS.md#browser-marks-reviewed-for-1171).
- [ ] Check the Windows Atom installer icon against the Android product mark when an authenticated historical source is available. Look for a higher-resolution original Nichrome PNG from Rambler. The 2011 archive provides 90 px. <!-- B1237 research P2 open atom-browser -->

## Publisher countries

- [x] Add source-backed publisher country flags to compact cards and full profiles. Show the organization and evidence, preserve ambiguity for international projects and distinguish publisher location from ownership, user jurisdiction and hosting.

- [x] Check the Brooklyn addresses in the Arc and Dia agreements separately from the Atlassian acquisition. Record AOL's historical headquarters for Navigator 9 and the documented bases of 13 other products.
- [ ] Check for superseding regional agreements. Keep Chromium, KDE applications, GNOME Web and Mullvad Browser unassigned. A foundation address or the location of one partner does not locate the development team. Resolve Maxthon’s two offices and UCWeb’s historical operating entity before choosing a country. Never assign a flag from the domain suffix, interface language or hosting IP alone. <!-- B1244 research P2 open - -->

## Platform icons

- [x] Show local accessible platform symbols on compact and expanded cards. Use reviewed editions for both badges and filters.
- [x] Expand documented editions for 16 browsers and add host browser labels for 16 extensions and integrations. Separate web interfaces, containers and host operating systems.
- [x] [1.89.0 artwork review](reports/2026-12-30/artwork-1.89.0.md) and [badge totals](reports/icon-coverage.md#badge-coverage). The 20 pending marks remain open in the [review queue](reports/artwork-review.yaml).
- [ ] Recheck regional storefronts for the legal provider of each edition. The Google US terms identify Google LLC only. Keep Nintendo corporate and regional publishing entities distinct. Do not infer firmware availability from a flag. <!-- B1251 research P2 open - -->
- [ ] Verify UC Browser iOS publisher continuity, Maxthon TestFlight scope, Chromium Android distribution, alternative extension stores and current SessionBox variants. Confirm native Camoucat hosts independently of emulated identities. Keep archived installers and device testing separate from documentation review. <!-- B1252 research P2 open uc-browser,maxthon -->
- [ ] Review unassigned libraries by named runtime and distributor. Do not infer OS support from a programming language or the OS offered inside a hosted session. <!-- B1253 research P2 open - -->

## Lifecycle labels

- [x] Add historical products and separate evidence-backed Historical and Outdated filters and badges for cards and details. Keep platform exceptions visible.

- [ ] Verify generation-specific Flash Player artwork before replacing the plug-in symbol. Check the status of Bromite and Lightning with maintainers before applying Outdated. Keep future shutdown announcements separate. <!-- B1259 research P2 open adobe-flash-player -->
- [ ] Review historical mobile browser editions and earlier Netscape generations with dated evidence. <!-- B1260 research P2 open - -->

## Catalog metadata follow-up

- [ ] Verify dated incorporation records for Mullvad VPN AB, the current intermediate holding structure of Google LLC and the precise legal publisher behind each Mozilla extension. Keep project roles separate from title to software. <!-- B3011 research P2 open mullvad-browser,google-chrome,facebook-container,multi-account-containers -->
- [ ] Source organization-specific icons for Alphabet, Amagicom, Mullvad VPN and the Tor Project. Review any updated Atlassian purchase allocation before revising the March 2026 filing figures. <!-- B3012 research P2 open google-chrome,mullvad-browser,tor-browser,arc,dia -->

- [ ] Verify fork dates for Cromite, Iceraven and Helium against original announcements or dated upstream references before adding timeline events. <!-- B3010 research P2 open cromite,iceraven,helium -->

- [ ] Verify parent jurisdiction for Amagicom separately from the distributor’s postal address. Check additional regional offices and development locations against dated first-party sources before mapping them. <!-- B3009 research P2 open mullvad-browser,tor-browser,vivaldi -->


- [ ] Check standalone installation, icon crops, offline cold starts, interrupted writes and quota eviction on physical iOS and Android devices. Confirm storage sharing with the browser before promising workspace portability. <!-- B3008 lab P3 deferred - -->


- [ ] Check IndexedDB eviction and private browsing behavior on mobile Safari and Firefox with disposable profiles. Preserve missing IDs until a replacement is verified. <!-- B3007 lab P3 deferred - -->


- [ ] Check edition-specific service dependencies before expanding Browsers without Google Services. Document optional components and proxies separately. Defer runtime network verification to controlled tests. <!-- B3006 research P2 open helium,ungoogled-chromium -->


- [x] Validate the official qutebrowser SVG and replace the PNG with the static mark. <!-- B3004 research P3 open qutebrowser -->
- [ ] Expand field-level sources for edition claims where Compare links to a catalog profile. Keep unknown mobile runtimes explicit. <!-- B3005 research P2 open google-chrome,mozilla-firefox -->


- [ ] Recheck current Windows notices for both 360 editions and verify the Loona shutdown year when official pages return. <!-- B3001 research P2 recheck 360-extreme-browser,360-secure-browser,loona-browser -->
- [ ] Verify regional store sellers separately from corporate ownership and compare paid feature limits by market. <!-- B3002 research P2 open uc-browser,yandex-browser,mi-browser -->
- [ ] Confirm the active LibreWolf forge after the GitLab archive and find Focus-specific release evidence separate from Firefox iOS tags. <!-- B3003 research P2 open librewolf,firefox-focus -->


- [x] Trace Lightning 5.1.0 to the F-Droid build recipe and tagged WebView source. Check Iceraven 2.55.0 release metadata, Fenix baseline and artwork.
- [ ] Confirm Lightning Google Play availability by region and any later distributed builds. Check Iceraven APK signatures and installed identities separately. Confirm Fulguris license exceptions by file and distinguish its three distribution icons. Keep Android profile paths, data removal and runtime comparisons for a separate device study. <!-- B1265 research P2 recheck lightning-browser -->

- [ ] Check release and storage documentation for Angelfish, Konqueror and Otter Browser. Review Konqueror file-level licenses and package-specific Qt backends. Retain historical scope for Kiwi Browser. <!-- B1267 research P2 open angelfish -->

- [x] Check [Lunascape desktop and UC Browser for Android](docs/browsers/directory.md#edition-specific-evidence) by edition and identify the [current directory](https://truth-hounds.org/compendium/) separately from [The Hound](docs/browsers/products/the-hound.md).
- [ ] Obtain build-specific evidence for Lunascape 0.50.1, the current Phoebe alpha and both mobile editions. Confirm the UC desktop engine and the Android U4 revision. Keep the historical Phoebe beta and the regional Android listing scoped to those editions. <!-- B1270 research P1 open lunascape -->
- [x] Review the 12 repository license gaps from the December 29 catalog pass. Record SDK, document and README declarations separately from repository-wide licenses.
- [x] Review the seven remaining repositories at pinned revisions. Keep distribution terms, package metadata and publication rights separate. The offline missing-metadata report uses each unresolved record’s `licenseFollowUp` even when a license note is present.
- [ ] Verify the Phoebe desktop agreement given the different scopes of sections 1.1 and 2.2 of the [group terms](https://terms.gu-group.com/terms). Check redistribution of Maxthon release files separately from the [end-user license](https://www.maxthon.com/en/docs/eula/). <!-- B1273 research P2 open - -->
- [ ] Obtain explicit licenses for AdsPower localAPI examples, GoLogin’s Python SDK, Runable’s mini-browser CLI and npm package, and Noi’s public resources and desktop binaries. Recheck release-specific notices later in authorized disposable environments if public documentation remains insufficient. <!-- B1274 research P2 open - -->
- [ ] Verify the 2026 fingerprinting [code and datasets](https://fingerprinting.study/download.html) separately. Only the extended paper has a confirmed CC BY 4.0 notice. <!-- B1275 research P2 open - -->
- [ ] Verify a standalone license for vibetest and the scope of any licenses outside the three Kameleo SDK directories or W3C documents. <!-- B1276 research P2 open - -->
- [x] Review the 20 channel and storage gaps across 17 resources. Record the scope of [release and storage evidence](docs/browsers/directory.md#release-channels-and-profile-storage) and distinguish Opera GX Early Bird from update channels.
- [x] Record [Fedora 44 IceCat profile files](docs/browsers/directory.md#gnu-icecat-on-fedora-44) from the pinned RPM and [historical Windows Standard cleanup](docs/browsers/products/the-hound.md#profile-retention-and-releases) from the April 2024 partner article.
- [ ] Obtain current build numbers, release notes and update tracks for The Hound on Windows and macOS. Check profile location, sync and persistence with the publisher. Standard and PRO were edition names. Defer normal exit, restart and crash checks for cookies, search history and site data to authorized disposable environments. <!-- B1279 research P1 open the-hound -->
- [ ] Follow up on channels beyond public release records. Check Epic and UC desktop and Android tracks, SessionBox Workstation, post-sunset SigmaOS availability, Dolphin Anty and Incogniton desktop app versus browser component versions, and MoreLogin preview eligibility. Avoid inferring current support from past versions. <!-- B1280 research P2 open - -->
- [ ] Confirm regular UC Browser profile persistence, current Iron locations by platform, released Nook behavior, Bromite cookie retention and Onion Browser cleanup timing. Check cookie sharing separately from iCloud items in iCab and Safari Technology Preview. Verify SigmaOS session sync availability before relying on its policy. <!-- B1281 research P2 open uc-browser -->
- [ ] Defer disk, restart and crash tests for private modes in Blisk, Cromite, Nook, iCab and UC Browser, domain exceptions in Onion Browser and cross-device cookie checks to authorized disposable environments. <!-- B1282 lab P3 deferred - -->
- [ ] Defer installation, VM work and runtime measurements. With authorized disposable environments, verify profile boundaries, shared passwords, persistence after normal exit and crashes, and actual update behavior for the documented editions. <!-- B1283 lab P3 deferred - -->

## OSINT source review

- [x] Review [CrawlRoute](https://crawlroute.com/) in 1.75.0. See the [comparison report](reports/discovery/crawlroute.md) and [manual refresh procedure](scripts/discovery/README.md). No documented public feed, public API, bulk reuse license or numerical rate limit was identified. Recheck before scheduling collection.

### CrawlRoute follow-up plan

Proposed milestones. Verify each product against primary sources, check repository and licensing, obtain original icons with attribution, and refresh discovery decisions. Include English documentation, offline and browser tests, release notes, staged commits, tags and deployed site verification. Keep unresolved items here.

- [x] 1.76.0 — Cloud browsers and infrastructure. Review Browserbase, Anchor Browser, BrowserCloud, Steel, Kernel, AdsCrawl, Remote Browser, Lexmount Browser, HeadlessBrowserAPI, StealthBrowser, Surfsky and Scrapeless. Resolve the Selenium and Readability matches before extending existing records.
- [ ] Confirm the operator relationship between AdsCrawl, its site copyright holder and CrawlRoute. Check the Remote Browser repository license, current engines behind HeadlessBrowserAPI endpoints, exact hosted builds, and Scrapeless recording defaults by client. Verify individual origins and platforms before assigning country or OS badges. Keep provider performance and isolation claims unverified pending controlled tests. <!-- B1294 research P2 open - -->
- [x] 1.77.0 — AI agents and Browser DNA. Review Browser Use, Browser Use Cloud, Stagehand, Notte and ClawEngine.ai. Source the links to Browser Harness, Browserbase MCP and related platforms.
- [ ] Check package-specific license evidence for the [Browser Use Cloud SDKs](https://github.com/browser-use/sdk), exact ClawEngine browser builds, Notte hosted engine versions and publisher-country evidence for Stagehand, Notte and ClawEngine. Verify profile isolation and recording retention separately on authorized test deployments. <!-- B1296 research P2 open - -->
- [x] 1.78.0 — Crawling and parsing. Review Crawl4AI, Scrapling, Crawlee Python, DrissionPage, feapder, scrapy-redis, selectolax, jsoup, Nokogiri, goquery and Parsel. Compare language, selectors, recovery, encoding and licenses using the malformed HTML exercise.
- [ ] Find dedicated project marks for scrapy-redis, goquery and Parsel. The reviewed project trees and documentation did not establish independent marks. Do not substitute a sponsor, package host or upstream project. <!-- B1298 research P2 open - -->
- [ ] Check release-specific terms for Crawl4AI, DrissionPage and feapder against packaged notices. Extend the parser exercise to conflicting encoding declarations and additional malformed inputs. Retain the original UTF-8 control. <!-- B1299 research P2 open - -->
- [ ] Reconcile CrawlRoute source identities for DrissionPage, goquery, jsoup, Parsel, scrapy-redis and selectolax. The snapshot has only a shared GitHub host and a name match. Preserve both implementations for the Crawlee entry and verify multi-target matching separately. <!-- B1300 research P2 open - -->
- [x] 1.79.0 — Web capture and preservation. Compare ApiFlash, Screenshot Machine, ScreenshotAPI, Screenshotlayer, ScreenshotOne and ScreenshotAPI.net. Distinguish full-page capture, PDF rendering, scheduled capture, change monitoring and archives.
- [ ] Verify PDF support for ApiFlash and Screenshotlayer, native schedules for both and Screenshot Machine, and provider-side image comparisons for services other than ScreenshotAPI.to. Verify replay separately from job history. <!-- B1302 research P2 open - -->
- [ ] Confirm Screenshot Machine and Screenshotlayer engines, Screenshotlayer WebP support and archived reference license, and any official ScreenshotAPI.net repository. Defer hosted tests to an authorized synthetic fixture. <!-- B1303 research P2 open - -->
- [x] 1.80.0 — Visual extraction and web data APIs. Triage the platform and API rows, including Browse AI, Axiom.ai, Octoparse, ParseHub, Zyte, Jina Reader, Context.dev, Diffbot and Tavily. Verify the Blood Browser relationship and distinguish ScrapeGraphAI hosted service from library.
- [ ] Recheck [Parse](https://parse.bot/) after January 15, 2027 before marking it retired. Verify any migration and data deletion separately. <!-- B1305 research P1 deferred parse-bot 2027-01-16 -->
- [ ] Check repository licensing for Scrapfly, ScrapingAnt and ScrapingBee against package declarations. Verify the relationship of Spider Cloud to the Rust project and identify an official Olostep SDK before linking it. <!-- B1306 research P2 open - -->
- [ ] Look for a standalone Houyi Collector icon. Keep the official wordmark emblem until confirmed. <!-- B1307 research P2 open - -->
- [ ] Verify any production use of Blood Browser by Context.dev separately. Do not infer hosted retention or telemetry from the ScrapeGraphAI library. Defer live account, model and export tests to a controlled environment. <!-- B1308 research P2 open - -->
- [x] 1.81.0 — HTTP and data processing. Evaluate HTTPX, aiohttp, curl and jq. Route tutorials and standards to the field guide.
- [ ] Verify GET redirects, inactivity versus total deadlines and connection reuse on pinned HTTP client versions using controlled local fixtures. Check distribution-specific curl protocol and TLS backends before adding build claims. <!-- B1310 research P2 open - -->
- [x] 1.82.0 — Compare all 25 [glossary topics](https://crawlroute.com/glossary/) with the browser glossary. Write original definitions, examples, ambiguities, standards references and product links. Add search and alphabetical navigation.
- [ ] Revisit the [25-topic map](reports/discovery/glossary.md) when the source index changes. Verify provider-specific session affinity, consent for residential endpoints and retry quotas separately. Do not generalize them from glossary examples. <!-- B1312 research P2 open - -->
- [x] 1.83.0 — Extend Release Tracker. Review [updates](https://crawlroute.com/updates/) against official feeds. Separate publication, discovery and verification dates, archived additions, versions, security and engine changes, features, API changes, retirement, repository moves, license changes and acquisitions.
- [x] 1.84.0 — Browse by use case. Link filters for browser choice, privacy, engines, automation, AI agents, extraction, capture, monitoring, cloud and historical browsers. Evaluate hosting, source, cost, account, API, GitHub, documentation and maintenance filters. Add use cases, limitations, related tools, sources, updates and verification dates to profiles.
- [ ] Extend [access coverage](data/access.json) beyond the first 31 products. Recheck the 32 missing account decisions and 24 missing card decisions by offer. Document regional taxes, renewal dates, automatic top-ups, annual commitments, checkout currencies and changes to credit limits. Keep missing quotes separate from free plans. Confirm Kameleo, GoLogin, AdsPower and Octo deployment scope and the cost of self-managed Firecrawl. Check eligibility against official written terms without creating accounts or making purchases. <!-- B1315 research P2 open - -->
- [ ] Verify maintenance policies per edition with dated primary sources. Check custom documentation paths and deployment options without explicit channel or storage labels. Review unmatched resources before adding further scenarios. <!-- B1316 research P2 open - -->
- [x] 1.85.0 — Evaluate scheduled GitHub Actions after checking permissions. Consider daily update checks, weekly sitemap and changed-page discovery, monthly full comparisons and link checks. Add caching, retry windows, snapshot diffs and review gates. Never publish candidates automatically.
- [ ] Review the first scheduled weekly and monthly reports for cache misses, archive rotation, rate limits and sitemap coverage. Verify changed dates and source ownership manually. Revisit text-only changes and new feed formats before expanding the metadata comparison. Keep the 36 remaining release leads in the [review queue](reports/discovery/updates.md). <!-- B1318 research P2 recheck - -->
- [ ] Investigate the eight proxy entries separately for provenance, jurisdiction and privacy evidence before considering inclusion. <!-- B1319 research P2 open - -->
- [ ] Verify AntiDetect Rank ownership and any permission for broader reuse before considering automation. Recheck terms for each directory independently. <!-- B1320 research P2 open - -->
- [ ] Confirm FlashID publisher and edition, DuoPlus browser scope, CloakBrowser vs Manager, current Browserbase MCP upstream and Screaming Frog free limits. Keep cloud phones separate from desktop products. Check hosted Nu availability and higher-resolution artwork. Seek dedicated marks for MarkItDown MCP and Rich Results Test. <!-- B1321 research P2 open - -->
- [x] [Review related directories independently](reports/discovery/directories.md), starting with [Best Antidetect Browser](https://bestantidetectbrowser.com/), then [CloudPhoneNav](https://cloudphonenav.com/), [Useful MCP Hub](https://usefulmcphub.com/), [ProxyVendors](https://proxyvendors.com/), [SocialKit](https://socialkitlist.com/) and [SEO GEO Nav](https://seogeonav.com/).

### Other source reviews

- [x] Review the [2024 presentation transcript](docs/browsers/products/the-hound.md#engine-evidence) for browser lineage, profile retention and distribution. The demonstration used LibreWolf. The Gecko attribution is inferred from upstream documentation.
- [x] Compare [selected original audio and frames](docs/browsers/products/the-hound.md#engine-evidence) with the presentation transcript. Confirm LibreWolf branding, a saved entry in the open session and the historical Windows-only page.
- [ ] Resolve the gaps in the account of persistence after reopening and the exact macOS import process with written publisher documentation. Verify whether current macOS support means a standalone installer or a profile. Track build evidence under [catalog metadata](#catalog-metadata-follow-up). Defer checking runtime versions, manually saved login retention and profile migration to authorized disposable Windows and macOS environments. Keep updates to the curated links separate from software releases. <!-- B1328 research P2 open the-hound -->
- [x] Check [the publisher’s static artwork and public package indexes](docs/browsers/products/the-hound.md#platform-checks-on-29-december-2026). Neither the image date nor the download URL establishes a build version.
- [x] Replace the globe with a [catalog adaptation](docs/browsers/products/the-hound.md#product-artwork) of the hand from the publisher’s static mockup.
- [ ] Check any future standalone Windows and macOS icons and reuse terms against the publisher’s release materials. <!-- B1331 research P2 open the-hound -->
- [ ] Confirm the current engine, license, edition availability, signing identity and extension versions from dated publisher material. Verify package contents only in a later authorized review. <!-- B1332 research P2 open the-hound -->
- [ ] Verify the exact DNSlytics and Chameleon packages mentioned in the article and Tsurugi edition contents. Keep independent listings separate from any bundle claims. <!-- B1333 research P2 open dnslytics,chameleon -->
- [ ] Verify operator support, image providers, API terms, retention and regional differences per search service before adding feature flags. Review search marks for product-specific alternatives to site favicons. <!-- B1334 research P2 open - -->
- [ ] Check for dedicated artwork for the two editorial references. Retain book icons until then. <!-- B1335 research P2 open - -->

## Privacy evidence follow-up

- [x] Verify [Madify 1.2.3 GitHub build provenance and Authenticode status](reports/madify.md#release-files), compare Windows startup traffic with default, empty and synthetic bookmark lists and [replay sync serialization and local cleanup](reports/madify.md#what-sync-copies-and-what-survives-opt-out) with synthetic records.
- [ ] Compare a verified Microsoft Store package and the installed GitHub edition on Windows 10 and 11 using the same WebView2 build. Check package publisher, installed executable signatures, runtime version and the six-hour update interval. <!-- B1340 lab P3 deferred madify -->
- [x] Compare [page and quick translation payloads](reports/madify.md#translation-request-contents) on synthetic text, including hidden and dynamically added elements, without sending data to Google.
- [x] Compare [ten-minute Windows sessions](reports/madify.md#ten-minute-network-tests) against a standalone WebView2 host, test [Ember expiry and private-window restart](reports/madify.md#ember-tabs-and-private-windows) and observe [translation of new content](reports/madify.md#translation-on-windows).
- [x] Compare [normal closure, host termination, process-tree termination and session restore](reports/madify.md#crash-recovery-and-profile-residue) on Windows Server 2025. Scan profile files for readable markers and [compare five storage types across Ember and regular tabs](reports/madify.md#storage-isolation-across-tabs).
- [ ] Resume Madify 1.2.3 isolation tests when disposable Windows 10 and Windows 11 environments are available. Match WebView2 versions and record each OS build and runtime separately. Use synthetic same-origin pages to check cookies, localStorage, sessionStorage, IndexedDB and Cache Storage in both directions. <!-- B1344 lab P3 deferred madify -->
  - [ ] Compare two distinct named profiles with both open, then close and reopen each profile. <!-- B1345 lab P3 deferred madify -->
  - [ ] Compare two simultaneous private windows in one profile and across profiles, with a regular window as a control. Check again after closing one private window and after reopening both. <!-- B1346 lab P3 deferred madify -->
- [ ] Repeat the Madify expiry and restart checks on Windows 10 and 11 with matching WebView2 versions. Test downloads that delay expiry and vary the interval between writing a regular cookie and exiting. <!-- B1347 lab P3 deferred madify -->
- [ ] Compare real application faults and interrupted VM shutdown with forced process stops. Check authorized disposable images for traces outside the readable profile scan, including crash dumps, pagefile, deleted files and compressed or encrypted stores. Keep secure erasure unverified. <!-- B1348 lab P3 deferred madify -->
- [ ] With synthetic pages, check successful translation responses, embedded frames and native quick-translation clicks separately from the offline replay. Measure delayed traffic beyond ten minutes, cache expiry, redirected icons, third-party icon URLs and whether in-progress sync can cause icon requests after opt-out. <!-- B1349 lab P3 deferred madify -->
- [ ] Test Madify sync with a dedicated authorized test account and two isolated devices. Check deletion, in-flight uploads at opt-out, re-sync after clearing history, Drive file removal and OAuth revocation separately. Verify deployed sign-in helper retention independently. Ask whether device-local paths and permissions can be excluded from uploads. <!-- B1350 lab P3 deferred madify -->

- [ ] Track independent retests of current Android and desktop Yandex Browser, Edge device identifiers, Maxthon consent and UC Browser data protection. Record edition, policy and remediation before changing notices. <!-- B1352 research P1 recheck yandex-browser,microsoft-edge,maxthon,uc-browser -->
- [ ] Confirm AdsPower incident scope and remediation against a first-party postmortem. Separate historic incidents from current behavior. <!-- B1353 research P1 open adspower -->
- [ ] Finish a version-by-version review of other browsers, AI agents, hosted automation, profile managers and capture extensions. Prioritize permissions, publisher transfers, retention and update channel integrity. Record package IDs and dates for negative as well as positive findings. Absence of an advisory is not a safety rating. <!-- B1354 research P2 open - -->

## Browser privacy review, December 2026

- [ ] Compare Vivaldi’s documented ID check-in with clean desktop, Android and iOS builds. Confirm Samsung settings by region and Onion Browser behavior with current iOS and Orbot. <!-- B1358 lab P3 deferred vivaldi -->
- [ ] Check the documented DuckDuckGo conversion exception across platforms. Compare Brave regular and Tor window behavior on controlled pages without personal data. <!-- B1359 lab P3 deferred duckduckgo -->
- [ ] Verify distribution overrides for Firefox Developer Edition, Chromium, Chrome for Testing and Safari Technology Preview. Compare Opera and Focus policy statements to current builds. Do not infer behavior from a shared engine. <!-- B1360 lab P3 deferred firefox-developer-edition -->

## Automation and hosted profile follow-up

- [ ] For [GoLogin](https://support.gologin.com/en/articles/14405342-restore-deleted-profiles), [Multilogin](https://multilogin.com/help/how-to-use-trash-bin/), [AdsPower](https://help.adspower.com/docs/trash) and [Octo](https://docs.octobrowser.net/en/profiles/trash-bin/), distinguish the documented recovery windows from backup destruction. Verify regional storage, key custody, deleted-profile backups and team revocation for GoLogin, Multilogin, Incogniton, Kameleo, AdsPower, Octo, Dolphin, SessionBox, Ghost Browser and MoreLogin. Do not equate encryption with provider blindness. <!-- B1364 research P2 open - -->
- [ ] Check publisher identity, bundled binaries and optional sync in AliasMode, Donut, Camoucat and CloakBrowser Manager separately from underlying engines. Keep allegations about other distributions out of these records. <!-- B1365 research P2 open aliasmode,donut-browser,camoucat,cloakbrowser-manager -->
- [ ] Confirm Browserling saved-link expiration and Browser.lol retention. Test Browserless masking with synthetic forms. Verify Hyperbrowser and TestMu masking, custom contract overrides and actual purge times across these services. Keep self-hosted deployments separate. <!-- B1366 research P2 open - -->
- [ ] Document Atlas retirement in the lifecycle schema. Verify effectiveness of Comet’s per-site task restrictions by build and compare agent data boundaries by model, extension and build. Identify analytics versus actual task payloads for remaining agent projects. <!-- B1367 research P2 open chatgpt-atlas,comet -->

## Extensions, search and capture follow-up

- [x] Check [Matomo selection](reports/extension-network.md#how-tampermonkey-selects-matomo-events) and [Firefox consent persistence](reports/extension-network.md#firefox-consent-and-restart) for Tampermonkey 5.5.1.
- [x] Check [Firefox withdrawal and local ID persistence](reports/extension-network.md#firefox-consent-withdrawal) in one sampled Tampermonkey 5.5.1 profile through restart and re-enabling.
- [x] Replay the [Firefox Matomo timer](reports/extension-network.md#firefox-daily-timer) with controlled time, withdrawal, a new grant and both sampling outcomes.
- [x] Check [Chrome withdrawal and local visitor ID persistence](reports/extension-network.md#chrome-consent-withdrawal) across reload, restart and a new grant under controlled sampling.
- [x] Compare the [Chrome options timer](reports/extension-network.md#chrome-options-timer) across withdrawal, reload and restart with sampling selected and excluded.
- [ ] Repeat the [Chrome timer test](reports/extension-network.md#chrome-options-timer) for at least 48 real hours using direct Chrome Web Store installations. Leave sampling untouched and record which profiles enter the sample naturally. <!-- B1376 lab P3 deferred tampermonkey -->
- [ ] Revoke consent with two Chrome settings tabs already open. Compare the original tab, the second tab, a newly opened tab and a restored tab. Test closing and reloading separately to verify the published workaround. <!-- B1377 lab P3 deferred tampermonkey -->
- [ ] Check whether the Chrome service worker and offscreen document cancel their own timers on withdrawal. Attribute attempts to each context and record suspension, browser restart, sleep and wake. <!-- B1378 lab P3 deferred tampermonkey -->
- [ ] Repeat the [Firefox timer test](reports/extension-network.md#firefox-daily-timer) for at least 48 real hours in idle and active profiles. Record background page unloads, wakeups and restarts separately from scheduled pings. <!-- B1379 lab P3 deferred tampermonkey -->
- [ ] Compare immediate and delayed consent across multiple fresh profiles with equal observation windows. Investigate why the [delayed Firefox grant](reports/extension-network.md#firefox-consent-withdrawal) produced no observed analytics connection until restart. <!-- B1380 lab P3 deferred tampermonkey -->
- [ ] Attribute earlier Chrome and Firefox connection attempts to initialization, daily pings, error reporting or other events where evidence permits. Keep blocklist checks separate. Distinguish blocked attempts from confirmed delivery. <!-- B1381 lab P3 deferred tampermonkey -->
- [ ] Check when the local Matomo visitor ID expires in Chrome and Firefox. Compare withdrawal, re-enabling, extension updates and reinstalling. Record only whether IDs match. Distinguish visitor lifetime from sampling decision expiry. <!-- B1382 lab P3 deferred tampermonkey -->
- [ ] Check the publisher's documentation for server-side retention, deletion requests and whether withdrawing consent affects previously collected records. <!-- B1383 research P2 open tampermonkey -->
- [ ] Retest the Chrome opt-out finding on newer stable releases. Record the browser and extension versions and the first verified change in behavior before revising the 5.5.1 advisory. <!-- B1384 lab P3 deferred tampermonkey -->

- [ ] Check the Nook development findings against a signed release, including SponsorBlock defaults and web suggestion controls. Review retention of reports from local PrivacyTests runs. Verify manager and engine separately for CloakBrowser. <!-- B1386 research P2 open nook-browser -->
- [ ] Verify a publisher-linked Chrome package for ClearURLs (historical ID lckanjgmijmafbedllaakclkaicjfmnk). The [LocalCDN listing](https://chromewebstore.google.com/detail/localcdn/njdfdhgcmkocbgbhcioffdbicglldapd) labels itself unofficial. Chrome 145 and 159 compatibility requests returned neither package. Recheck availability and attribution before comparing behavior. Do not substitute similarly named extensions for Chameleon, Zeeschuimer or Resurrect Pages. <!-- B1387 research P2 recheck clearurls -->
- [ ] Verify retention and operator details for the Chameleon Firefox package’s geoip-lookup.vercel.app endpoint. Resolve the earlier ipapi.co reference by release. Check Hunchly native application data handling separately from Chrome permissions and confirm deletion of 4CAT datasets independently of the recent list. <!-- B1388 research P2 open chameleon -->
- [ ] Match installed builds against the [five package pairs](reports/extension-comparison.json). Check notice dates and whether NoScript consent actually syncs across devices. Repeat the [restart tests](reports/extension-network.md#restart-tests) with a controlled successful rule response and matched Firefox actions. Test different synthetic domains separately from the repeated Site Info domain. Firefox WebDriver blocked direct Site Info navigation. Verify the Firefox UI separately. Distinguish DNSlytics My IP from active-tab lookup. No test here established payload content or server retention. Check live availability and retention at the five Resurrect Pages destinations. Verify ClearURLs update frequency and LocalCDN resource refresh behavior outside packaged files. <!-- B1389 lab P3 deferred - -->
- [ ] Check the Yandex app’s own history controls and server retention separately from documented web settings. Identify the PeekVoya lookup processor and check whether lookup logging is active, what retention applies to logs and cached results, and how server deletion requests work. Check which Mojeek API contracts enable zero retention. Verify actual deletion independently at Marginalia and Mojeek. Check hosted Browsertrix backup expiry and revocation of links after sharing. <!-- B1390 research P2 open yandex-search,peekvoya -->
- [ ] Check masking in Stillio, Visualping, Hunchly and Zeeschuimer exports. Verify backup lifetimes and deletion propagation to external storage and notifications. Confirm Blacklight’s current cache interval beyond the 2024 notice. Check AmIUnique’s research data lifetime separately from its documented cookies. <!-- B1391 lab P3 deferred hunchly,zeeschuimer -->

## Catalog privacy review queue

See the [dated coverage table](docs/research/privacy-review.md). Retain the package version, affected setting, supporting URL and any fix when promoting a question to an advisory.

- [ ] [Browserbase](https://www.browserbase.com/) — Who can reuse a context after its original session ends? <!-- B1397 research P2 open browserbase -->
- [ ] [Anchor Browser](https://anchorbrowser.io/) — Which files survive when a volume is detached? <!-- B1398 research P2 open anchor-browser -->
- [ ] [BrowserCloud](https://browsercloud.io/) — When are session containers and their logs removed? <!-- B1399 research P2 open browsercloud -->
- [ ] [Steel](https://steel.dev/) — Do hosted and self-managed deployments retain the same artifacts? <!-- B1400 research P2 open steel -->
- [ ] [Kernel](https://www.kernel.sh/) — Who can attach a saved profile to a new session? <!-- B1401 research P2 open kernel -->
- [ ] [AdsCrawl](https://www.adscrawl.net/) — How long does profile data remain after deletion is requested? <!-- B1402 research P2 open adscrawl -->
- [ ] [Remote Browser](https://remote-browser.dev/) — Which parts of browsing history survive a profile reset? <!-- B1403 research P2 open remote-browser -->
- [ ] [Lexmount Browser](https://browser.lexmount.com/) — Can a recording survive deletion of the associated profile? <!-- B1404 research P2 open lexmount-browser -->
- [ ] [HeadlessBrowserAPI](https://headlessbrowserapi.com/) — How long are rendered documents and request parameters retained? <!-- B1405 research P2 open headlessbrowserapi -->
- [ ] [StealthBrowser](https://www.stealthbrowser.cloud/) — What happens to the virtual disk when a session ends? <!-- B1406 research P2 open stealthbrowser -->
- [ ] [Surfsky](https://surfsky.io/) — Which cookies and session artifacts can be reused after disconnecting? <!-- B1407 research P2 open surfsky -->
- [ ] [Scrapeless](https://www.scrapeless.com/en) — Which recording settings apply to each client and who can access a replay? <!-- B1408 research P2 open scrapeless -->

- [ ] [Browser Use](https://browser-use.com/) — Which page observations reach the selected model provider? <!-- B1410 research P2 open browser-use -->
- [ ] [Browser Use Cloud](https://cloud.browser-use.com/) — When are task outputs and profile snapshots deleted? <!-- B1411 research P2 open browser-use-cloud -->
- [ ] [Stagehand](https://www.stagehand.dev/) — Which observations leave the local browser when a model is called? <!-- B1412 research P2 open stagehand -->
- [ ] [Notte](https://www.notte.cc/) — Who can access session recordings, files and saved profiles? <!-- B1413 research P2 open notte -->
- [ ] [ClawEngine.ai](https://clawengine.ai/) — How are browser downloads separated across team members and backups? <!-- B1414 research P2 open clawengine -->

- [ ] [Crawl4AI](https://docs.crawl4ai.com/) — Which results are cached locally or passed to a configured model provider? <!-- B1416 research P2 open crawl4ai -->
- [ ] [Scrapling](https://scrapling.readthedocs.io/en/latest/) — What session data and checkpoints remain after a spider stops? <!-- B1417 research P2 open scrapling -->
- [ ] [Crawlee for Python](https://crawlee.dev/python/) — Which run data persists in the Python storage backend? <!-- B1418 research P2 open crawlee-python -->
- [ ] [DrissionPage](https://www.drissionpage.cn/) — How is session data handled when switching between browser and HTTP modes? <!-- B1419 research P2 open drissionpage -->
- [ ] [feapder](https://feapder.com/) — Which fields reach shared queues and monitoring logs? <!-- B1420 research P2 open feapder -->
- [ ] [scrapy-redis](https://scrapy-redis.readthedocs.io/en/latest/) — Who can read queued requests and how long do completed runs remain in Redis? <!-- B1421 research P2 open scrapy-redis -->

- [ ] [ApiFlash](https://apiflash.com/) — Does a fresh request invalidate older cached images and their URLs? <!-- B1423 research P2 open apiflash -->
- [ ] [Screenshot Machine](https://www.screenshotmachine.com/) — How long are PDF conversions retained compared with cached images? <!-- B1424 research P2 open screenshot-machine -->
- [ ] [ScreenshotAPI.to](https://screenshotapi.to/) — How long do output URLs remain accessible after a monitoring job ends? <!-- B1425 research P2 open screenshotapi-to -->
- [ ] [Screenshotlayer](https://screenshotlayer.com/) — When are request logs deleted relative to the image cache? <!-- B1426 research P2 open screenshotlayer -->
- [ ] [ScreenshotOne](https://screenshotone.com/) — What remains in provider storage after delivery to customer storage? <!-- B1427 research P2 open screenshotone -->
- [ ] [ScreenshotAPI.net](https://www.screenshotapi.net/) — Does deleting a scheduled job remove its capture history and exports? <!-- B1428 research P2 open screenshotapi-net -->

- [ ] [Browse AI](https://www.browse.ai/) — Are previous robot runs removed when a monitored page is deleted? <!-- B1430 research P2 open browse-ai -->
- [ ] [Axiom.ai](https://axiom.ai/) — Which browser inputs are copied into cloud run logs? <!-- B1431 research P2 open axiom -->
- [ ] [Octoparse](https://www.octoparse.com/) — What task data is synchronized when a local run is selected? <!-- B1432 research P2 open octoparse -->
- [ ] [ParseHub](https://www.parsehub.com/) — Can a shared project expose earlier run results? <!-- B1433 research P2 open parsehub -->
- [ ] [Zyte API](https://www.zyte.com/zyte-api) — How long do diagnostic copies of rendered pages persist? <!-- B1434 research P2 open zyte -->
- [ ] [Jina Reader](https://jina.ai/reader/) — Which URL components enter shared cache keys and logs? <!-- B1435 research P2 open jina-reader -->
- [ ] [Context.dev](https://www.context.dev/) — Which search queries and monitor snapshots remain after deletion? <!-- B1436 research P2 open context-dev -->
- [ ] [Diffbot Extract](https://www.diffbot.com/products/extract) — How long are submitted URLs and returned entities stored? <!-- B1437 research P2 open diffbot -->
- [ ] [Tavily](https://www.tavily.com/) — Are submitted URLs retained separately from search queries? <!-- B1438 research P2 open tavily -->
- [ ] [ScrapeGraphAI API](https://scrapegraphai.com/) — How long are submitted prompts and page contents kept in API history? <!-- B1439 research P2 open scrapegraphai-api -->
- [ ] [Kadoa](https://www.kadoa.com/) — How are superseded records removed from historical datasets? <!-- B1440 research P2 open kadoa -->
- [ ] [Web Scraper Cloud](https://webscraper.io/) — Does deleting a sitemap revoke earlier export links? <!-- B1441 research P2 open web-scraper -->
- [ ] [Crawlbase](https://crawlbase.com/) — How long do failed deliveries remain in the retry queue? <!-- B1442 research P2 open crawlbase -->
- [ ] [Gaffa](https://gaffa.dev/) — Are action inputs included in browser diagnostics? <!-- B1443 research P2 open gaffa -->
- [ ] [GcrawlAI](https://gcrawlai.com/) — When do stored crawl results expire? <!-- B1444 research P2 open gcrawlai -->
- [ ] [HasData](https://hasdata.com/) — How long do job exports remain accessible after cancellation? <!-- B1445 research P2 open hasdata -->
- [ ] [Houyi Collector](https://www.houyicaiji.com/) — Which task definitions sync to the account when data stays local? <!-- B1446 research P2 open houyicaiji -->
- [ ] [Keydatas](https://www.keydatas.com/) — What access to connected publishing systems survives task deletion? <!-- B1447 research P2 open keydatas -->
- [ ] [Locoy](https://www.locoy.com/) — Which local project files store publishing credentials? <!-- B1448 research P2 open locoy -->
- [ ] [Nimble](https://www.nimbleway.com/) — Can query logs be deleted independently of extracted content? <!-- B1449 research P2 open nimble -->
- [ ] [Olostep](https://www.olostep.com/) — How long can a generated screenshot be retrieved? <!-- B1450 research P2 open olostep -->
- [ ] [Parse (parse.bot)](https://parse.bot/) — What is the deletion schedule for remaining accounts and stored results after shutdown? <!-- B1451 research P2 open parse-bot -->
- [ ] [Scrape.do](https://scrape.do/) — Do ready-made endpoints and general requests share a retention policy? <!-- B1452 research P2 open scrape-do -->
- [ ] [ScrapeBadger](https://scrapebadger.com/) — What information from request parameters appears in usage history? <!-- B1453 research P2 open scrapebadger -->
- [ ] [ScraperAPI](https://www.scraperapi.com/) — When do asynchronous result links expire? <!-- B1454 research P2 open scraperapi -->
- [ ] [Scrapfly](https://scrapfly.io/) — Can a user remove associated screenshots along with a request trace? <!-- B1455 research P2 open scrapfly -->
- [ ] [ScrapingAnt](https://scrapingant.com/) — Does the service retain rendered pages independently of request logs? <!-- B1456 research P2 open scrapingant -->
- [ ] [ScrapingBee](https://www.scrapingbee.com/) — What content is passed to model providers during AI extraction? <!-- B1457 research P2 open scrapingbee -->
- [ ] [Scrapingdog](https://www.scrapingdog.com/) — How long are parameters retained for dedicated search endpoints? <!-- B1458 research P2 open scrapingdog -->
- [ ] [Spider Cloud](https://spider.cloud/) — How long are intermediate crawl pages stored? <!-- B1459 research P2 open spider -->
- [ ] [WebCrawlerAPI](https://webcrawlerapi.com/) — Does deleting a crawl also invalidate exported files? <!-- B1460 research P2 open webcrawlerapi -->
- [ ] [WebScrapingAPI](https://www.webscrapingapi.com/) — Which parameters persist in marketplace request logs? <!-- B1461 research P2 open webscrapingapi -->
- [ ] [ZenRows](https://www.zenrows.com/) — Does removing a monitor also erase its earlier snapshots? <!-- B1462 research P2 open zenrows -->

- [ ] [HTTPX](https://www.python-httpx.org/) — Which request fields appear in client and transport debug logs under each supported configuration? <!-- B1464 research P2 open httpx -->
- [ ] [aiohttp](https://docs.aiohttp.org/en/stable/) — Which cookies survive a session boundary when applications supply their own cookie jar? <!-- B1465 research P2 open aiohttp -->
- [ ] [curl](https://curl.se/) — Which URL parameters and headers persist in verbose and trace files across packaged curl versions? <!-- B1466 research P2 open curl -->
- [ ] [jq](https://jqlang.org/) — Which malformed input fragments appear on standard error when processing sensitive JSON in automated jobs? <!-- B1467 research P2 open jq -->

- [ ] [Facebook In-App Browser](https://engineering.fb.com/2022/09/30/android/launching-a-new-chromium-based-webview-for-android/) — Which current builds share storage with the system browser? <!-- B1469 research P2 open facebook-in-app-browser -->

- [ ] [Instagram In-App Browser](https://help.instagram.com/1076828371437103/) — Do current iOS and Android builds handle external links and cookies differently? <!-- B1471 research P2 open instagram-in-app-browser -->

- [ ] [X In-App Browser](https://www.fastcompany.com/91425207/xs-ux-update-wants-to-save-your-links-from-social-medias-black-hole) — Which implementation handles links on each current platform? <!-- B1473 research P2 open x-in-app-browser -->

- [ ] [TikTok In-App Browser](https://ads.tiktok.com/resources/help/article/about-clear-cookies-and-cache-in-tiktoks-in-app-browser?lang=en) — Which data survives browser clearing on each platform? <!-- B1475 research P2 open tiktok-in-app-browser -->

- [ ] [Telegram Browser](https://telegram.org/blog/w3-browser-mini-app-store) — Does the Android history writer run in current releases and what persists? <!-- B1477 research P2 open telegram-in-app-browser -->

- [ ] [WeChat In-App Browser](https://pay.wechatpay.cn/doc/v3/merchant/4012791869) — Which cookies are shared between merchant pages and Mini Programs? <!-- B1479 research P2 open wechat-in-app-browser -->

- [ ] [VK In-App Browser](https://www.rustore.ru/catalog/app/com.vkontakte.android) — Do ordinary links and VK Mini Apps share browser state? <!-- B1481 research P2 open vk-in-app-browser -->

- [ ] [Messenger In-App Browser](https://open-web-advocacy.org/files/OWA%20-%20DMA%20Interventions%20-%20In-App%20Browsers%20v1.2.pdf#page=46) — Which links use the system browser, and is storage shared with Facebook? <!-- B1483 research P2 open messenger-in-app-browser -->

- [ ] [LinkedIn In-App Browser](https://open-web-advocacy.org/files/OWA%20-%20DMA%20Interventions%20-%20In-App%20Browsers%20v1.2.pdf#page=42) — How do browser choice and entry point affect cookies on current Android and iOS? <!-- B1485 research P2 open linkedin-in-app-browser -->

- [ ] [Reddit In-App Browser](https://dbgao.github.io/raid-21.pdf#page=7) — Which current link types allow a browser handoff on Android and iOS? <!-- B1487 research P2 open reddit-in-app-browser -->

- [ ] [Snapchat In-App Browser](https://developers.snap.com/marketing-api/Ads-API/creatives) — How do ordinary links differ from ad attachments on Android and iOS? <!-- B1489 research P2 open snapchat-in-app-browser -->

- [ ] [LINE In-App Browser](https://developers.line.biz/en/docs/liff/differences-between-liff-browser-and-line-in-app-browser/) — Do ordinary pages and LIFF sessions share cookies on either platform? <!-- B1491 research P2 open line-in-app-browser -->

- [ ] [LIFF Browser](https://developers.line.biz/en/docs/liff/overview/) — What cached content remains after the LIFF window closes on each OS? <!-- B1493 research P2 open liff-in-app-browser -->

- [ ] [KakaoTalk In-App Browser](https://developers.kakao.com/docs/en/kakaologin/utilize) — When does a linked service session persist across browser restarts? <!-- B1495 research P2 open kakaotalk-in-app-browser -->

- [ ] [Viber In-App Browser](https://help.viber.com/hc/en-us/articles/9732679198493-Rakuten-Viber-settings) — Which setting takes precedence when a bot requests a different browser? <!-- B1497 research P2 open viber-in-app-browser -->

- [ ] [Google app In-App Browser](https://support.google.com/websearch/answer/7013866?co=GENIE.Platform%3DAndroid&hl=en) — Which site data follows a search result when reopened in an external browser? <!-- B1499 research P2 open google-in-app-browser -->

- [ ] [Gmail In-App Browser](https://support.google.com/mail/answer/6562?co=GENIE.Platform%3DAndroid&hl=en) — How do account policy and browser choice affect Android links, and which iOS builds offer internal viewing? <!-- B1501 research P2 open gmail-in-app-browser -->

- [ ] [Slack In-App Browser](https://slack.com/release-notes/ios) — Which current Slack builds offer internal links outside managed workspaces? <!-- B1503 research P2 open slack-in-app-browser -->

- [ ] [Discord In-App Browser](https://discord.com/blog/discord-patch-notes-april-6-2026) — Which iOS link routes support internal viewing and which Android builds contain the fix? <!-- B1505 research P2 open discord-in-app-browser -->

- [ ] [Bluesky In-App Browser](https://github.com/bluesky-social/social-app/blob/f48f479098a5b3d0c9d038343a30c838c7feedcd/src/lib/hooks/useOpenLink.ts) — Which signed releases match the reviewed link handler and persist the browser choice? <!-- B1507 research P2 open bluesky-in-app-browser -->

- [ ] [HUAWEI Browser](https://consumer.huawei.com/en/mobileservices/browser/) — What persists after private browsing on each supported device? <!-- B1509 research P2 open huawei-browser -->

- [ ] [Lenovo Browser](https://browser.lenovo.com.cn/) — Which profile data syncs between PC and mobile editions? <!-- B1511 research P2 open lenovo-browser -->

- [ ] [Mi Browser](https://play.google.com/store/apps/details?id=com.mi.globalbrowser&hl=en) — How do regional releases differ from the MIUI 13 policy? <!-- B1513 research P2 open mi-browser -->

- [ ] [Quark Browser](https://www.quark.cn/documents/help/get-started) — Which cloud and browsing functions require a signed-in account? <!-- B1515 research P2 open quark-browser -->

- [ ] [QQ Browser](https://browser.qq.com/) — Which editions synchronize website data with a QQ account? <!-- B1517 research P2 open qq-browser -->

- [ ] [360 Secure Browser](https://browser.360.cn/) — What does the Windows edition synchronize by default? <!-- B1519 research P2 open 360-secure-browser -->

- [ ] [360 Extreme Browser](https://browser.360.cn/ee/) — How do Windows and Mac editions handle account data? <!-- B1521 research P2 open 360-extreme-browser -->

- [ ] [ArkWeb](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/web-component-overview) — How do different host applications partition ArkWeb data? <!-- B1523 research P2 open arkweb -->

- [ ] [Tencent X5](https://x5.tencent.com/) — Which settings and storage boundaries apply when the system provider takes over? <!-- B1525 research P2 open tencent-x5 -->

- [ ] [UC Kernel for mPaaS](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/mpaas-10-1-68-upgrade-guide) — Which deployments still load the older component? <!-- B1527 research P2 open uc-kernel -->

- [ ] [mPaaS Browser Kernel](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/mpaas-kernel-introduction) — Which signed releases use which kernel revisions and storage configuration? <!-- B1529 research P2 open mpaas-kernel -->

- [ ] [Alipay Mini-Program Engine](https://open.alipay.com/channel/ampe.htm) — What data is shared between mini programs on supported devices? <!-- B1531 research P2 open alipay-ampe -->

- [ ] [Taobao WindVane](https://pic.huodongjia.com/ganhuodocs/2017-07-01/1498898953.05.pdf#page=1) — Which cached resources survive a change of account? <!-- B1533 research P2 open taobao-windvane -->

- [ ] [Alipay In-App Browser](https://aipay.alipay.com/article/97406) — Which ordinary URLs open internally and which share state with payment pages? <!-- B1535 research P2 open alipay-in-app-browser -->

- [ ] [Taobao In-App Browser](https://pic.huodongjia.com/ganhuodocs/2017-07-01/1498898953.05.pdf) — Which current mobile versions still use WindVane and how do they open outside links? <!-- B1537 research P2 open taobao-in-app-browser -->

- [ ] [Samsung Browser for TV](https://www.samsung.com/us/tvs/smart-tv/samsung-tv-apps-detail/?appId=3202010022079) — Which TV models support clearing all site data? <!-- B1539 research P2 open samsung-tv-browser -->

- [ ] [LG Web Browser](https://eguide.lgappstv.com/manual/w20_mr10/atsc/Contents/useful/webbrowser_k_u_b/enga/w50__useful__webbrowser_k_u_b__enga.html) — Which webOS versions retain cookies after history deletion? <!-- B1541 research P2 open lg-web-browser -->

- [ ] [Amazon Silk for Fire TV](https://docs.aws.amazon.com/silk/latest/developerguide/what-is-silk.html) — What persists after closing a private TV session? <!-- B1543 research P2 open amazon-silk-tv -->

- [ ] [Odin Browser](https://dtc-aus-api.hisense.com/medias/100U6SAU-Spec.pdf?context=bWFzdGVyfG1hbnVhbHw2MDkyNHxhcHBsaWNhdGlvbi9wZGZ8YURWaUwyZzFOUzg0T1RBNE1qa3hOekF5T0RFMEx6RXdNRlUyVTBGVkxWTndaV011Y0dSbXwwNGE3ODZkNmRlMjdiYmU1YmNkOTA0MTVhMWVkM2EwNTcxYTQyN2FhYjY2ODFkYzkwYmU3YjlhMGIyZWEzY2I5#page=1) — Which controls are available for clearing browsing data on U6SAU? <!-- B1545 research P2 open odin-vidaa -->

- [ ] [TV Bro](https://play.google.com/store/apps/details?id=com.phlox.tvwebbrowser&hl=en) — Which provider and storage policy apply to each installed package? <!-- B1547 research P2 open tv-bro -->

- [ ] [JioSphere for TV](https://play.google.com/store/apps/details?id=com.jio.web.androidtv&hl=en) — Which regional builds support private sessions and how is data cleared? <!-- B1549 research P2 open jiosphere-tv -->

- [ ] [HiBrowser](https://play.google.com/store/apps/details?id=com.hisense.odinbrowser&hl=en) — How does the Android edition handle history and account data? <!-- B1551 research P2 open hibrowser-tv -->

- [ ] [Chrome for cars](https://support.google.com/chrome/answer/14444697?hl=en) — What local browsing data survives a car profile reset? <!-- B1553 research P2 open chrome-automotive -->

- [ ] [Vivaldi Automotive](https://help.vivaldi.com/android/android-install/vivaldi-in-android-automotive-os/) — Which data remains in each car profile after Vivaldi Sync is disconnected? <!-- B1555 research P2 open vivaldi-automotive -->

- [ ] [Tesla Web Browser](https://www.tesla.com/ownersmanual/model3/en_us/GUID-94B0E05E-F642-4C8E-8FED-E5EB45FA27DA.html) — Which settings and site data remain after Clear Web Cache Data on each Model 3 build? <!-- B1557 research P2 open tesla-model-3-browser -->

- [ ] [Mercedes-Benz MBUX Browser](https://static.oneweb.mercedes-benz.com/css-oom-assets/en-ca/pdf/mercedes-eqb-suv-2023-august-x243-mbux-operators-manual-2.pdf#page=434) — Does deleting cookies, form data and cache also clear account sessions and history? <!-- B1559 research P2 open mbux-eqb-browser -->

- [ ] [BMW ConnectedDrive Internet (2008)](https://www.press.bmwgroup.com/global/article/attachment/T0012238EN/29191#page=17) — What did the intermediary BMW service retain, and when did the original service end? <!-- B1561 research P2 open bmw-connecteddrive-internet -->

- [ ] [PlayStation 4 Internet Browser](https://manuals.playstation.net/document/en/ps4/browser/browse.html) — Does clearing browsing history affect saved bookmarks or site data? <!-- B1563 research P2 open ps4-browser -->

- [ ] [PlayStation 3 Internet Browser](https://manuals.playstation.net/document/en/ps3/current/browser/browser.html) — Which PS3 firmware versions offer separate site data deletion? <!-- B1565 research P2 open ps3-browser -->

- [ ] [PSP Internet Browser](https://manuals.playstation.net/document/en/psp/current/network/browser/index.html) — How do history and cache settings vary by PSP firmware? <!-- B1567 research P2 open psp-browser -->

- [ ] [PlayStation Vita Browser](https://manuals.playstation.net/document/en/psvita/browser/) — Which data can be removed independently of bookmarks? <!-- B1569 research P2 open vita-browser -->

- [ ] [Microsoft Edge for Xbox](https://news.xbox.com/en-us/2021/09/23/september-2021-xbox-update/) — Which browser data is removed when an Xbox profile is deleted? <!-- B1571 research P2 open edge-xbox -->

- [ ] [Internet Explorer for Xbox 360](https://news.xbox.com/en-us/2012/10/22/new-xbox-entertainment-experiences-launching-this-week-across-your-favorite-devices/) — Which local records survive removal of a dashboard pin? <!-- B1573 research P2 open ie-xbox-360 -->

- [ ] [Nintendo DS Browser](https://www.nintendo.com/en-gb/Games/Nintendo-DS/Nintendo-DS-Browser-272068.html) — Which settings persist on the cartridge after power-off? <!-- B1575 research P2 open nintendo-ds-browser -->

- [ ] [Nintendo DSi Browser](https://www.nintendo.co.jp/ds/dsiware/hngj/index.html) — Which site data persists when the browser is removed? <!-- B1577 research P2 open nintendo-dsi-browser -->

- [ ] [Wii Internet Channel](https://www.nintendo.co.jp/wii/features/internet/spec.html) — What data survives channel deletion? <!-- B1579 research P2 open wii-internet-channel -->

- [ ] [Nintendo 3DS Internet Browser](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/browser.html) — Which items persist on the SD card after history deletion? <!-- B1581 research P2 open nintendo-3ds-browser -->

- [ ] [New Nintendo 3DS Internet Browser](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/modal_net.html) — Which browser preferences persist across console profiles? <!-- B1583 research P2 open new-nintendo-3ds-browser -->

- [ ] [Wii U Internet Browser](https://www.nintendo.co.jp/hardware/wiiu/internetbrowser/browser/index.html) — Which origin data is shared across Wii U users? <!-- B1585 research P2 open wii-u-browser -->
- [ ] [Porteus Kiosk](https://porteus-kiosk.org/) — Which cookies and saved form entries survive an idle restart for each persistence setting? <!-- B1586 research P2 open porteus-kiosk -->
- [ ] [iCab kiosk mode for Mac](https://www.icab.de/news.html) — Does the Mac kiosk mode clear site data or affect iCloud synchronization between visitors? <!-- B1587 research P2 open icab-kiosk -->
- [ ] [SiteKiosk Online](https://www.sitekiosk.com/) — Which browser data remains after idle logout with each supported engine? <!-- B1588 research P2 open sitekiosk-online -->
- [ ] [KioWare](https://www.kioware.com/) — Which site storage and downloaded files persist after the configured reset on Windows and Android? <!-- B1589 research P2 open kioware -->
- [ ] [SureFox Kiosk Browser](https://docs.42gears.com/v2/surefox-android/introduction/) — What data survives each idle action and the optional cookie and cache cleanup on return home? <!-- B1590 research P2 open surefox -->
- [ ] [SiteKiosk Classic](https://www.sitekiosk.com/eu/sitekiosk-classic-windows-version-history/) — Which site data remains after logout in each Windows skin and on existing Android installations? <!-- B1591 research P2 open sitekiosk-classic -->
- [ ] [KioWare Classic for Windows](https://www.kioware.com/new_releases_of_kioware_for_android__classic/) — Which cookies and cached pages survive a Classic session reset? <!-- B1592 research P2 open kioware-classic -->
- [ ] [KioWare OS for Linux](https://account.kioware.com/news.aspx?nid=254) — Which site data survives a timeout, forced restart or power loss on each Linux image? <!-- B1593 research P2 open kioware-os -->
- [ ] [Dillo](https://dillo-browser.github.io/) — Which cookie settings and cache paths apply to each distribution? <!-- B1594 research P2 open dillo -->
- [ ] [Luakit](https://luakit.github.io/) — Which WebKit data stores are shared across windows and Lua configurations? <!-- B1595 research P2 open luakit -->
- [ ] [Browsh](https://www.brow.sh/docs/introduction/) — What page data remains in the Firefox profile after a terminal session? <!-- B1596 research P2 open browsh -->
- [ ] [Vieb](https://vieb.dev/) — How do configured containers separate cookies and local storage? <!-- B1597 research P2 open vieb -->
- [ ] [Responsively App](https://responsively.app/) — Do mirrored viewports share authentication cookies and browser storage? <!-- B1598 research P2 open responsively -->
- [ ] [Thorium](https://github.com/Alex313031/thorium) — Which upstream services are enabled by default in Linux packages? <!-- B1599 research P2 open thorium -->
- [ ] [IronFox](https://ironfoxoss.org/) — How do optional sync and push services affect network requests? <!-- B1600 research P2 open ironfox -->
- [ ] [Ghostery Desktop Browser](https://github.com/ghostery/user-agent-desktop) — Which profile data can users export before migrating to Firefox? <!-- B1601 research P2 open ghostery-browser -->
- [ ] [Camino](https://caminobrowser.org/blog/2013/) — What data remained in legacy profiles after migration to another browser? <!-- B1602 research P2 open camino -->
- [ ] [Island Enterprise Browser](https://www.island.io/product/enterprise-browser) — What session metadata can administrators collect under each policy? <!-- B1603 research P2 open island -->
- [ ] [Wavebox](https://wavebox.io/platform) — Which account state crosses the boundary between spaces? <!-- B1604 research P2 open wavebox -->
- [ ] [Cốc Cốc](https://coccoc.com/en) — Which search suggestions and typing data leave a desktop profile? <!-- B1605 research P2 open coc-coc -->
- [ ] [NAVER Whale](https://whale.naver.com/en/) — How does Dual Tab handle shared cookies and account sign-in? <!-- B1606 research P2 open naver-whale -->
- [ ] [Opera Mini](https://www.opera.com/browsers/opera-mini) — Which page content is processed remotely under each data-saving mode? <!-- B1607 research P2 open opera-mini -->
- [ ] [Dolphin Browser](https://dolphin.com/) — What data does the gesture feature retain on the device? <!-- B1608 research P2 open dolphin-browser -->
- [ ] [Puffin Cloud Browser](https://play.google.com/store/apps/details?id=com.cloudmosa.puffinCloudBrowser) — Which navigation and session records are retained by the remote renderer? <!-- B1609 research P2 open puffin -->
- [ ] [SingleFile](https://addons.mozilla.org/en-US/firefox/addon/single-file/) — Which embedded account details survive export? <!-- B1610 research P2 open single-file -->
- [ ] [Save Page WE](https://addons.mozilla.org/en-US/firefox/addon/save-page-we/) — Which embedded resources remain remote after saving? <!-- B1611 research P2 open save-page-we -->
- [ ] [WebScrapBook](https://addons.mozilla.org/en-US/firefox/addon/webscrapbook/) — What credentials and metadata accompany a server upload? <!-- B1612 research P2 open webscrapbook -->
- [ ] [Copyfish](https://addons.mozilla.org/en-US/firefox/addon/copyfish-ocr-software/) — Where is each OCR request processed? <!-- B1613 research P2 open copyfish -->
- [ ] [FireShot](https://addons.mozilla.org/en-US/firefox/addon/fireshot/) — Which export options send captures off the device? <!-- B1614 research P2 open fireshot -->
- [ ] [Exif Viewer](https://addons.mozilla.org/en-US/firefox/addon/exif-viewer/) — Does inspecting a remote image trigger a second download? <!-- B1615 research P2 open exif-viewer -->
- [ ] [Flagfox](https://addons.mozilla.org/en-US/firefox/addon/flagfox/) — Which lookups disclose the visited hostname? <!-- B1616 research P2 open flagfox -->
- [ ] [Privacy Badger](https://addons.mozilla.org/en-US/firefox/addon/privacy-badger17/) — What site exceptions persist after browser cleanup? <!-- B1617 research P2 open privacy-badger -->
- [ ] [Decentraleyes](https://addons.mozilla.org/en-US/firefox/addon/decentraleyes/) — Which missing libraries cause remote fallback? <!-- B1618 research P2 open decentraleyes -->
- [ ] [uBlock Origin](https://addons.mozilla.org/en-US/firefox/addon/ublock-origin/) — What data accompanies filter list updates? <!-- B1619 research P2 open ublock-origin -->
- [ ] [Firefox Multi-Account Containers](https://addons.mozilla.org/en-US/firefox/addon/multi-account-containers/) — Which container settings sync between devices? <!-- B1620 research P2 open multi-account-containers -->
- [ ] [Facebook Container](https://addons.mozilla.org/en-US/firefox/addon/facebook-container/) — What happens when account links cross container boundaries? <!-- B1621 research P2 open facebook-container -->
- [ ] [Dark Reader](https://addons.mozilla.org/en-US/firefox/addon/darkreader/) — How are per-site settings synchronized? <!-- B1622 research P2 open darkreader -->
- [ ] [WAVE Evaluation Tool](https://addons.mozilla.org/en-US/firefox/addon/wave-accessibility-tool/) — Which evaluation modes transmit page URLs? <!-- B1623 research P2 open wave-evaluation-tool -->
- [ ] [Read Aloud](https://addons.mozilla.org/en-US/firefox/addon/read-aloud/) — Which voices process text remotely? <!-- B1624 research P2 open read-aloud -->
- [ ] [Web Developer](https://addons.mozilla.org/en-US/firefox/addon/web-developer/) — Which tools submit page data to validators? <!-- B1625 research P2 open web-developer -->
- [ ] [React Developer Tools](https://addons.mozilla.org/en-US/firefox/addon/react-devtools/) — What component data appears in saved profiles? <!-- B1626 research P2 open react-devtools -->
- [ ] [Vue.js devtools](https://addons.mozilla.org/en-US/firefox/addon/vue-js-devtools/) — What state is included in exported debugging sessions? <!-- B1627 research P2 open vue-js-devtools -->
- [ ] [Redux DevTools](https://addons.mozilla.org/en-US/firefox/addon/reduxdevtools/) — Are action payloads redacted from exports? <!-- B1628 research P2 open reduxdevtools -->
- [ ] [Stylus](https://addons.mozilla.org/en-US/firefox/addon/styl-us/) — Which update checks reveal installed styles? <!-- B1629 research P2 open stylus -->
- [ ] [Simple Translate](https://addons.mozilla.org/en-US/firefox/addon/simple-translate/) — Which service receives each text selection? <!-- B1630 research P2 open simple-translate -->
- [ ] [To Google Translate](https://addons.mozilla.org/en-US/firefox/addon/to-google-translate/) — What page context accompanies the selected text? <!-- B1631 research P2 open to-google-translate -->
- [ ] [Tab Session Manager](https://addons.mozilla.org/en-US/firefox/addon/tab-session-manager/) — Which session details are included in cloud backups? <!-- B1632 research P2 open tab-session-manager -->
- [ ] [OneTab](https://addons.mozilla.org/en-US/firefox/addon/onetab/) — How long do shared tab lists remain accessible? <!-- B1633 research P2 open onetab -->
- [ ] [Tree Style Tab](https://addons.mozilla.org/en-US/firefox/addon/tree-style-tab/) — Which tree relationships persist after session cleanup? <!-- B1634 research P2 open tree-style-tab -->
- [ ] [Sidebery](https://addons.mozilla.org/en-US/firefox/addon/sidebery/) — What remains in automatic snapshots after deleting a panel? <!-- B1635 research P2 open sidebery -->
- [ ] [Link Gopher](https://addons.mozilla.org/en-US/firefox/addon/link-gopher/) — Are private URL parameters preserved in the results? <!-- B1636 research P2 open link-gopher -->
- [ ] [Search by Image](https://addons.mozilla.org/en-US/firefox/addon/search_by_image/) — Which providers receive a URL or the image itself? <!-- B1637 research P2 open search-by-image -->
- [ ] [Update Scanner](https://addons.mozilla.org/en-US/firefox/addon/update-scanner/) — How long are prior page snapshots retained? <!-- B1638 research P2 open update-scanner -->
- [ ] [PageProbe](https://addons.mozilla.org/en-US/firefox/addon/pageprobe/) — What content is included in external alerts? <!-- B1639 research P2 open pageprobe -->
- [ ] [Cypress](https://github.com/cypress-io/cypress) — Which test artifacts are uploaded when recording is enabled? <!-- B1640 research P2 open cypress -->
- [ ] [WebdriverIO](https://github.com/webdriverio/webdriverio) — What request details appear in reporter logs? <!-- B1641 research P2 open webdriverio -->
- [ ] [Nightwatch.js](https://github.com/nightwatchjs/nightwatch) — How are screenshots retained after failed assertions? <!-- B1642 research P2 open nightwatch -->
- [ ] [TestCafe](https://github.com/DevExpress/testcafe) — How does proxy mode affect test traffic logs? <!-- B1643 research P2 open testcafe -->
- [ ] [CodeceptJS](https://github.com/codeceptjs/CodeceptJS) — Which failure artifacts include page content? <!-- B1644 research P2 open codeceptjs -->
- [ ] [Appium](https://github.com/appium/appium) — Which device logs survive a driver session? <!-- B1645 research P2 open appium -->
- [ ] [Selenide](https://github.com/selenide/selenide) — Which failure reports contain page source? <!-- B1646 research P2 open selenide -->
- [ ] [Watir](https://github.com/watir/watir) — What session information enters Ruby logs? <!-- B1647 research P2 open watir -->
- [ ] [Robot Framework Browser](https://github.com/MarketSquare/robotframework-browser) — Which keyword arguments appear in reports? <!-- B1648 research P2 open robot-framework-browser -->
- [ ] [Taiko](https://github.com/getgauge/taiko) — Does command history retain entered values? <!-- B1649 research P2 open taiko -->
- [ ] [chromedp](https://github.com/chromedp/chromedp) — What data enters protocol debug logs? <!-- B1650 research P2 open chromedp -->
- [ ] [Rod](https://github.com/go-rod/rod) — Which trace options record page contents? <!-- B1651 research P2 open rod -->
- [ ] [Playwright for Python](https://github.com/microsoft/playwright-python) — What context data is included in trace archives? <!-- B1652 research P2 open playwright-python -->
- [ ] [PuppeteerSharp](https://github.com/hardkoded/puppeteer-sharp) — Where does the library store downloaded browser binaries? <!-- B1653 research P2 open puppeteer-sharp -->
- [ ] [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) — What diagnostic information can reach a connected model? <!-- B1654 research P2 open chrome-devtools-mcp -->
- [ ] [agent-browser](https://github.com/vercel-labs/agent-browser) — Which snapshots persist after a session ends? <!-- B1655 research P2 open agent-browser -->
- [ ] [Midscene.js](https://github.com/web-infra-dev/midscene) — Which screenshots are sent to the chosen model? <!-- B1656 research P2 open midscene -->
- [ ] [BrowserGym](https://github.com/ServiceNow/BrowserGym) — Which benchmark traces retain observations? <!-- B1657 research P2 open browsergym -->
- [ ] [Browser MCP](https://github.com/BrowserMCP/mcp) — How is access to existing tab content scoped? <!-- B1658 research P2 open browser-mcp -->
- [ ] [Vitest Browser Mode](https://vitest.dev/guide/browser/) — Which data is retained by browser test reporters? <!-- B1659 research P2 open vitest -->
- [ ] [BrowserStack Automate](https://www.browserstack.com/docs/automate/selenium) — How long are session logs kept under each plan? <!-- B1660 research P2 open browserstack -->
- [ ] [Sauce Labs Selenium](https://docs.saucelabs.com/web-apps/automated-testing/selenium/) — Which test artifacts can team members download? <!-- B1661 research P2 open sauce-labs -->
- [ ] [BrowserCat](https://www.browsercat.com/docs) — What is retained after disconnecting a client? <!-- B1662 research P2 open browsercat -->
- [ ] [Cloudflare Browser Run](https://developers.cloudflare.com/browser-rendering/) — How long are rendered results and request logs retained? <!-- B1663 research P2 open cloudflare-browser -->
- [ ] [Selenium Grid](https://www.selenium.dev/documentation/grid/) — How are node profiles cleaned between sessions? <!-- B1664 research P2 open selenium-grid -->
- [ ] [Moon](https://aerokube.com/moon/latest/) — Which artifacts remain on persistent cluster volumes? <!-- B1665 research P2 open moon -->
- [ ] [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview) — Which audit artifacts retain the tested URL or page content? <!-- B1666 research P2 open lighthouse -->
- [ ] [PageSpeed Insights](https://pagespeed.web.dev/) — How long are submitted URLs and reports available? <!-- B1667 research P2 open pagespeed-insights -->
- [ ] [Rich Results Test](https://search.google.com/test/rich-results) — How long does Google retain submitted code samples? <!-- B1668 research P2 open rich-results-test -->
- [ ] [Schema Markup Validator](https://validator.schema.org/) — How are pasted samples retained by the hosted validator? <!-- B1669 research P2 open schema-validator -->
- [ ] [Nu Html Checker](https://validator.github.io/validator/) — Which local reports include source fragments? <!-- B1670 research P2 open vnu -->
- [ ] [lychee](https://lychee.cli.rs/) — Which destination URLs appear in shared build logs? <!-- B1671 research P2 open lychee -->
- [ ] [MarkItDown MCP](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) — Which converted file contents reach the configured model provider? <!-- B1672 research P2 open markitdown-mcp -->
- [ ] [Sigstore Cosign](https://docs.sigstore.dev/cosign/verifying/verify/) — Which verification modes contact remote services and what metadata do they send? <!-- B1673 research P2 open cosign -->
- [ ] [ChromeOS web kiosk](https://support.google.com/chrome/a/answer/9781496?hl=en) — How do origin grants and stored site data change after a managed device restarts? <!-- B1674 research P2 open chromeos-web-kiosk -->
- [ ] [Firefox kiosk mode](https://support.mozilla.org/en-US/kb/firefox-enterprise-kiosk-mode) — What persists if the kiosk process terminates before a private session closes? <!-- B1675 research P2 open firefox-kiosk -->
- [ ] [Microsoft Edge kiosk mode](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-configure-kiosk-mode) — Which downloads remain after timeout under each Windows policy? <!-- B1676 research P2 open edge-kiosk -->
- [ ] [Kiosk Pro Lite](https://apps.apple.com/us/app/kiosk-pro-lite/id409906264) — Which visitor form data persists after the Lite idle timer returns to the start? <!-- B1677 research P2 open kiosk-pro-lite -->
- [ ] [Kiosk Browser Lockdown](https://play.google.com/store/apps/details?id=com.procoit.kioskbrowser&hl=en_US) — Does the installed standalone edition remove form data and cookies on timeout? <!-- B1678 research P2 open kiosk-browser-lockdown -->
- [ ] [Fully Kiosk Browser & Lockdown](https://www.fully-kiosk.com/) — Which WebView data survives an idle reload under each clearing option? <!-- B1679 research P2 open fully-kiosk-browser -->

- [ ] [Tab5 Web Display](https://github.com/yejun/tab5-web-display) — Which cookies and history survive a host server restart? <!-- B1681 research P2 open tab5-web-display -->

- [ ] [Microbrowser](https://github.com/leopck/microbrowser) — What browsing data remains on the gateway after an interactive session? <!-- B1683 research P2 open microbrowser -->

- [ ] [Babe32](https://github.com/alunmorris/babe32-ESP32-web-browser-for-cheap-black-display) — What URL and image data do the configured intermediaries retain? <!-- B1685 research P2 open babe32 -->

- [ ] [PaperOS Browser](https://github.com/Artem76228/PaperOS) — Which tab histories persist after a reboot and what remains on the SD card? <!-- B1687 research P2 open paperos-browser -->

- [ ] [PaperWeb](https://github.com/Artem76228/PaperWeb) — Are saved text copies still readable after deleting bookmarks? <!-- B1689 research P2 open paperweb -->

- [ ] [PIP Micro Web Browser](https://github.com/zigwart/PIP-Arduino-Web-Browser) — Which page contents remain in CACHE.HTM after power loss? <!-- B1691 research P2 open pip-arduino -->

- [ ] [Ivanti Velocity Web Client](https://play.google.com/store/apps/details?hl=en&id=com.wavelink.velocity) — Which web session data persists after operators switch host profiles? <!-- B1693 research P2 open ivanti-velocity-web -->

- [ ] [Honeywell Enterprise Browser](https://automation.honeywell.com/content/dam/honeywell-edam/sps/ppr/en-us/public/products/mobile-computers/common/documents2/sps-ppr-935-098.pdf) — Which cookies and cached pages are shared between portals on the same terminal? <!-- B1695 research P2 open honeywell-enterprise-browser -->

- [ ] [Datalogic Enterprise Browser](https://datalogic.github.io/browser/overview/) — Are site cookies removed when an administrator removes a URL from the allowed list? <!-- B1697 research P2 open datalogic-enterprise-browser -->

- [ ] [Zebra Enterprise Browser](https://techdocs.zebra.com/enterprise-browser/4-0/guide/about/) — Which site data survives returning to the start page when a shared TC22 changes hands? <!-- B1699 research P2 open zebra-enterprise-browser -->

- [ ] [Microsoft Edge on Steam Deck](https://support.microsoft.com/en-us/edge/xbox-cloud-gaming-in-microsoft-edge-with-steam-deck) — Do a cloud gaming shortcut and normal browsing share the same Edge cookies? <!-- B1701 research P2 open edge-steam-deck -->

- [ ] [Google Chrome on Steam Deck](https://store.steampowered.com/news/posts/?enddate=1648691448&feed=steam_community_announcements) — Which Chrome profile is used when launching from the Steam library? <!-- B1703 research P2 open chrome-steam-deck -->

- [ ] [Firefox on Steam Deck](https://store.steampowered.com/news/posts/?enddate=1659486521&feed=steam_community_announcements) — Which profile data migrated when SteamOS switched Firefox to Flatpak? <!-- B1705 research P2 open firefox-steam-deck -->

- [ ] [Firefox on DietPi](https://dietpi.com/docs/software/desktop/#firefox) — Which Firefox profile files persist across reboots on a standard DietPi desktop? <!-- B1707 research P2 open firefox-dietpi -->

- [ ] [Chromium on DietPi](https://dietpi.com/docs/software/desktop/#chromium) — Where does the desktop Chromium profile persist when DietPi log storage is changed? <!-- B1709 research P2 open chromium-dietpi -->

- [ ] [GNOME Web on Armbian Ubuntu](https://packages.ubuntu.com/resolute/epiphany-browser) — Which search suggestion settings are active on the Ubuntu desktop package? <!-- B1711 research P2 open epiphany-armbian -->

- [ ] [Firefox ESR on Armbian Debian](https://packages.debian.org/trixie/firefox-esr) — Which Firefox ESR policies apply after installing a desktop over a minimal image? <!-- B1713 research P2 open firefox-esr-armbian -->

- [ ] [Chromium on Armbian Debian](https://packages.debian.org/trixie/chromium) — Which Chromium preferences does the Armbian desktop installer set for new accounts? <!-- B1715 research P2 open chromium-armbian -->

- [ ] [Epiphany on Raspbian](https://www.raspberrypi.com/news/web-browser-released/) — Which files held cookies in the original Raspbian build? <!-- B1717 research P2 open epiphany-raspbian -->

- [ ] [Firefox on Raspberry Pi OS](https://www.raspberrypi.com/news/bookworm-the-new-version-of-raspberry-pi-os/) — Which Firefox preferences are set by the distribution on first launch? <!-- B1719 research P2 open firefox-raspberry-pi -->

- [ ] [Chromium on Raspberry Pi OS](https://www.raspberrypi.com/news/a-new-approach-to-raspberry-pi-os-releases/) — Which Chromium profile settings survive an OS upgrade on a shared Pi? <!-- B1721 research P2 open chromium-raspberry-pi -->

- [ ] [LG StanbyME Web Browser](https://www.lg.com/ph/lifestyle-screens/stanbyme/27art10akpl/) — What site data remains after clearing browsing history on model 27ART10AKPL? <!-- B1723 research P2 open stanbyme-browser -->

- [ ] [Samsung Family Hub Internet](https://www.samsung.com/us/explore/family-hub-refrigerator/features/) — Are Internet bookmarks shared between household profiles on the refrigerator? <!-- B1725 research P2 open family-hub-internet -->

- [ ] [Google Assistant Smart Display Web Access](https://support.google.com/assistant/answer/11067831?hl=en) — Which website permissions persist after a supervised account is unlinked? <!-- B1727 research P2 open assistant-display-web -->

- [ ] [Firefox for Echo Show](https://support.mozilla.org/en-US/kb/end-support-firefox-amazon-devices) — What happened to local Firefox data when Echo Show began redirecting requests to Silk? <!-- B1729 research P2 open firefox-echo-show -->

- [ ] [Amazon Silk for Echo Show](https://docs.aws.amazon.com/silk/latest/developerguide/what-is-silk.html#silk-echo-show) — What history and bookmarks can a different household member see after switching profiles? <!-- B1731 research P2 open amazon-silk-echo-show -->

- [ ] [BOOX NeoBrowser](https://help.boox.com/653d4/914cc/5040c) — Which selected words are saved in the dictionary history after a lookup? <!-- B1733 research P2 open boox-neobrowser -->

- [ ] [PocketBook Browser (Verse Pro)](https://support.pocketbook-int.com/fw/634/u/6.9.850/manual/User_Manual_Verse_Pro_EN.pdf) — Does clearing history remove the download list and leave saved files intact? <!-- B1735 research P2 open pocketbook-browser -->

- [ ] [Sony Reader Browser (PRS-T2)](https://helpguide.sony.net/gbmig/44458041/v1/eng/contents/07/02/01/01.html) — Which downloaded files survive clearing browser data on the PRS-T2? <!-- B1737 research P2 open sony-reader-browser -->

- [ ] [Kobo Web Browser](https://help.kobo.com/hc/en-us/articles/360017763733-About-Beta-Features) — Which beta browser data survives a restart on Clara BW? <!-- B1739 research P2 open kobo-web-browser -->

- [ ] [Kindle Paperwhite Experimental Browser](https://kindle.s3.amazonaws.com/UserGuide/Paperwhite/Kindle_Paperwhite_User_Guide_enUS.pdf) — Does clearing history also remove the address field’s last URL? <!-- B1741 research P2 open kindle-paperwhite-browser -->

- [ ] [Microsoft Edge for HoloLens 2](https://learn.microsoft.com/en-us/hololens/hololens-new-edge) — Which legacy site permissions survive the first-launch import? <!-- B1743 research P2 open edge-hololens -->

- [ ] [Safari for Apple Vision Pro](https://support.apple.com/guide/apple-vision-pro/browse-the-web-tan714802d1a/visionos) — Which site permissions persist after leaving an immersive session? <!-- B1745 research P2 open safari-visionos -->

- [ ] [Meta Quest Browser](https://www.meta.com/experiences/browser/1916519981771802/) — Which headset events remain after disabling Browser analytics? <!-- B1747 research P2 open meta-quest-browser -->

- [ ] [Wolvic](https://wolvic.com/en/) — Do the Gecko and Chromium packages share permissions or site data on Quest? <!-- B1749 research P2 open wolvic -->

- [ ] [Firefox Reality](https://blog.mozilla.org/en/mozilla/news/update-on-firefox-reality/) — Which browsing data remained after uninstalling the Oculus Go edition? <!-- B1751 research P2 open firefox-reality -->

The 27 December review covered the earlier queue. New records need separate documentation checks. Leave installation and runtime work for later.

- [ ] [Lightning Browser](https://github.com/anthonycr/Lightning-Browser) — Which WebView data does the clear-on-exit setting remove? <!-- B1755 research P2 open lightning-browser -->
- [ ] [Fulguris](https://github.com/Slion/Fulguris) — Which diagnostics are enabled by default in each distribution? <!-- B1756 research P2 open fulguris -->
- [ ] [SmartCookieWeb](https://github.com/CookieJarApps/SmartCookieWeb) — Does clearing history also clear site storage held by WebView? <!-- B1757 research P2 open smartcookieweb -->
- [ ] [SmartCookieWeb Preview](https://github.com/CookieJarApps/SmartCookieWeb-Preview) — Which GeckoView profile data survives closing a private session? <!-- B1758 research P2 open smartcookieweb-preview -->
- [ ] [Angelfish](https://apps.kde.org/angelfish/) — Which local site data survives clearing a Plasma session? <!-- B1759 research P2 open angelfish -->
- [ ] [Iceraven](https://github.com/fork-maintainers/iceraven-browser) — Which optional upstream services and extension catalog requests are enabled by default? <!-- B1760 research P2 open iceraven -->
- [ ] [Internet Explorer 11](https://learn.microsoft.com/lifecycle/announcements/internet-explorer-11-end-of-support) — Which Windows editions and MSHTML settings do archived notices cover? <!-- B1761 research P2 open internet-explorer-11 -->
- [ ] [Microsoft Edge Legacy](https://blogs.windows.com/msedgedev/2021/03/09/microsoft-edge-legacy-end-of-support/) — Which legacy sync settings were specific to EdgeHTML? <!-- B1762 research P2 open microsoft-edge-legacy -->
- [ ] [Netscape Navigator 9](https://arstechnica.com/uncategorized/2008/02/aol-ending-all-support-for-netscape-on-march-1/) — Which archived policies distinguish Navigator 9 from earlier suites? <!-- B1763 research P2 open netscape-navigator-9 -->
- [ ] [Adobe Flash Player](https://www.adobe.com/products/flashplayer/end-of-life.html) — Which editions retained local shared objects independently of browser cookies? <!-- B1764 research P2 open adobe-flash-player -->
- [ ] [Kiwi Browser](https://github.com/kiwibrowser/src.next) — Which historical builds and extension settings are covered by archived privacy notices? <!-- B1765 research P2 open kiwi-browser -->
- [ ] [Konqueror](https://apps.kde.org/konqueror/) — Which data stores are shared by embedded web views and the file manager? <!-- B1766 research P2 open konqueror -->
- [ ] [Otter Browser](https://github.com/OtterBrowser/otter-browser) — Which profile and cache paths apply to each rendering backend? <!-- B1767 research P2 open otter-browser -->


## Runtime observations to verify separately

- [ ] Compare the deployed Redis job removal schedule with Firecrawl Simple defaults. Check RSSHub overrides and actual backup lifetimes without collecting real user data. <!-- B1772 lab P3 deferred firecrawl-simple -->
- [ ] Verify whether upstream tags match the reviewed default branches for Browserbase MCP, CUAWright, HyperAgent and Vibetest. Confirm log redaction in ExecuteAutomation MCP and distinguish demo tracing from the Playwright Computer Use library. <!-- B1773 research P2 open - -->
- [ ] Confirm context deletion and device revocation separately for Ghost Browser, Firefox containers and NetworkChuck. Check the scope and expiration of host-side dashboard records. <!-- B1774 lab P3 deferred - -->

## Browser evidence to revisit

- [ ] Confirm current release behavior for the older iCab 6.0 sync note, Blisk cloud uploads and Ladybird’s alpha warning. Test only with synthetic content. <!-- B1778 lab P3 deferred icab,blisk,ladybird -->
- [ ] Verify Helium’s stated 30-day maximum for crash reports and inspect the Developer Edition URL checkbox by build. Check actual diagnostic payloads and deletion periods in SeaMonkey, Min, Helium, Orion and Developer Edition. Distinguish optional crash reports from usage statistics. <!-- B1779 research P2 open helium -->
- [ ] Compare DNS and geolocation settings by OS in Waterfox, Pale Moon and Basilisk. Verify optional Zen startup connections by release. Verify the age and scope of SigmaOS Airis terms before generalizing to other AI tools. <!-- B1780 lab P3 deferred waterfox -->

## Scope checks after the second privacy review

- [ ] Verify the password backend selected by each packaged Falkon release, including existing user settings. Check the GNOME Web suggestion setting in distribution defaults. Do not publish any user secrets. <!-- B1784 lab P3 deferred falkon,gnome-web-epiphany -->
- [ ] Reconcile the Lunascape iOS marketing text with its App Store location tracking disclosure. Establish which features, permissions, regions and app versions apply. Do not generalize to other platforms. <!-- B1785 research P2 open lunascape -->
- [ ] Compare the [Firefox package findings](reports/firefox-evidence.json) with installed settings and Chrome builds. Refresh [OneCRL and both Firefox blocklists](reports/README.md#extension-revocation-and-blocking) on version changes. Repeat the [Chrome Safety Check observation](reports/chrome-safety-check.json) after background refresh and version changes. Verify a clean store-only Hunchly installation separately from the disabled externally added copy. No per-item verdict or scan time was shown. Test Hunchly native messaging only in an isolated environment without personal cases. Verify the Opera viewer separately and check network paths outside the reviewed Chrome and Firefox URL helper. <!-- B1786 lab P3 deferred - -->
- [ ] Review the provider and retention terms of Camoucat Pro separately from the open-source engine. Verify Epic proxy logs. Compare the current Tsurugi image to its LAB documentation. <!-- B1787 research P2 open camoucat -->
- [ ] Check CreepJS network retention separately from the displayed fingerprint. JA3 alone cannot attribute a connection to an individual. Confirm Blood Browser server logging outside model-assisted runs. <!-- B1788 research P2 open creepjs -->

## IceCat package follow-up

- [ ] Defer checking the active IceCat directory to a disposable Fedora 44 environment. Compare fresh and existing profiles, custom paths, actual timestamp files and backup settings. Do not infer the home directory layout from the embedded identifier. <!-- B1792 lab P3 deferred gnu-icecat -->
- [ ] Confirm effective settings with a clean Fedora 44 profile and compare distribution overrides. Check loaded add-on versions against bundled files. Verify update behavior and outbound requests separately. <!-- B1793 lab P3 deferred gnu-icecat -->
- [ ] Match the pinned f44 packaging revision to the Koji build task and check package signatures against the distribution key before making an independent provenance claim. <!-- B1794 research P2 recheck gnu-icecat -->

## SRWare Iron Linux follow-up

- [ ] Check whether a new isolated profile imports the homepage template. Distinguish first run, later startup and pressing Home. Verify any HTTPS upgrade before reporting plaintext traffic. <!-- B1798 lab P3 deferred srware-iron -->
- [ ] Verify signed release provenance, Linux update delivery and diagnostic destinations separately. Compare the package digest on each review because the vendor reuses the download URL. <!-- B1799 research P2 open srware-iron -->

## Browser Intelligence Database development plan

These historical milestones retain detailed requirements. Use the [current plan](#delivery-plan-through-2240) for release order. Keep the guide, catalog and public data in English. Use GitHub Actions to build and verify static releases for GitHub Pages. Preserve the [existing compatibility commitments](SITE.md#compatibility-from-100) and [release policy](CONTRIBUTING.md#releases).

[Coverage targets](#coverage-targets) · [Bookmark decisions](#first-review-after-0120) · [Product evidence](#product-evidence) · [Artwork](#product-artwork) · [Maintenance](#maintenance-follow-up)

### 1.9.0 — Data Quality

**High priority.** Make missing evidence visible in search, comparisons and exports.

- [x] Define which fields apply to each resource type. Distinguish `Unknown`, `Not applicable` and `Not reviewed` while preserving the meaning of existing null values. Document the mapping in `DATA_DICTIONARY.md`.
- [x] Publish [field coverage by group](https://browsers.osintech.dev/#quality), show coverage on each card and export field states.
- [x] Refine specialty rules, validate selected field citations and flag lost fields by ID against [v1.9.0](reports/2026-12-29/catalog-1.9.0.json).
- [x] Compare [v1.86.0 coverage](reports/2026-12-30/catalog-1.86.0.json) with v1.85.0 across 418 IDs. The 2,142 populated fields include 509 source mappings, of which 418 identify primary URLs. The remaining 1,633 values lack field citations. Of 371 missing values, 50 have an inconclusive review and 321 lack a field decision.
- [ ] Review the [uncited values](https://browsers.osintech.dev/#catalog?fieldStatus=Unverified) against primary sources, starting with platform and license claims. Resolve unknown fields separately. Register conflicting sources only when they concern the same edition, field and period. <!-- B1815 research P1 open - -->
- [x] Keep platform, engine and runtime in the same edition for strict filtering. Test Firefox Focus with and without a platform filter.
- [x] Check Firefox Focus for Android, Arc for macOS and Opera GX desktop against publisher documentation. Record [MoreLogin host platforms](docs/antidetect/directory.md#morelogin-platform-scope) separately from selectable profile settings.
- [ ] Seek an edition-specific MoreLogin host and kernel compatibility table. Leave engine and runtime pairs unassigned until then. Defer installation and binary checks for desktop and mobile variants. <!-- B1818 research P2 open morelogin -->
- [x] Let readers opt into separately labeled unconfirmed results. Keep strict matches as the default and preserve the option in shared links and filtered exports.
- [x] Publish **Data Quality & Freshness** with the latest editorial review, per-record dates, stale entries, field coverage and a changelog link.
- [x] Publish snapshot dates, endpoint outcomes, record-level field changes and catalog growth in [What’s new](https://browsers.osintech.dev/#changes). Preserve dated summaries in Git.
- [ ] Classify corrections separately from other field changes and identify the reason for each correction. <!-- B1822 development P2 open - -->
- [x] [Triage all 45 flagged URLs](reports/2026-12-29/source-recheck.md) from the 430-URL baseline and retain a dated [coverage snapshot](reports/2026-12-29/quality.json). CI checks documented counts by group.
- [x] Record [redirect destinations and response changes](reports/2026-12-29/destinations.md) across the 45 flagged links.
- [ ] Check remaining redirects for equivalent content, revisit refusals and compare the full inventory on the next scheduled source review. <!-- B1825 research P1 recheck - -->

The v1.9.0 snapshot contains 201 resources, including 55 browsers, 34 automation entries, 12 extensions and 49 research tools. All 201 identify a publisher or project. Of 55 browsers, 44 have at least one platform variant. This measures presence only. See the [current group counts](https://browsers.osintech.dev/downloads/statistics.json).

Baseline from the [catalog](https://browsers.osintech.dev/downloads/catalog.json) at v1.8.1. These are counts of populated fields before applicability review.

| Group | Records | Platform variants | Publisher |
| --- | ---: | ---: | ---: |
| Browsers | 53 | 20 | 20 |
| Managed profiles | 15 | 10 | 10 |
| Cloud browsers | 7 | 0 | 0 |
| Automation & AI | 33 | 2 | 4 |
| Web extraction | 21 | 0 | 0 |
| Extensions | 6 | 0 | 0 |
| Research tools | 39 | 1 | 1 |

### 1.10.0 — Research Backlog

**High priority.** The [live tracker](drafts/STATUS.md) assigns all 153 occurrences. Keep the [remaining questions](#first-review-after-0120) in one queue.

- [x] Classify the first 14 guide-only citations with [source links and scope](docs/research/collections.md#bookmark-source-review).
Track [outstanding bookmark decisions](#first-review-after-0120) there. Keep historical and current editions separate.
- [x] Validate assignment totals and reject duplicate decisions, unknown IDs and unmatched guide citations. Direct links use canonical record IDs. Keep partial matches visible.
- [ ] Extend the [transition register](docs/browsers/graveyard.md). Seek archived vendor notices for Netscape 9.0.0.6 and final builds by platform for Presto Opera, Edge Legacy, IE11, Kiwi and Arc. Verify the reasons for stopping Kiwi and Arc development separately from migration advice or ownership changes. Check primary evidence for Amigo, Atom, Sputnik, URAN and Nichrome before adding dated transitions. Research early browser competition outside the US and Europe. Keep Bromite's release gap unclassified. Do not infer retirement from inactivity. <!-- B1848 research P2 open netscape-navigator-9,microsoft-edge-legacy,internet-explorer-11 -->
- [x] Confirm [Arc desktop retirement](docs/browsers/graveyard.md) from the farewell notice.
- [ ] Verify the final Comodo IceDragon release beyond the 2019 announcement. See [Browser ecosystem](#browser-ecosystem) for Bromite. <!-- B1850 research P2 open - -->

### 1.11.0 — Product Profiles

**High priority.** Use the evidence model from 1.9.0.

- [x] Add [individual documentation reviews](docs/antidetect/comparison.md) for Camoucat, Firefox Multi-Account Containers, Ghost Browser, MoreLogin and SessionBox. Identify the product type, data boundaries and recovery limitations.
- [ ] Defer controlled recovery checks for Camoucat interrupted writes, Firefox assignment deletion, Ghost Browser reset residue, MoreLogin upload interruption and SessionBox device revocation. Use synthetic profiles in an isolated environment. <!-- B1857 lab P3 deferred - -->
- [x] Provide applicable profile sections and keep advisories visible throughout.
- [x] Introduce [Product Profiles 2.0](SITE.md#product-profiles) across the interactive catalog and permanent pages. Verify API output and distinguish catalog edits from release events.
- [ ] Extend the initial 28 profiles with dated background evidence across remaining products. Check legal entities, regional contracting terms, formation jurisdiction, direct versus ultimate parents and current control independently. Recheck the Google restructuring against current filings. Verify first releases versus betas and desktop retirement versus ongoing mobile support. Preserve edition scope. Review documentation links inferred from URL paths and products without eligible alternatives. <!-- B1860 research P2 open - -->
- [ ] Expand evidence for developer, ownership and platform fields. Use Overview, Technical, Privacy, Releases, Research and Sources. Include the developer, ownership, platforms, license, release information, official links, documentation, repository, last review and evidence coverage. <!-- B1861 research P2 open - -->
- [x] Link related resources by shared publisher, edition engine and category. Show documented family and ownership edges on the profile.
Track verified parent companies, forks and successors in [Browser Intelligence](#1130--browser-intelligence).
- [ ] Refine Automation & AI into Browser Testing Frameworks, Browser Control Protocols, Headless Browsers, AI Browser Agents, Computer Use, MCP Integrations, Desktop Automation, Workflow Automation, CRM & Productivity Automation, and Research & Benchmarking. Preserve stable IDs, existing filters and specialties such as Linked Helper's LinkedIn automation. <!-- B1864 development P2 open - -->

### 1.12.0 — Permanent Links

**High priority.** Generate static pages from the same records as the catalog.

- [x] Publish static [resource pages](https://browsers.osintech.dev/resources/arc/) at `/resources/<id>/` with titles, descriptions, canonical URLs, Open Graph metadata, core facts, sources and [sitemap entries](https://browsers.osintech.dev/sitemap.xml). Retain `#resource/<id>` for interactive views.
- [ ] Evaluate compatibility aliases for singular `/resource/<id>/`. Test Telegram and LinkedIn caches separately. <!-- B1871 development P2 open - -->
- [x] Render individual product images and check Open Graph and Twitter metadata without JavaScript.
- [ ] Verify shared filters, comparison selections and back navigation across static and interactive pages. Check reload, stale data and invalid IDs under the deployed prefix. <!-- B1873 development P2 open - -->
- [x] Compare catalog records by stable ID and link to the prior tag.
- [ ] Separate new research, ownership changes and discontinuations in the release comparison. <!-- B1875 development P2 open - -->

### 1.13.0 — Browser Intelligence

**High priority.** Extend the [ecosystem](https://browsers.osintech.dev/#ecosystem) with dated relationships.

- [x] Link all browser profiles to Browser DNA with platform runtimes, dated upstream evidence and bidirectional navigation.
- [ ] Expand dated DNA coverage beyond the first 21 milestones. Verify first public builds separately from announcements and 1.0 releases. Look for version-specific engine switches and support dates per platform. Check desktop developers independently of App Store labels, confirm additional upstream repositories, and document mobile exceptions. Verify any code continuity between Arc and Dia and any fork claim for Mullvad Browser before adding lineage. Keep intermediate corporate control and disputed dates open. <!-- B1882 research P2 open - -->
- [x] Extend **Browser DNA** with parent projects, upstream repositories, rendering and JavaScript engines, first releases, forks, developers, owners, engine transitions, end of support and successors. Distinguish forks, engine use, editions and corporate relationships.
- [x] Add graph text scaling, exact timeline year filtering and product links.
- [ ] Add dated historical graph views and expand the text equivalents. <!-- B1885 development P2 open - -->
- [ ] Extend the initial 11 profiles. Verify Amagicom AB's control date and independent corporate site, The Browser Company's incorporation, headquarters and founding date, Mozilla Corporation's incorporation, intermediate Google entities and regional contracting parties. Locate archived Arc terms after the redirect. Keep privacy notices scoped to their effective dates. Verify Waterfox's ownership chain and dates against corporate records before using the [2023 independence post](https://www.waterfox.com/blog/a-new-chapter-for-waterfox/). Keep unresolved policy and GitHub affiliations open. <!-- B1886 research P2 open - -->
- [x] Build **Browser Ownership Intelligence** with company pages, developer, legal entity, parent, jurisdiction, founding year, acquisitions, related products, privacy policy, terms and dated sources. Preserve conflicting evidence and historical ownership.

### Release Tracker source checks · 1.83.0

[Source review](reports/discovery/updates.md) · [Decision metadata](data/discovery/updates.json)

- [ ] No catalog profile. Review provider scope, jurisdiction and provenance before inclusion. (26 entries) [Review links](reports/discovery/updates.md#proxy) <!-- B1893 research P2 open - -->
- [ ] Verify the hosted Crawl4AI service separately from the Python package. (6 entries) [Review links](reports/discovery/updates.md#cloud) <!-- B1894 research P2 open - -->
- [x] Confirmed three Kernel entries using the full dates in the publisher’s HTML. [Decisions](reports/discovery/updates.md)
- [ ] Reconcile the visible day with publisher metadata before assigning a date. (2 entries) [Review links](reports/discovery/updates.md#conflict) <!-- B1896 research P2 open - -->
- [ ] Separate the November edit from the original October article and confirm the edit year. (1 entries) [Review links](reports/discovery/updates.md#edit) <!-- B1897 research P2 open - -->
- [ ] Review a separate Zyte Agent profile before attaching the [written launch notice](reports/discovery/updates.md#scope). The current profile covers Zyte API. <!-- B1898 research P2 open - -->
- [ ] Recheck Browserless and Tavily month-only entries if dated publisher notices become available. Confirm exact package publication separately from repository announcements. Require explicit publisher evidence for repository moves, license changes and acquisitions. A removed capability does not mean product retirement. <!-- B1899 research P2 recheck - -->

### 1.14.0 — Release Tracker

**High priority.** Extend the [release directory](docs/browsers/releases.md) and source maintenance workflow.

- [ ] Cover Chrome, Chromium, Microsoft Edge, Firefox, Firefox ESR, Brave, Vivaldi, Opera, Tor Browser, Safari and WebKit. Track product, platform, channel, version, publication date, release URL and last source check. <!-- B1905 research P2 open - -->
- [x] Track Chrome for Testing, Firefox and ESR with stale flags and last-known observations.
- [ ] Extend automation only to stable official feeds. Use manual review otherwise. Keep scheduled dates, shipped versions, staged rollouts and installed builds distinct. Retain last known data with a visible stale flag when a feed fails. <!-- B1907 development P2 open - -->
- [x] Add Chromium snapshot revisions, Safari release notes, Safari Technology Preview numbers, WebKitGTK and Vivaldi Stable for macOS and Debian amd64 and arm64.
- [ ] Verify Vivaldi Windows Stable separately from Snapshot appcasts, Opera major announcements, other WebKit ports and distribution-specific Chromium releases. Do not infer installed versions from tag dates. <!-- B1909 research P2 recheck vivaldi,opera,chromium -->
- [x] Publish [35 channels](https://browsers.osintech.dev/#ecosystem?view=releases), rolling observation history, RSS, Atom and JSON with freshness indicators.
- [x] Add a separate [publication calendar](https://browsers.osintech.dev/#ecosystem?view=releases&tab=calendar), JSON, ICS and [dated archives](https://github.com/bormaxi8080/browsers-antidetect/tree/main/data/channel-archive). Preserve manual checks for ambiguous feeds.
- [ ] Capture additional dated snapshots at release reviews. The rolling history can lose observations beyond 30 versions per target between snapshots. Verify Windows Vivaldi Stable, partial Chrome rollouts and missing publication dates separately. Review additional channels only when official platform metadata is explicit. Do not infer abandonment from age. <!-- B1912 development P2 open - -->

### 1.15.0 — Research Library

**Medium priority.** Expand from eight papers toward 50–100 verified works.

- [x] Cover browser fingerprinting, privacy, web tracking, measurement, TLS fingerprinting, architecture, web extraction, archiving, research ethics and reproducibility.
- [ ] Include DOI and other identifiers, authors, affiliations, year, venue, full text when available, datasets, code, methods, sampling frame, findings, limitations and disclosed conflicts. Link related versions under a shared citation key. <!-- B1919 research P2 open - -->
- [x] Offer RIS alongside BibTeX. Validate identifiers, links, duplicates and both citation exports.

### 1.16.0 — Extensions Intelligence

**Medium priority.** Build on the store identity checks in 1.10.0.

- [ ] Classify extensions by Web Archiving, Metadata Inspection, Screenshot & Evidence Capture, Accessibility, Privacy Inspection, Developer Tools, Technology Identification and Document Analysis. <!-- B1926 development P2 open - -->
- [ ] Record Chrome Web Store and Firefox Add-ons identifiers, publisher, requested permissions, consent, manifest version, source availability, update history, third-party transfers, retention and dated store availability. Keep similarly named products separate until verified. <!-- B1927 research P2 open - -->

### 1.17.0 — Compare & Collections

**Medium priority.** Reuse stable links and field applicability rules.

- Tracked under 2.3.0. Keep the four-product limit. Add differences-only mode, hide empty rows, compare editions, cite individual cells and save multiple comparison sets. Provide Markdown, CSV and a print layout for PDF alongside existing exports.
- Tracked under 2.4.0. Give each editorial collection a permanent URL, description, selection criteria, update date and links to canonical cards.
- Tracked under 2.4.0. Launch Open Source Browsers, Privacy-Oriented Browsers, Browsers for Developers, Independent Browser Engines, Web Archiving Toolkit, Browser Research Toolkit, AI Browser Agents, Historical Browsers, Browser Diagnostics and Academic Research Resources.
- Tracked under 2.5.0. Add private collections, notes, saved filters and JSON import/export for favorites, collections and settings across devices. Validate imports, handle duplicate or retired IDs and keep private state out of shared URLs.
- Tracked under 2.6.0. Offer optional offline access without accounts or server-side storage. Show the cached version and test upgrades, cache clearing and recovery from stale records.

### 1.18.0 — Public Data API

**Medium priority.** Publish static JSON from the same reviewed sources as the site.

- [x] Generate `/api/v1/` under the project prefix with `index.json`, `catalog.json`, `statistics.json`, `categories.json` and indexed directories for browsers, products, companies, engines, publications, releases and changes. Use canonical IDs for individual files such as `products/linked-helper.json`.
- [x] Publish the [product schema](schemas/product.json) and test manifest paths, digests, IDs and record consistency.
- Tracked under 2.22.0. Extend schemas to every index and envelope. Preserve dated API bundles including channel data and publish migration examples for breaking changes.
- [x] Provide developer documentation, request examples, checksums, historical snapshots and [reuse terms](RIGHTS.md). Keep draft records, private state and assets without redistribution permission out of exports.

### 1.19.0 — Privacy & Supply Chain

**Medium priority.** Link findings to specific editions and verified publishers.

- [ ] Track telemetry, crash reporting, account requirements, synchronization, search providers, retention, third-party processors, account deletion, portability and independent audits. Publish dated privacy policy changes and separate vendor statements from observations. <!-- B1952 research P2 open - -->
- [ ] Expand official security advisories, security update history, code signing, distribution channels, upstream dependencies, reproducible builds, response policies, public incidents and end-of-life notices. Cite affected revisions, evidence and official update guidance. <!-- B1953 research P2 open - -->

### 1.20.0 — Community

**Medium priority.** Make research and contributions reproducible.

- Tracked under 2.23.0. Add `docs/architecture.md`, `CITATION.cff`, `CONTRIBUTORS.md`, `SECURITY.md` and `EDITORIAL_POLICY.md`. Link the data dictionary and schemas from the contributor guide. Document selection criteria, corrections, conflicts of interest and private security reporting.
- Tracked under 2.23.0. Add GitHub Issue Forms for new products, product updates, broken links, discontinued browsers, research papers, incorrect information and product artwork. Request primary sources and rights information where appropriate.
- Tracked under 2.23.0. Enable GitHub Discussions for research and publish GitHub Releases with tested datasets, release notes, license notices and checksums.

### 2.0.0 — Browser Intelligence Database

**Published.** The [migration guide](MIGRATION.md) describes the new resource model and the retained v1 interface.

The [2.0 delivery milestone](#phase-v--publication-and-migration) owns the migration checklist.

### Coverage targets

The 1.10.0 release includes 205 resources, 59 browsers, 171 local project images, 16 guide-only citations, 12 pending bookmarks and one partial match. The original comparison baseline follows.

These are editorial goals, not release gates. Keep a question open when evidence is insufficient. Count unique records separately from bookmark occurrences.

| Measure | v1.8.1 | Goal |
| --- | ---: | ---: |
| Catalog resources | 182 | 400+ |
| Browsers | 53 | 100+ |
| Managed profile tools | 15 | 25+ |
| Cloud browsers | 7 | 15+ |
| Automation & AI | 33 | 60+ |
| Web extraction | 21 | 50+ |
| Extensions | 6 | 40+ |
| Publications | 8 | 50+ |
| Detailed managed profile reviews | 10 | 25+ |
| Browser platform coverage | 20 of 53 | 95% of applicable records |
| Pending start.me bookmarks | 28 | 0 |

Track progress with each release. Keep [manual accessibility checks](#manual-accessibility-review), [source maintenance](#maintenance-follow-up) and [artwork review](#product-artwork) active across milestones. Update tests, English documentation, the changelog and the roadmap as work ships. Verify the public site and downloads after deployment.

## First review after 0.12.0

The release [coverage report](reports/0.12.0/research-coverage.md) records 28 pending occurrences and one partial review. The [live tracker](drafts/STATUS.md) is authoritative for later decisions.

- [x] Identify [16 guide references](docs/research/collections.md#bookmark-source-review) without creating unsupported catalog profiles. The tracker now has 111 direct, 16 referenced, 12 pending, one partial and 13 excluded.
- [x] Check B001 and B102 against the domains recorded in the [original inventory](drafts/2026-12-15/osintech-source-inventory.md). Distinguish installer metadata and response inspection from engine evidence.
- [ ] **Browser sources (4 pending).** Recover the original targets for B012, B015, B027 and B078. Check publisher identity and package scope against the saved URLs. B015 has a [BrowserForge package candidate](https://pypi.org/project/browserforge/). Do not merge B027 into B028 on name similarity. <!-- B1997 research P1 open - -->
- [ ] **Extraction and services (4 pending).** Confirm the P004 project and exact dataset before attributing generated samples. Recover exact upstream identities for P004, P007, P012 and P013. Check maintenance for hrequests and retention terms for hosted APIs before product comparisons. <!-- B1998 research P1 open - -->
- [ ] **Extensions (4 pending).** Recover the original store IDs. Compare E007 with E010 before merging. [Ubikron Pro](https://chromewebstore.google.com/detail/ubikron-pro/edfkaefjonbohokoldemepfolefiplgd) and [Web Archive](https://chromewebstore.google.com/detail/web-archive/obffcbmimfeagglkonmdmnhcolhjcobf) are candidates for E009 and E011. Titles alone cannot confirm identity. E012 still needs the original publisher and listing. <!-- B1999 research P1 open - -->
- [ ] **Partial coverage.** Document the distribution, revision and signing trail of a specific CloakBrowser package (B030) separately from the [Manager review](docs/antidetect/products/cloakbrowser.md). <!-- B2000 research P1 open - -->
- [ ] Review [missing metadata](reports/0.12.0/missing-metadata.md) against named platform builds and repository revisions. Keep a null value where no defensible answer exists. <!-- B2001 research P1 open - -->

## Product evidence

- [ ] Test the [Browser Harness JS recovery claim](docs/automation/agent-review.md) on a synthetic page. Record the revision, model, retries and any human intervention. <!-- B2005 lab P3 deferred - -->
- [ ] Review mobile editions separately where the publisher only documents desktop builds. Confirm the app, engine and profile storage for each affected build before adding missing facets. <!-- B2006 research P2 open - -->
- [ ] Check publisher and ownership changes against dated announcements. Preserve conflicting reports with their review dates. <!-- B2007 research P2 open - -->

## Manual accessibility review

- [ ] Review the catalog and guide with VoiceOver and NVDA. Check the comparison table on physical phones and document any differences from the automated tests. <!-- B2011 lab P3 deferred - -->

## Product artwork

- [x] Recheck all 35 topic cards in 1.17.1. Restore the historical Gecko emblem and Flash Player 32 icon. Keep the 13 reference symbols intentional.
- [x] Revisit the [20 unresolved identities and primary sources](reports/2026-12-29/artwork-1.17.2.md#pending) when standalone artwork appears. Include Blink, JavaScriptCore and MDN Browser Compat Data. Confirm the two Browser Harness editions separately. A shared motif in banner art alone is insufficient.

- [ ] Track explicit reuse terms for the Linked Helper compact site mark. The [artwork review](web/ASSETS.md#december-2026-icon-review) documents its identification-only use. <!-- B2018 research P2 open - -->

- [x] Review the [37 remaining topic entries](web/ASSETS.md#29-december-2026-follow-up). Identify HyperAgent, ROM and Public API Lists. Check the public release pages for Browserbase MCP, Selenium Wire and JA3.
- [ ] Track separate icon files for HyperAgent and ROM and explicit artwork terms for the Public API Lists avatar. <!-- B2021 research P3 open - -->
- [x] Separate 13 intentional reference symbols from 21 unresolved artwork requests. Validate one decision per topic in CI.
- [ ] Follow up on the [20 standalone marks](reports/2026-12-29/artwork-1.18.0.md). Browser Harness, Browser Harness JS and the archived Browserbase MCP example use edition-specific illustrations until dedicated marks can be confirmed. <!-- B2023 research P3 open - -->
- [ ] Recheck [remaining topic symbols](reports/icon-coverage.md#records-using-symbols) when maintainers publish dedicated artwork. Prioritize mini-browser, Playwright MCP and Computer Use, Puppeteer examples, Selenium Wire, vibetest-mcp, Beautiful Soup, Firecrawl Simple, Readability, ScrapeServ, WebMainBench, OpenWPM, JA3 and Browser Versions. Keep unrelated publisher, dependency and sponsor marks out of product cards. <!-- B2024 research P2 recheck - -->

- [x] Upgrade Arc, MoreLogin, lxml, Google Search and Chrome VersionHistory with [publisher artwork](web/ASSETS.md#small-image-review).
- [ ] Find larger originals for Marginalia, Tsurugi Linux and the Wayback Machine. Check for higher resolution replacement symbols for isbot, CreepJS and Resurrect Pages. The isbot banner includes animated HTML and cannot be embedded as a static logo. Prefer standalone artwork over wide wordmarks for Blacklight, CUAWright and Trafilatura when a publisher supplies it. <!-- B2027 research P3 open - -->
- [ ] Review the desktop Comet artwork and AmIUnique website symbol separately from the App Store and Mozilla Add-ons sources. Maintain their scope notes until the publisher confirms a shared identity. <!-- B2028 research P3 open comet -->

- [ ] Check for SigmaOS artwork larger than the 36 px farewell favicon. <!-- B2030 research P3 open sigmaos -->
- [ ] Recheck the Cromite, Mullvad Browser and Iron distribution images against a named, signed upstream release. Record any edition-specific differences in [the registry](data/icons.yaml). <!-- B2031 research P2 open cromite,mullvad-browser,srware-iron -->

## Research queue

Preserve original IDs, date each review and attach the matching primary source and guide link. Follow the [bookmark queue](#first-review-after-0120) for individual decisions.
- [ ] For historical entries, capture a second source when the original publisher page disappears. Label archived copies with the snapshot date. <!-- B2036 research P2 open - -->

## Browser ecosystem

- [ ] Extend the matrix with platform-specific evidence for remaining distributions. Collect a dated build record before assigning an engine to a mobile edition. <!-- B2040 research P2 open - -->
- [ ] Look for an explicit upstream maintenance statement for Bromite. Leave the reason for the gap unknown until documented. <!-- B2041 research P2 recheck bromite -->

## Managed profiles

- [ ] For each [product review](docs/antidetect/comparison.md), add dated legal entities, incident references, policy changes and independent findings when a source identifies the exact component and revision. Record unresolved conflicts. <!-- B2045 research P2 open - -->
- [ ] Use authorized synthetic workspaces to study offline revocation, recovery and cache deletion. Publish sanitized observations separately from vendor statements. <!-- B2046 lab P3 deferred - -->

## Fingerprinting

- [x] Add a [synthetic sampling exercise](docs/fingerprinting/measurement.md) with missing outcomes and confidence intervals.

## Automation and extraction

- [x] Compare the same [malformed HTML fragment](reports/parser-recovery/README.md) with named parser backends and document recovery differences. Keep the current single-article exercise deterministic.
- [x] Record the [Web-Use repository transfer](docs/research/collections.md#bookmark-source-review) for B104. Keep hosted processor retention questions in the [bookmark queue](#first-review-after-0120).

## Research library

- [ ] Verify missing identifiers and companion datasets against proceedings. Track preprints and extended versions under a single citation key. <!-- B2059 research P2 open - -->
- Tracked under 2.20.0. Expand historical coverage beyond the initial eight records. Record each study’s sampling frame and conflicts of interest where disclosed.

## Web intelligence

See [extension identity checks](#first-review-after-0120). Confirm the publisher, consent boundaries and output retention before merging any similarly named records.
- [ ] Add an openly licensed archive with a known missing resource. Test offline replay and record the difference between available and recovered content. <!-- B2065 lab P3 deferred - -->

## Maintenance follow-up

- [x] Recheck the [baseline exceptions](reports/2026-12-29/source-recheck.md). Keep outstanding source checks in [Data Quality](#190--data-quality).
- [x] Verify the Chromium Blog redirect and Edge vertical tabs page. Prefer a stable publisher URL without marketing parameters. Keep persistent DOIs and moving release pointers intact.
See [Release Tracker](#1140--release-tracker) for the shipped channel list and pending official feeds.
- [ ] Review the new report against the 0.12.0 baseline before committing any change in license, project ownership or archive status. <!-- B2072 research P2 recheck - -->

## Publication checklist

- [x] Provide accessible navigation, keyboard search, theme controls and links to historical snapshots.
- [x] Test platform and engine filters, comparisons, interactive diagrams and CSV export.
- [x] Restrict Pages to the tested build and add [public release verification](scripts/verify_pages.py).
- [x] Document compatibility for paths, catalog IDs, export fields and links to older versions.
