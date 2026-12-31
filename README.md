# Browsers & Antidetect

[![Buy Me a Coffee](web/assets/buy-me-a-coffee.svg)](https://buymeacoffee.com/osintech)

A field guide to browser fingerprinting, antidetect claims, automation and reliable web extraction. For privacy researchers, QA engineers and investigators who need to explain what they observed and what they might have missed.

**[Browser Intelligence Database](https://browsers.osintech.dev/#database)** · [SQLite](https://browsers.osintech.dev/api/v2/catalog.sqlite) · [JSON v2](https://browsers.osintech.dev/api/v2/database.json) · [Audit](https://browsers.osintech.dev/api/v2/audit.json)

**[Open the live catalog](https://browsers.osintech.dev/)** · [100 browser profiles](https://browsers.osintech.dev/#catalog?group=browsers) · [Extension packages](https://browsers.osintech.dev/#catalog?group=extensions) · [Automation and AI](https://browsers.osintech.dev/#catalog?group=automation) · [Cloud browsers](https://browsers.osintech.dev/#catalog?group=cloud-browsers) · [Compare resources](https://browsers.osintech.dev/#compare) · [Browser graveyard](https://browsers.osintech.dev/#ecosystem?view=graveyard) · [Browser DNA](https://browsers.osintech.dev/#ecosystem?view=dna) · [Ownership map](https://browsers.osintech.dev/#ecosystem?view=ownership) · [Pricing & access](https://browsers.osintech.dev/#pricing) · [Product profiles](SITE.md#product-profiles) · [Field evidence](https://browsers.osintech.dev/#quality) · [Scheduled checks](scripts/discovery/README.md#scheduled-review) · [Browse by use case](SITE.md#browse-by-use-case) · [Release calendar](https://browsers.osintech.dev/#ecosystem?view=releases&tab=calendar) · [Product updates](https://browsers.osintech.dev/#ecosystem?view=releases&tab=events) · [Explore the ecosystem](https://browsers.osintech.dev/#ecosystem) · [Search the library](https://browsers.osintech.dev/#library) · [Download data](https://browsers.osintech.dev/#downloads) · [Read the guide](https://browsers.osintech.dev/guide/)

**[Start with the case study](docs/research/dashboard-coverage.md)** · [Browse the catalog](docs/research/catalog.md) · [Tool index](docs/index.md) · [Explore the research](docs/research/reading-list.md) · [Research Library](https://browsers.osintech.dev/#library?view=papers) · [BibTeX](docs/research/references.bib) · [RIS](docs/research/references.ris) · [CSL JSON](docs/research/references.csl.json) · [Contribute](CONTRIBUTING.md)

[Version 2.9.0](VERSION) · [Ownership Intelligence](https://browsers.osintech.dev/#ecosystem?view=ownership) · [Browser Family Tree](https://browsers.osintech.dev/#ecosystem?view=family) · [Browser World Map](https://browsers.osintech.dev/#ecosystem?view=world) · [Offline mode & installation](https://browsers.osintech.dev/#offline) · [Personal workspace](https://browsers.osintech.dev/#workspace) · [Collections](https://browsers.osintech.dev/collections/) · [Research Dashboard](https://browsers.osintech.dev/#research) · [Research backlog](https://browsers.osintech.dev/downloads/backlog.json) · [API v2](https://browsers.osintech.dev/api/v2/index.json) · [Migration guide](MIGRATION.md) · [API v1](API.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [TODO](TODO.md) · [Maintenance reports](reports/README.md) · [Privacy & supply chain](https://browsers.osintech.dev/#library?view=privacy) · [External sources](https://browsers.osintech.dev/#library?view=sources) · [Directory decisions](reports/discovery/directories.md) · [CrawlRoute discovery](reports/discovery/crawlroute.md) · [Icon coverage](reports/icon-coverage.md) · [Release policy](CONTRIBUTING.md#releases)

[![Search, categories and product cards in the Browsers & Antidetect catalog](img/catalogue.png)](https://browsers.osintech.dev/)

## Three ways into the guide

| Your question | Read first | Then try |
| --- | --- | --- |
| What does an isolated profile protect? | [Compare four vendors’ storage claims](docs/antidetect/profile-boundaries.md) | [Interpret a fingerprinting study](docs/fingerprinting/reading-a-study.md) |
| Which browser did my test cover? | [Understand engines, products and builds](docs/browsers/engines-and-products.md) | [Compare WebKit, Safari and automation protocols](docs/automation/webkit-and-safari.md) |
| Did I collect the whole page? | [Choose between HTML parsing and rendering](docs/extraction/html-or-browser.md) | [Verify a capture and its replay](docs/preservation/verify-a-capture.md) |

## Reference shelf

| Directory | What you can look up |
| --- | --- |
| [Browsers and specialized editions](docs/browsers/directory.md) | Product features, platform differences and official links |
| [Antidetect browsers and profile managers](docs/antidetect/directory.md) | Kameleo, CloakBrowser, AliasMode and other products, with storage and team access questions |
| [Versions and release calendars](docs/browsers/releases.md) | Chrome and Firefox histories, ESR, Safari, Edge, other release channels and test builds |
| [Engine documentation](docs/browsers/engine-documentation.md) | Blink, Gecko, WebKit, JavaScript engines, WebViews and testing references |
| [Browser signals and privacy tests](docs/fingerprinting/browser-signals.md) | HTTP headers, browser APIs, storage and measurement limits |
| [JA3, JA4 and related fingerprints](docs/fingerprinting/ja3-ja4.md) | TLS, QUIC, HTTP and the difference between connections, requests and users |

## More field guides

[OSINT Research Toolkit](https://browsers.osintech.dev/collections/osint-research-toolkit/) groups browser, search and preservation resources by task.

| Area | Chapters |
| --- | --- |
| **Embedded & Device Browsers** | [Smart TV](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Smart+TV) · [Automotive](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Automotive) · [Gaming Consoles](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Gaming+Consoles) · [VR / AR Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=VR+%2F+AR+Browsers) · [E-Reader Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=E-Reader+Browsers) · [Smart Display Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Smart+Display+Browsers) · [Single-Board Computer Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Single-Board+Computer+Browsers) · [Handheld Device Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Handheld+Device+Browsers) · [Microcontroller Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Microcontroller+Browsers) · [Kiosk Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Kiosk+Browsers) · [Embedded Runtimes](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Embedded+Runtimes) · [Device guide](docs/browsers/device-browsers.md) · [TV engines](https://browsers.osintech.dev/#ecosystem?view=tv) |
| **In-App Browsers** | [Browse social and messaging apps](https://browsers.osintech.dev/#catalog?group=in-app-browsers) · [Implementation and evidence guide](docs/browsers/in-app-browsers.md) |
| **Browser ecosystems** | [Browser family tree](docs/browsers/family-tree.md) · [Browser engine matrix](docs/browsers/engine-matrix.md) · [Embedded browsers](docs/browsers/embedded.md) · [Mobile browsers](docs/browsers/mobile.md) |
| **Engine families** | [Chromium](docs/browsers/chromium.md) · [Firefox](docs/browsers/firefox.md) · [WebKit](docs/browsers/webkit.md) · [Independent engines](docs/browsers/independent.md) |
| **History and trust** | [Release timeline](docs/browsers/timeline.md) · [Browser graveyard](docs/browsers/graveyard.md) · [Ownership map](docs/browsers/ownership.md) · [Security advisories](docs/browsers/security-advisories.md) · [Browser supply chain](docs/browsers/supply-chain.md) |
| **Privacy reviews** | [Profile storage](docs/browsers/profile-storage.md) · [Managed browser architecture](docs/antidetect/architecture.md) · [Browser privacy comparison](docs/fingerprinting/privacy-comparison.md) · [Research tools](docs/fingerprinting/research-tools.md) · [Updates and maintenance](docs/browsers/update-maintenance.md) |
| **Profile research** | [Product comparison](docs/antidetect/comparison.md) · [Evidence labels](docs/antidetect/terminology.md) · [Profile security](docs/antidetect/profile-security.md) · [Profile update review](docs/antidetect/update-security.md) |
| **Product reviews** | [Kameleo](docs/antidetect/products/kameleo.md) · [CloakBrowser Manager](docs/antidetect/products/cloakbrowser.md) · [AliasMode](docs/antidetect/products/aliasmode.md) · [AdsPower](docs/antidetect/products/adspower.md) · [GoLogin](docs/antidetect/products/gologin.md) · [Multilogin](docs/antidetect/products/multilogin.md) · [Octo Browser](docs/antidetect/products/octo-browser.md) · [Incogniton](docs/antidetect/products/incogniton.md) · [Dolphin Anty](docs/antidetect/products/dolphin-anty.md) · [Donut Browser](docs/antidetect/products/donut-browser.md) · [Camoucat](docs/antidetect/products/camoucat.md) · [Firefox Multi-Account Containers](docs/antidetect/products/firefox-multi-account-containers.md) · [Ghost Browser](docs/antidetect/products/ghost-browser.md) · [MoreLogin](docs/antidetect/products/morelogin.md) · [SessionBox](docs/antidetect/products/sessionbox.md) |
| **Fingerprinting reference** | [Web observations](docs/fingerprinting/web-observations.md) · [Headers and locale](docs/fingerprinting/headers-locale.md) · [Rendering and audio](docs/fingerprinting/rendering.md) · [Hardware and permissions](docs/fingerprinting/permissions.md) · [Network observation points](docs/fingerprinting/network.md) · [Measuring distinctiveness](docs/fingerprinting/measurement.md) · [Browser glossary](docs/research/glossary.md) · [Search A–Z](https://browsers.osintech.dev/guide/research/glossary/) |
| **Browser automation** | [Remote and cloud browsers](docs/automation/remote-browsers.md) · [Automation frameworks](docs/automation/frameworks.md) · [Protocol map](docs/automation/protocols.md) · [AI browsers, agents and MCP](docs/automation/agents-and-mcp.md) |
| **Automation and data quality** | [Selecting a runtime](docs/automation/runtime-comparison.md) · [Agent review](docs/automation/agent-review.md) · [HTML parsers](docs/extraction/parsers.md) · [Data quality](docs/extraction/data-quality.md) · [Source selection](docs/extraction/source-types.md) |
| **Web intelligence** | [Scraping ecosystem](docs/extraction/ecosystem.md) · [Research extensions](docs/research/extensions.md) · [Web archiving](docs/preservation/archiving.md) · [Screenshots and rendering](docs/preservation/screenshots.md) · [Change monitoring](docs/preservation/monitoring.md) · [Visual extraction and web data APIs](docs/extraction/web-data.md) · [HTTP and data processing](docs/extraction/http-data.md) · [Content extraction](docs/extraction/content.md) · [Research data formats](docs/preservation/formats.md) · [Evidence and reproducibility](docs/preservation/evidence.md) |
| **Web research practice** | [Historical web research](docs/research/web-intelligence.md) · [Public data extraction](docs/research/public-data.md) · [Website technology evidence](docs/research/technology-evidence.md) · [Extension provenance](docs/research/extension-review.md) · [Evidence provenance](docs/research/provenance.md) · [Report template](docs/research/report-template.md) |
| **Research methods** | [Catalog privacy review](docs/research/privacy-review.md) · [Privacy and supply chain advisories](docs/research/privacy-advisories.md) · [Choosing a browser for OSINT](docs/research/osint-browsers.md) · [Search engines and indexes](docs/research/search-engines-and-indexes.md) · [The Hound](docs/browsers/products/the-hound.md) · [Research methodology](docs/research/methodology.md) · [Research sources](docs/research/collections.md) · [Annotated bibliography](docs/research/bibliography.md) · [BibTeX](docs/research/references.bib) |

## A parser can be correct and still miss 97 links

One dashboard widget showed ten links in its preview and 107 after expansion. A parser could read every visible link correctly and still capture only **9.3%** of the list.

[Reproduce the count](docs/research/dashboard-coverage.md) on a synthetic bookmark page, then [compare both states](docs/preservation/evidence.md) with the [expected results](docs/examples/expected.json). A separate [article exercise](docs/extraction/content.md) checks titles, dates and paragraphs. Both examples work offline.

## How to read the evidence

Articles distinguish standards, maintainer documentation, vendor statements, published studies and local observations. Each comparison identifies what the source can establish. A vendor’s description of cloud storage, for example, says little about whether a website can link two visits.

The guide focuses on privacy, authorized browser testing and responsible collection. Examples use invented records and avoid live accounts, tracking identifiers and access-control bypasses.

## Working with the data

[Download the citations](docs/research/references.bib), [repeat the local extraction](docs/extraction/parsers.md) or [review the example bundle](docs/research/provenance.md). The [maintenance guide](reports/README.md) explains how to read availability and metadata reports. Check the [workflow history](https://github.com/bormaxi8080/browsers-antidetect/actions/workflows/maintenance.yml) for scheduled results.

## Research drafts

[Track the 153 bookmarks](drafts/STATUS.md) from discovery to publication. The [catalog data](data/README.md) links each published resource to the source used in its article. Review dates describe the editorial check.

The [draft archive](drafts/README.md) preserves the [original project concept](drafts/2026-12-15/browser-field-guide.md) and the [OSINTech source inventory](drafts/2026-12-15/osintech-source-inventory.md) as they appeared on 15 December 2026.

## Read locally

All chapters are ordinary Markdown. For a searchable local site, use Python 3.12 and run these commands at the repository root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-docs.txt
.venv/bin/python scripts/catalog.py
.venv/bin/python -m zensical serve
```

Open [localhost:8000](http://127.0.0.1:8000/) while the server is running. On Windows, use `.venv\Scripts\python.exe` for the virtual environment’s interpreter. To check navigation and generate the static site, run `.venv/bin/python -m zensical build --strict`.

[Zensical](https://zensical.org/docs/compatibility/mkdocs/migration/) reads the same `mkdocs.yml` as MkDocs Material. The guide also builds with MkDocs 1.6.1 and Material 9.8.2.

For the complete public build and data downloads, follow the [site guide](SITE.md).

## Support the project

If this guide saved you time, you can [buy me a coffee](https://buymeacoffee.com/osintech). Your support helps me check sources, keep the catalog current and publish new research.

## Licensing and attribution

Original software is available under [MIT](LICENSE). Original editorial work is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [rights and attribution](RIGHTS.md) for scope, exceptions and a credit example.
