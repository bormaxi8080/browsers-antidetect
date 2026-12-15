# Browsers & Antidetect

A field guide to browser fingerprinting, antidetect claims, automation and reliable web extraction. For privacy researchers, QA engineers and investigators who need to explain what they observed and what they might have missed.

**[Start with the case study](docs/research/dashboard-coverage.md)** · [Browse the catalog](docs/research/catalog.md) · [Tool index](docs/index.md) · [Explore the research](docs/research/reading-list.md) · [BibTeX](docs/research/references.bib) · [Contribute](CONTRIBUTING.md)

[Version 0.11.0](VERSION) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [TODO](TODO.md) · [Release policy](CONTRIBUTING.md#releases)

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

**Browser automation** · [Remote and cloud browsers](docs/automation/remote-browsers.md) · [Automation frameworks](docs/automation/frameworks.md) · [Protocol map](docs/automation/protocols.md) · [AI browsers, agents and MCP](docs/automation/agents-and-mcp.md)

**Privacy reviews** · [Profile storage](docs/browsers/profile-storage.md) · [Managed browser architecture](docs/antidetect/architecture.md) · [Browser privacy comparison](docs/fingerprinting/privacy-comparison.md) · [Research tools](docs/fingerprinting/research-tools.md) · [Updates and maintenance](docs/browsers/update-maintenance.md)

**Web intelligence** · [Scraping ecosystem](docs/extraction/ecosystem.md) · [Research extensions](docs/research/extensions.md) · [Web archiving](docs/preservation/archiving.md) · [Change monitoring](docs/preservation/monitoring.md) · [Content extraction](docs/extraction/content.md) · [Research data formats](docs/preservation/formats.md) · [Evidence and reproducibility](docs/preservation/evidence.md)

**Browser ecosystems** · [Browser family tree](docs/browsers/family-tree.md) · [Browser engine matrix](docs/browsers/engine-matrix.md) · [Embedded browsers](docs/browsers/embedded.md) · [Mobile browsers](docs/browsers/mobile.md)

**History and trust** · [Release timeline](docs/browsers/timeline.md) · [Browser graveyard](docs/browsers/graveyard.md) · [Ownership map](docs/browsers/ownership.md) · [Security advisories](docs/browsers/security-advisories.md) · [Browser supply chain](docs/browsers/supply-chain.md)

**Profile research** · [Product comparison](docs/antidetect/comparison.md) · [Evidence labels](docs/antidetect/terminology.md) · [Profile security](docs/antidetect/profile-security.md) · [Profile update review](docs/antidetect/update-security.md)

**Fingerprinting reference** · [Web observations](docs/fingerprinting/web-observations.md) · [Headers and locale](docs/fingerprinting/headers-locale.md) · [Rendering and audio](docs/fingerprinting/rendering.md) · [Hardware and permissions](docs/fingerprinting/permissions.md) · [Network observation points](docs/fingerprinting/network.md) · [Measuring distinctiveness](docs/fingerprinting/measurement.md) · [Browser glossary](docs/research/glossary.md)

**Automation and data quality** · [Selecting a runtime](docs/automation/runtime-comparison.md) · [Agent review](docs/automation/agent-review.md) · [HTML parsers](docs/extraction/parsers.md) · [Data quality](docs/extraction/data-quality.md) · [Source selection](docs/extraction/source-types.md)

**Research methods** · [Research methodology](docs/research/methodology.md) · [Research sources](docs/research/collections.md)

**Web research practice** · [Historical web research](docs/research/web-intelligence.md) · [Public data extraction](docs/research/public-data.md) · [Website technology evidence](docs/research/technology-evidence.md) · [Extension provenance](docs/research/extension-review.md) · [Evidence provenance](docs/research/provenance.md) · [Report template](docs/research/report-template.md)

## A parser can be correct and still miss 97 links

One dashboard widget showed ten links in its preview and 107 after expansion. A parser could read every visible link correctly and still capture only **9.3%** of the list.

[Reproduce the count](docs/research/dashboard-coverage.md) on a synthetic bookmark page, then [compare both states](docs/preservation/evidence.md) with the [expected results](docs/examples/expected.json). A separate [article exercise](docs/extraction/content.md) checks titles, dates and paragraphs. Both examples work offline.

## How to read the evidence

Articles distinguish standards, maintainer documentation, vendor statements, published studies and local observations. Each comparison identifies what the source can establish. A vendor’s description of cloud storage, for example, says little about whether a website can link two visits.

The guide focuses on privacy, authorized browser testing and responsible collection. Examples use invented records and avoid live accounts, tracking identifiers and access-control bypasses.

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
