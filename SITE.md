# Public catalog

[Open the catalog](https://browsers.osintech.dev/) · [Read the guide](https://browsers.osintech.dev/guide/) · [Download versioned data](https://browsers.osintech.dev/#downloads) · [View the deployment workflow](.github/workflows/guide.yml)

## Browse by use case

Open **Browse by use case** above the results. Counts reflect your current search, category, saved scope and other filters. Switching scenarios resets pagination. Remove the use case chip to keep the other filters. Profile links open the full scenario.

- [Choose a browser](https://browsers.osintech.dev/#catalog?useCase=browser) — Compare desktop and mobile editions by platform and engine. Historical entries have a separate route.
- [Research privacy](https://browsers.osintech.dev/#catalog?useCase=privacy) — Check storage, fingerprinting research and privacy notices. A match is not a safety rating.
- [Explore engines](https://browsers.osintech.dev/#catalog?useCase=engines) — Find engine documentation and embedded runtimes. Host applications can use different runtime versions.
- [Automate browsers](https://browsers.osintech.dev/#catalog?useCase=automation) — Compare frameworks, protocols and remote automation. Check platform support before choosing a tool.
- [Build AI agents](https://browsers.osintech.dev/#catalog?useCase=agents) — Explore agent tools, interfaces and integrations. Examples may cover only one workflow.
- [Extract web data](https://browsers.osintech.dev/#catalog?useCase=extraction) — Find crawlers, parsers and data services. HTTP clients alone do not render pages.
- [Capture pages](https://browsers.osintech.dev/#catalog?useCase=capture) — Compare screenshots, web archives and evidence tools. Archive lookup depends on prior captures.
- [Monitor changes](https://browsers.osintech.dev/#catalog?useCase=monitoring) — Track page changes. Check scheduling and alert options with each provider.
- [Run remote browsers](https://browsers.osintech.dev/#catalog?useCase=cloud) — Explore remote sessions and hosted agents. Some tools require your own infrastructure.
- [Historical browsers](https://browsers.osintech.dev/#catalog?useCase=history) — Study earlier browsers and device editions. Historical status does not establish a support end date.

Scenarios overlap. The privacy view includes resources with advisories. Check the profile for sources, review date, related resources and available release events. Hosting uses explicit hosted channels and self-hosted channel or storage labels. API evidence requires the Hosted API channel. Documentation links use doc or docs subdomains and doc, docs or documentation paths in catalog sources. Release links record available references only. Missing evidence does not rule out a feature or establish support status.

## Pricing and access

[Browse dated offers](https://browsers.osintech.dev/#pricing) or combine Pricing, Billing, Registration, Payment card and Plan deployment in Filters. A product matches when one offer meets all five conditions. The product page keeps other plans visible for context. The no-registration filter includes optional accounts. Unconfirmed requirements do not match either confirmed answer.

Compare [Firecrawl and Tavily](https://browsers.osintech.dev/#compare?ids=firecrawl,tavily) or open [Firefox account terms](https://browsers.osintech.dev/#resource/mozilla-firefox?section=pricing). Check the linked provider before relying on any price. The catalog samples offers and omits checkout taxes, regional conversions and negotiated agreements. A free trial can expire. Starting credits can run out. Self-hosting may incur operating costs.

## Product profiles

Open [Firefox](https://browsers.osintech.dev/#resource/mozilla-firefox), [Dia](https://browsers.osintech.dev/resources/dia/) or [Internet Explorer 11](https://browsers.osintech.dev/#resource/internet-explorer-11). Product background identifies the scope, source and review date for each new claim. Registration, headquarters, project origin and service terms have different meanings. A company acquisition describes ownership of the developer. It need not identify the owner of every trademark or component.

The History tab shows catalog edits with links to release comparisons. Product updates lead to publisher events. Permanent pages retain the history without JavaScript. Search includes background values. Explicit documentation takes precedence over links inferred from documentation paths.

Alternatives share a group and specialty. If either profile lists platforms, the pair must share at least one. The list shows up to three listed products ordered by shared platform count then name. Historical, outdated and sensitive-use warning candidates are excluded. Publications and research references are outside this comparison. Review notices and feature differences before use.

## Catalog Data Quality 2.0

The [quality report](https://browsers.osintech.dev/#quality) compares field presence with the previous release and breaks it down by group and specialty. Select a status to open matching profiles. Use Filters to select a field such as License. Open Field evidence in a profile for individual sources. [Evidence rules](DATA_DICTIONARY.md#evidence-status) explain the distinction between missing data and uncited values.

## Scheduled checks

[Downloads](https://browsers.osintech.dev/#downloads) links to [discovery reports](scripts/discovery/README.md#scheduled-review) and [source maintenance](reports/README.md). These jobs use standard public Ubuntu runners and read-only repository permissions. They require no paid service or API key. Review jobs have no deployment permission. The separate Pages build continues refreshing existing browser channels.

## Local build

Use Python 3.12 with [the pinned documentation dependencies](requirements-docs.txt). Run from the repository root.

```sh
python scripts/catalog.py
python -m scripts.icons
python -m unittest discover -s tests
python -m zensical build --strict --clean
python -m scripts.portal
python -m http.server --bind 127.0.0.1 --directory dist 8000
```

Zensical renders the guide. The portal build reads its section index, checks every navigation target and prepares a clean `dist/` directory. Serve only this directory. The guide lives at [guide/](http://127.0.0.1:8000/guide/). Links are project-relative so the same files work under a GitHub Pages repository path.

## Share previews

Share the static `resources/<id>/` URL. A URL fragment cannot supply product metadata to a crawler. The Python build supplies a shared fallback. After installing the locked Node dependencies and Chromium, run `node scripts/previews.mjs` to render a 1200 × 630 PNG per product. The browser test command runs this step automatically before the Pages artifact is uploaded. Rendering uses the local font and globe with network requests blocked.

## Channel observations

The [release tracker](https://browsers.osintech.dev/#ecosystem?view=releases) records UTC observation dates. Pages checks official JSON, Atom and RSS feeds and package and snapshot metadata for 47 channels on pushes to main and daily at 06:43 UTC. A failed lookup retains the most recent valid observation from the published data or committed fallback. The UI also flags observations older than 48 hours. Scheduled builds never commit or change editorial reviews.

The [RSS](https://browsers.osintech.dev/downloads/releases.rss) and [Atom](https://browsers.osintech.dev/downloads/releases.atom) feeds record the earliest retained observation for each version in the last 30 observations per channel. A fresh deployment can recover published history. If both the published history and an upstream endpoint are unavailable, only committed observations are available. Edge is limited to Windows x64. Chrome reports the latest active serving interval among the returned Windows x64 records. Brave uses the latest non-preview GitHub release. Tor uses platform-specific metadata.

For offline builds use the committed snapshot. To refresh locally, run `python -m scripts.channels` before building. Chrome for Testing is a separate distribution. The manual directory links to vendor pages for additional checks.

## Public files

The same build generates the [static JSON API](API.md) and [checksums](https://browsers.osintech.dev/api/v1/checksums.json).

| File in the built site | Contents |
| --- | --- |
| `downloads/quality.json` | Field counts by group and latest editorial review. See the [field rules](DATA_DICTIONARY.md) and [quality page](https://browsers.osintech.dev/#quality). |
| `downloads/changes.json` | [Release differences](DATA_DICTIONARY.md#release-comparisons-and-evidence) by field and record ID. |
| `downloads/catalog.json` | Version, schema, group labels, release history, CSV columns and complete records. Each has a stable ID, a group and a relative guide path. |
| `downloads/catalog.csv` | One row per record. UTF-8 with BOM, quoted cells, blank unknowns, nested lists as compact JSON. Text starting with spreadsheet operators receives a protective apostrophe. |
| `downloads/icon-coverage.json` | Counts by group and resource IDs with topic symbols. See the [icon report](reports/icon-coverage.md). |
| `downloads/statistics.json` | Counts by group and status, plus numbers with a linked repository or documented platform variants. Counts describe coverage. |
| `downloads/{group}.yaml` | Original [reviewed data](data/README.md) for each group. |
| `downloads/references.bib`, `downloads/references.ris`, `downloads/references.csl.json` | Complete bibliography with matching citation keys. |
| `sections.json` | Searchable guide sections with text, article titles and anchor links. Regenerated on each build. |

The [draft archive](drafts/README.md) and unreviewed items stay in the repository. They are excluded from site packaging. Generated pages and downloads are build artifacts. Change their sources and run the build again.

## Explore and test

Open [the local catalog](http://127.0.0.1:8000/). Use `/` to focus search. Try a product alias, an engine name or a phrase from a chapter. Library searches the indexed text and links directly to sections. Choose a category to narrow the catalog. Copy a record link or bookmark a filtered view. Saved IDs stay in this browser's local storage and are excluded from shared links.

Use Node.js 22 and run `npm test` after building the portal. These tests exercise the actual generated JSON. The interface uses native modules and [local assets](web/ASSETS.md).

For browser tests, run `npm ci`, `npx playwright install chromium` and `npm run test:browser`. Set `CHROME_CHANNEL=chrome` to use an installed Chrome. Tests start a loopback server on port 4173 under the Pages project path. Set `CAPTURE=1` to keep screenshots in the ignored screenshots directory.

## Product profiles

The Overview retains all documented facts. Use the section links to focus on technology, privacy, releases, research or sources. Links preserve the current catalog filters. A shared edition engine or publisher indicates a similarity only. Browser DNA links use the named relationships in the guide diagrams.

## Filtering, comparison and export

Filters intersect. Platform, engine and JavaScript runtime must belong to one variant. By default a blank field does not match a selected value. **Edition evidence → Include unconfirmed editions** adds a labeled result only if one selected criterion matches and a requested engine or runtime is missing in that same edition. A conflicting field excludes that edition. A documented match takes precedence. The URL retains `evidence=include`. Filtered JSON and CSV include `editionMatch` and `editionFilter` without filling gaps in the source data. A record can list several storage modes or channels across its product family. The release link is the publisher's source. Review dates are editorial dates.

Choose **Compare** on up to four cards and open **Compare** in the header. Comparison IDs travel in the URL. Remove a column with its close button. Use **Back to catalog** to preserve selections and filters. The export menu on the catalog downloads all matching records, including later pages. On the comparison page it downloads just the selected columns as records. Both use the same JSON envelope and CSV columns as the full dataset.

## Ecosystem

Family and ownership graphs use the labeled edges from the [family tree](docs/browsers/family-tree.md) and [ownership map](docs/browsers/ownership.md). The builder reads the simple Mermaid form `A[Optional label] -->|relationship| B`. It rejects unfamiliar edges. Select a node to see incoming and outgoing relationships, then follow the evidence link for limitations.

The [timeline](docs/browsers/timeline.md) is a three-column table. Keep one linked event per row and preserve date precision. The portal extracts these records into `ecosystem.json`. Category and status charts derive their counts from the published records. Each bar opens the matching catalog view.

## Accessibility and history

Use Tab to reach the skip link, `/` to focus search, Escape to close the filter dialog and Enter to follow a focused result. On phones, use the Menu button and category selector. Scroll wide comparisons horizontally. Records and diagrams use real links. The theme button starts from the system preference and remembers overrides on this device. The guide has its own theme control.

Downloads lists source snapshots by release. A tag preserves the corresponding documentation and data in GitHub. Historical builds can be regenerated from the release's own instructions when available. Older tags predate the web interface.

CI runs Chromium journeys under the repository prefix, checks phone layouts, and runs axe on the catalog in light and dark modes. These automated checks cover selected WCAG criteria. Manual review with screen readers and real devices remains useful.

The packaged guide keeps its repository links and omits the theme's live GitHub statistics widget. Browsing the tested catalog-to-guide journey requires only the static host. Outbound links still open their external destinations when selected.

## Project support

GitHub Sponsor uses the account in [.github/FUNDING.yml](.github/FUNDING.yml). Keep the README, catalog header, phone menu and static footer linked to [OSINTech on Buy Me a Coffee](https://buymeacoffee.com/osintech). The catalog opens the profile in a new tab without sending the referring URL. Both [graphics](web/ASSETS.md) load from the site. Browser tests check the destination and intercept the navigation so the tests never contact the payment service.

## Compatibility from 1.0.0

- The project prefix is `/browsers-antidetect/`. Preserve `guide/` and published article paths. When moving an article, leave a working redirect or compatibility page and test the previous link.
- Keep fragment routes `#catalog`, `#resource/<id>`, `#compare?ids=<id>,<id>`, `#library`, `#ecosystem` and `#downloads`. Resource IDs are permanent. Preserve old IDs when a product is renamed. A saved-only view depends on IDs stored on that device.
- JSON schema 1 uses a versioned envelope with a records array. Preserve existing keys, the meaning of null, field types and CSV columns in order. Consumers should tolerate additional optional fields. A breaking change requires a major release, migration notes and an updated schema number.
- The current downloads track the published build. For reproducible citations use the tagged source in Downloads, the record ID, the review date and the version. Tags remain immutable. See the [release policy](CONTRIBUTING.md#releases).

## Deployment and recovery

The repository uses GitHub Actions as its Pages source. [Guide checks and Pages](.github/workflows/guide.yml) runs validation, compilation, data tests and browser tests on pull requests and pushes to main. Only a successful main build uploads `dist/`. Only the deployment job can write to Pages and request an identity token. The public check uses a read-only job and fetches the published version, counts, guide, section index and graph.

After a deployment, run `python -m scripts.verify_pages` from the checked-out release. It allows for propagation and fails on a stale version or missing content. For a failed build, inspect the failing job and fix its source. For a release regression, restore the last working source in a new patch release, retain the old tag and run the full checks. The [workflow history](https://github.com/bormaxi8080/browsers-antidetect/actions/workflows/guide.yml) records build, deploy and verification results.

## Artwork and README preview

The [icon registry](data/icons.yaml) is independent of sort order. The builder verifies file hashes and formats, local symbol IDs, group membership and missing or extra files. Every new resource needs one reviewed logo or an explicit topic assignment. See the [asset guide](web/ASSETS.md) for provenance rules. Update the version before regenerating the report with `python -m scripts.icons --write`.

Playwright decodes the local files, simulates a missing image and examines every page in both color schemes. To refresh the linked README image after building the portal, run `npm run preview:readme` and inspect `img/catalogue.png`. The capture uses the real site on the test server with no external assets or injected content.

### Comparison pages

[Comparisons](https://browsers.osintech.dev/compare/) reuse reviewed catalog profiles. The curated questions, test suggestions and stable resource IDs live in `scripts/directory.py`. Keep existing slugs stable. Build with `python -m scripts.portal` after the guide build. Check the sitemap, category index and profile backlinks. The interactive comparison remains available in the catalog.

## Browser glossary

Edit [the glossary](docs/research/glossary.md) in English. Keep level-two headings for letters and level-three headings for terms. The first paragraph contains the definition, example and interpretation limits. Put links in the next paragraph. Maintain the alphabet links and [review map](reports/discovery/glossary.md).

The portal loads glossary assets only on this page. Search matches exact titles first, otherwise each query word must match a word prefix in the title or definition. Related links stay outside this local search. A [saved query](https://browsers.osintech.dev/guide/research/glossary/?q=browser+context) can be shared. Escape clears it. Markdown links and anchors also work without JavaScript. The library searches all indexed guide sections.

## Artwork and platform coverage

Open [Data Quality](https://browsers.osintech.dev/#quality) to filter by project image, topic symbol, country flag, platform or extension host. Combine a badge with any existing catalog filter. The badges in downloads/icon-coverage.json count records once per badge type within each group. They overlap. References can intentionally have no platform.

A country flag identifies the entity and basis shown on the profile. For example, Google's registration uses US terms. Regional operators and storefronts may differ. Docker on Steel and Crawl4AI refers to self-hosting. Web on Browse AI refers to its dashboard. The curl download directory includes third-party builds. A platform badge alone implies no upstream support guarantee.

## Browser Ownership Intelligence

Open [Ownership map](https://browsers.osintech.dev/#ecosystem?view=ownership) under Ecosystem. Choose an organization or open it from a product. Share the resulting URL to preserve the selected company. Check each event's date and source before interpreting an announcement as a transfer of control. The [guide](docs/browsers/ownership.md) explains the distinctions.

## Browser DNA 2.0

Open [Browser DNA](https://browsers.osintech.dev/#ecosystem?view=dna) and expand Filter DNA. Set the rendering engine, JavaScript runtime, publisher or origin country, developer, publisher, event period, status and relationship as needed. Apply filters and choose a profile or switch to [Event history](https://browsers.osintech.dev/#ecosystem?view=dna&mode=history). Bookmark the URL to repeat the selection.

The period is a year or decade containing a recorded event. A timeline can include the developer's corporate history. Product characteristics reflect the catalog snapshot. A filtered view cannot establish which builds existed or which engine shipped in a given year. Relationship filters select either endpoint. The event list includes all matching products' milestones with related products shown for context.

## Browser History & Graveyard

Open [Graveyard](https://browsers.osintech.dev/#ecosystem?view=graveyard) under Ecosystem. Filter by historical engine and transition type. Select a heading for a permanent link or use Related events to open its timeline. Year, decade and topic selections are shareable. The timeline includes broader product-family history, including events that predate a particular edition. Archive-only entries can exist without an active catalog listing.

## Release calendar and channel archives

The existing Pages job refreshes public metadata. Additional Edge targets share one response. Chrome adds three public VersionHistory requests. No extra job, paid service, installer or browser account is required. Use [the calendar](https://browsers.osintech.dev/#ecosystem?view=releases&tab=calendar) to browse by publication month, product and day. Select the active day again to see the whole month.

Each refresh retains up to 30 observations per target. At a release review, verify data/channels.json, then preserve a new dated copy under data/channel-archive/YYYY-MM-DD.json. Keep prior files unchanged. These checkpoints cover reviewed snapshots only. Scheduled builds reuse published history and never write to Git. RSS and Atom continue to use first observation dates.

## Standalone browsers

[Browse 100 profiles](https://browsers.osintech.dev/#catalog?group=browsers) in 1.94.0. This total includes historical editions. Check lifecycle notices before choosing a browser. A platform badge identifies a documented target and does not guarantee current packages for every OS release.

Use the [BSD filter](https://browsers.osintech.dev/#catalog?group=browsers&platform=BSD) to compare Dillo and Luakit. Open [Camino](https://browsers.osintech.dev/#resource/camino) to follow its retirement notice into the graveyard. The standalone group excludes embedded views, extensions and hosted browser infrastructure.

## Extensions Intelligence

[Browse extensions](https://browsers.osintech.dev/#catalog?group=extensions) or [filter Firefox MV3](https://browsers.osintech.dev/#catalog?group=extensions&host=Firefox&manifest=MV3). Search by Chrome ID, Firefox GUID or listing slug. Compare up to four products. For a single product, open the technical section to see its editions side by side.

[SingleFile](https://browsers.osintech.dev/#resource/single-file?section=technical) shows why package version alone is ambiguous. Both reviewed builds are 1.52.0. Chrome MV3 declares identity as optional while Firefox MV2 declares it as required. See the [extension review method](docs/research/extensions.md#reading-package-evidence).

## Automation, AI and cloud infrastructure

[Compare a local binding, a hosted browser and a cluster](https://browsers.osintech.dev/#compare?ids=playwright-python,browsercat,moon). The compatibility row keeps each execution model beside its targets and interfaces. Open a technical profile and follow an interface to filter the catalog. [Hosted Playwright](https://browsers.osintech.dev/#catalog?execution=Hosted&interface=Playwright) requires both attributes in one documented configuration.

Local identifies the client or browser running on the user's machine. It can still call a remote model. Self-hosted refers to a service managed by the operator. Hosted means provider infrastructure. Specification, Reference and Historical distinguish documentation and past implementations from deployment options. The catalog describes selected configurations and makes no guarantee of interoperability, pricing or service availability.

## Research Library 2.0

[Publications](https://browsers.osintech.dev/#library?view=papers) and [field guide sections](https://browsers.osintech.dev/#library) have separate search views. Paste a DOI or combine an author or institution with year, topic, venue and material. The download links export the entire bibliography.

The publication profile pairs authors with affiliations in source order. Missing affiliations remain unverified. W3C entries name editors. Editorial abstracts summarize the research question and result. The methods and limitations describe scope. Product links suggest related reading without implying a product was evaluated. Publication marks identify a venue or source.

The 2026-12-30 release passed independent parsing with bibtexparser 1.4.3 and rispy 0.10.0 and validation against the [CSL data schema](https://github.com/citation-style-language/schema/blob/master/schemas/input/csl-data.json). Automated offline tests check key, author, title, DOI and year consistency without external dependencies.

## External sources

Open [External sources](https://browsers.osintech.dev/#library?view=sources) in the library. Search by directory, product, operator or review notes. Choose Added to see new catalog entries. Existing points to a previously listed product. Related points to a different edition or component. Held and excluded items have no catalog link. Counts refer to selected listings and include repeat appearances across directories. Directory marks are local and search works without contacting providers.

## Privacy and supply chain

Open [Privacy & supply chain](https://browsers.osintech.dev/#library?view=privacy) from the research library. Search for a CVE, product, SHA-256 digest or phrase. Combine topic, source type and platform filters. Open a product to see all findings in its Privacy tab and use Back to evidence to return. The [lab view](https://browsers.osintech.dev/#library?view=privacy&lab=yes) isolates controlled observations. The download includes both views.

The main review combines overlapping evidence. Filter by Notice for editorial summaries, including mixed access and retention topics. Select Advisory for specific security bulletins. Dates distinguish a release or incident from the review. A fixed build does not identify every affected version. Historical fixes are included for research. Use a currently supported release.

Maintainers edit `data/privacy.json` for individually sourced findings. The build also reads existing notices, documented account fields, package inventories and archived signature results. Test with `python -m unittest discover -s tests -p test_privacy.py`. A changed digest or version requires a fresh review before associating a proof. Builds run offline and perform no new package or behavioral tests.

## Browser Intelligence Database

[Compare releases](https://browsers.osintech.dev/#database) by selecting From and To. Both directions are supported. The initial comparison uses v1.85.0 and the current release. The URL preserves both selections. Membership is reconstructed from release differences. Open the full snapshots for historical product fields or [changes](https://browsers.osintech.dev/#changes) for edited field names.

The [migration guide](MIGRATION.md) documents schema 2 and the SQLite tables. The static build reads only public product data and requires Python's standard SQLite library. The compatibility baseline lives in [reports/database/contract.json](reports/database/contract.json). The build checks every original v1 path and product round trip. Run `python -m unittest discover -s tests -p test_database.py` before publishing. Archive product projections when cutting a release and retain prior snapshots.

## Research Dashboard

Open the [dashboard](https://browsers.osintech.dev/#research) from Library or Data Quality. Search by stable ID, text or product and combine priority, work type, status and area. Product profiles link back to their pending tasks. The default queue includes open, planned, deferred and recheck work. Closed tasks remain available through the status filter. Deferred work is outside the current review. A release on or after an explicit revisit date moves an unresolved task to Recheck.

Four research filters can be combined with existing catalog filters. Needs research requires an explicit pending task link. Missing metadata means at least one Unknown field. Missing artwork means the card uses a topic symbol. Unverified evidence means at least one populated field lacks a dedicated citation. Groups can overlap. Product review dates refer to the record, not the question.

Verified coverage divides Verified fields by all applicable fields. The six-release chart measures documented values and includes those without field-level citations. Counts may rise when products are added. Historical task counts before 2.1 are unavailable. See the [editorial rules](TODO.md#research-register) for priorities and the [export contract](API.md#editorial-research-register).

## Reading a product profile

The meter counts documented catalog fields among applicable fields. It excludes optional background facts and does not measure safety. Open [Falkon](https://browsers.osintech.dev/#resource/falkon) for name history and [Vieb](https://browsers.osintech.dev/#resource/vieb?section=releases) for a dated tag. Check the scope before comparing editions. A free download can include purchases, and store sellers can vary by country.

## Compare 2.0

Choose Compare on up to four cards and open Compare selected. Each column can show a documented platform edition. This narrows Editions, Engine notes and Runtime together. Other fields retain product-level scope. Different marks unequal values across columns, including gaps. Hide empty rows removes rows without recorded values. Source links point to field evidence when available. Catalog profile opens the corresponding record for context.

Save set stores a named comparison in this browser. Copy link shares products, editions and filters. Names and search terms stay private. Links resolve against the current catalog. If the edition label changes, the column returns to all editions. Export the visible table to CSV or Markdown to preserve the values. Download JSON retains full records. Print / PDF uses the browser print dialog and its Save as PDF destination.

## Collections and curated lists

Open [Collections](https://browsers.osintech.dev/collections/) from the catalog, library or footer. Each static list has a shareable address and works without JavaScript. The project uses the same product cards for categories and lists. The review date covers selection criteria and membership. See the linked profile for the product review date.

Edit `data/collections.json` to change membership. Retain published slugs and reference existing catalog IDs. Check the criteria, dates and warnings before publishing. The portal builds the sitemap, profile backlinks and JSON download. The browser test setup renders a 1200 × 630 local preview for every list.

## Personal workspace

Choose Notes & lists on a product or open [Workspace](https://browsers.osintech.dev/#workspace). Enter collection names and tags separated by commas. Filter My resources by collection, tag, favorite or reading status. Entries missing from a later catalog remain under Unavailable with their original IDs.

Use Private searches for queries that should stay out of the address bar. Save search to workspace captures existing catalog filters. Ordinary catalog searches and links to public comparisons still use URL fragments. Opening a comparison exposes its selected products and edition settings. Private names and notes stay local. History keeps the 50 most recent distinct comparisons with at least two products.

The interactive app loads no analytics script. Static guide and directory pages retain their existing analytics. IndexedDB belongs to the current site and browser profile. People with access to that profile can read the workspace. There is no account or server copy. Export before clearing site data, using private browsing or changing domains. If storage is blocked, edits last only until reload.

### Backups

Export backup creates an unencrypted JSON file. Keep it private. Import accepts a schema 1 file of at most 5 MiB. Exact duplicates collapse. Conflicting IDs or names, unsupported fields and malformed comparison links fail validation. Confirming a valid import replaces the current workspace in one transaction. Restore previous workspace swaps the current and previous copies. The next import replaces that recovery copy. Export separately to preserve older versions.

## Offline mode and installation

Open [Offline mode](https://browsers.osintech.dev/#offline) on HTTPS or localhost. Use Install app when offered, or your browser’s installation menu. Installation and offline downloads are separate choices. In the browser or installed app you intend to use, select the optional field guide and product artwork, choose Save or refresh, wait for confirmation and reload. Open the app once before going offline.

The base pack includes the interactive catalog, local search, comparison tools and download files. Without artwork, product cards can show category symbols. Static profile URLs, collections, standalone directories, database APIs, external references and third-party services need a connection. The field guide pack contains the locally hosted guide files.

The saved edition stays active online until you refresh or clear it. Check for updates reads the published manifest. Refresh downloads the selected set and reuses matching verified files. Reload open tabs after changing versions. Roll back swaps in the previous verified copy. A failed download leaves the active copy in place. After an interruption, retry or clear saved copies to reclaim staging space. Clearing copies keeps IndexedDB workspace data. Export private notes before clearing browser site data.

The browser needs Cache Storage, service workers and Web Locks. Allow room for a saved copy, a previous copy and a temporary download. A browser can evict stored data. When a file is missing on navigation the worker tries a complete previous copy. If neither copy is complete, reconnect and refresh. The manifest hashes check consistency against the same publication. They are not independent signatures.

### Building and testing

The portal generates `offline.json` from the static tree. Each group lists relative paths, byte lengths and SHA-256 digests. Exclude generated social previews and personal storage. The service worker serves only same-scope files saved by the explicit download. Network responses never enter a runtime cache automatically. Run `npx playwright test offline.spec.js` after the portal build to exercise cold launches, interrupted downloads, cache isolation, version mismatches and rollback.

## Browser World Map

Open [the map](https://browsers.osintech.dev/#ecosystem?view=world) from Ecosystem. Pick a shape or country name, or zoom to Europe. Use the controls to separate project origins, developer bases, registrations, headquarters, parent registrations, regional presence and specific address types. Each country list links back to the relevant profiles and sources.

The total counts distinct products across the filtered records. A product can appear in multiple countries. Engine distribution counts each documented edition engine once per product, preserving names such as WebKitGTK. An empty area means no matching evidence. Counts do not estimate usage or market share. Historical labels describe a product generation. Country boundaries come from [Natural Earth](https://www.naturalearthdata.com/) and do not reconstruct historical borders.

The base offline pack includes the SVG paths and evidence. Add the artwork pack for flags and logos. No tile server or location permission is required.

## Browser Family Tree

Open [Ecosystem → Browser Family Tree](https://browsers.osintech.dev/#ecosystem?view=family). Choose a family, relationship or product, then select a decade and a year. Time selections narrow dated events only. The branch list keeps undated connections visible. A shared engine alone does not establish a fork, and an acquisition records a change in ownership.

Use [the text view](https://browsers.osintech.dev/#ecosystem?view=family&layout=text) for a linear reading order. Copy the address to share selections. The parameters are `line` (family key), `relation` (kind key), `focus` (catalog ID) and `period` (201 for the 2010s or 2018 for one year). Refresh a saved offline copy to include this release.

## Ownership Intelligence 2.0

Open [Ownership map](https://browsers.osintech.dev/#ecosystem?view=ownership) to browse organizations. Each card counts unique linked products, including those reached through a subsidiary. Follow a product to return to its listed publisher, project or collaborator. A holding company links through the subsidiary that has the product role.

[Atlassian](https://browsers.osintech.dev/#ecosystem?view=ownership&company=atlassian) illustrates the distinction between a change of jurisdiction, announced transaction terms, purchase accounting and the date control passed. Company financial figures describe the scope in the filing. Do not allocate them to individual products without supporting evidence.
