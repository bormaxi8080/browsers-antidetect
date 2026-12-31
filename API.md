# Static catalog API v1

For the new keyed database see [API v2](https://browsers.osintech.dev/api/v2/index.json) and the [migration guide](MIGRATION.md). All paths below remain on v1.

Start at the [index](https://browsers.osintech.dev/api/v1/index.json). All paths in the manifests are relative to that API root. HTTPS GET returns UTF-8 JSON. No account is required. The site does not process query filters. Filter downloaded data locally and cache responses.

```sh
curl --fail --silent --show-error https://browsers.osintech.dev/api/v1/products/linked-helper.json
```

| Path | Contents |
| --- | --- |
| catalog.json | All public catalog records with stable IDs, absolute profile and guide links and the catalog version |
| categories.json, statistics.json | Group labels and totals |
| products/index.json | All resources, including publications |
| browsers/index.json, publications/index.json | Subsets by group |
| engines/index.json | Resources classified as engine documentation |
| companies/index.json | Organization profiles with dated control evidence and legacy diagram edges. Use slug to resolve control links. The original the-browser-company.json path maps to browser-company. |
| release-events/index.json | Reviewed publisher events keyed by stable discovery ID |
| releases/index.json | Channel observations and last successful UTC check dates |
| changes/index.json | Historical field differences by release. Changes can refer to retired IDs. |
| ecosystem.json | Timeline, directed relationship triples and release observations |
| schemas/product.json | [Product schema](schemas/product.json) under JSON Schema 2020-12 |
| checksums.json | SHA-256 of each JSON file except the manifest itself, computed over the exact bytes including the final newline |

The contract version is independent of the catalog release. Accept new optional keys and preserve nulls. A breaking change requires a new API prefix and migration instructions. [Field definitions](DATA_DICTIONARY.md) explain scope. The API excludes draft inventory IDs, local artwork and pending license research. Use [tagged sources](https://github.com/bormaxi8080/browsers-antidetect/tags) for historical editorial records. Daily channel observations can change between releases. Record the date and checksum for reproducible use.

Credit the project and preserve the [reuse terms](RIGHTS.md). External sources and linked software retain their own terms.

## Browser DNA

[Download DNA](https://browsers.osintech.dev/downloads/dna.json) for the dna and dnaHistory arrays also published in ecosystem.json. Each history entry links products by catalog ID and includes date, kind, note, source and reviewed. Dates preserve year, month or day precision. An optional company slug points to the organization affected by a corporate event. A year-only entry does not establish order within that year.

In 1.91.0 a fork can join two rendering engines. A runtime edge identifies a JavaScript engine. A replacement edge identifies a recommended alternative. Development and control remain in organizations. A product's platform variants determine engine and runtime filter matches within one edition.

[Browser DNA](https://browsers.osintech.dev/#ecosystem?view=dna) reads the same `dna` array as `api/v1/ecosystem.json`. Join `parent` and `child` to catalog IDs. Read `kind` from child to parent. A `base` denotes an upstream codebase, a `fork` records explicit fork attribution and an `edition` identifies a product variant. Check `scope` and `source` before applying the relationship to another platform. The `reviewed` date records an evidence check, not the start of the relationship. Missing edges are unresolved.

Automation edges use the same child-to-parent direction. An `integration` connects a tool to a supported platform, protocol or library. A `target` identifies a documented browser option. A `migration` links a recommended destination (child) to an earlier tool (parent). These relations make no claim about code ancestry, ownership or exclusive dependencies. Read the scope for optional and archived integrations.

The `engine` relationship links a WebKit consumer to the WebKit engine record. This parent is in research tools. It does not imply a fork. For release data, Chromium snapshot versions are revision numbers and Safari Technology Preview uses release numbers. Vivaldi Debian rows separate the upstream version from `packageRevision`.

## Lifecycle evidence

Optional product details include `lifecycle` (an array of Historical and/or Outdated), `supportNote` (edition scope) and `supportSource` (HTTPS evidence). Missing annotations imply no support verdict. The `successor` DNA edge records migration from parent to child without implying shared code. The interactive [historical filter](https://browsers.osintech.dev/#catalog?lifecycle=Historical) and [outdated filter](https://browsers.osintech.dev/#catalog?lifecycle=Outdated) select independent sets.

## Country attribution

The optional details fields `country`, `countryCode` (lowercase ISO alpha-2), `countryEntity`, `countryBasis`, `countrySource` and `countryReviewed` travel together. Filter by country and basis together when comparing like evidence. Project origin, developer base, a registered entity, a publisher address and headquarters are distinct observations. The Contributor address basis identifies a documented contributor only. It makes no claim about ownership or the origin of every build. An absent flag is an open question or an inapplicable attribution.

## Extension hosts and environments

The optional `details.extensionHosts` array lists documented extension builds for Chrome or Firefox. It is also exported as `extensionHosts` in CSV. The [Chrome filter](https://browsers.osintech.dev/#catalog?host=Chrome) and [Firefox filter](https://browsers.osintech.dev/#catalog?host=Firefox) are independent of the platform filter. Combining them finds records with both kinds of evidence. It does not verify that an extension runs on a particular OS. See the individual store entries for version limits.

A Web platform denotes the service interface. Docker denotes a documented container deployment. Neither identifies the operating system of a remote browser. A missing engine on a mobile edition cannot inherit a desktop engine from the same product.

## Device profiles

Filter products on `group=device-browsers` in the exported dataset. The required detail fields are `deviceFamily` and `integration`. Optional fields include `deviceMaker`, `firmware`, `inputMethods`, `updateMethod`, `hardwareRequirements`, `scriptSupport` and `deviceUserAgent`. CSV uses the same names. Device support is scoped to the listed models.

[TV engines](https://browsers.osintech.dev/downloads/tv-engines.json) maps a model year or range to a platform version and web engine. Each record links a profile and a dated source review. A null `browserException` means no separate browser version is recorded. Do not infer installed firmware, patch status or a standalone browser version.

Automotive profiles use `group=device-browsers` and `category=Automotive`. The `vehicleUse` field describes the documented scope and limitations. Never infer a driving interlock from the OS or browser name. The `deviceMaker` field refers to the cited vehicle example.

Gaming console profiles use `group=device-browsers` and `category=Gaming Consoles`. Filter by `consoleType` (Home console, Handheld or Hybrid). Historical labels refer to documented editions and do not establish whether a particular unit can still open web pages.

Headset profiles use `category=VR / AR Browsers`. Read `xrSupport` in details or CSV for the documented scope. Match platform and engine in the same variant. A headset entry alone does not establish support for an immersive session mode.

Filter by `category=E-Reader Browsers` and `platform`. The `readerFeatures` field in details and CSV describes documented reading or navigation features. Check `deviceFamily` for the scope of each example.

Use `category=Smart Display Browsers` and `platform=Echo Show` to compare editions on the same device. The `displayAccess` text in details and CSV describes how users reach websites and any documented restrictions. Check lifecycle before interpreting historical access.

Filter on `category=Single-Board Computer Browsers` and `platform=Raspberry Pi OS`. The `boardSetup` field in details and CSV describes installation for that environment. Repository and license refer to the upstream browser. Each row describes one distribution context, so counting rows does not count unique browser projects.

Use `category=Handheld Device Browsers` and `platform=SteamOS` to find desktop packages for Steam Deck. The `handheldUse` field in details and CSV records device-specific launch or application behavior. Handheld consoles remain available under `category=Gaming Consoles` with `consoleType=Handheld`.

For Android terminals, use `platform=Android` in the handheld category. Filter with `handheldType` (Desktop browser, Enterprise browser or Web client) to separate dedicated browsers from mixed-purpose clients.

Use `category=Microcontroller Browsers` with `renderingMode` (On device, Gateway reader or Remote display). Read `pageProcessing` for the division of work and any optional intermediaries. Both fields appear in record details and CSV. The platform identifies the microcontroller family.

Filter `category=Embedded Runtimes` by `runtimeType` (Platform WebView, Embeddable library, Application framework or Embedded port). These components use `integration=Web runtime`. Read `updateMethod` alongside the platform variant. Both runtime type and update method are available in details and CSV.

Filter `category=Kiosk Browsers` by `kioskType` (Dedicated app, Browser mode, Managed web app or Kiosk OS). The `sessionControl` field describes documented controls and prerequisites. Both fields appear in details and CSV. A timeout alone gives no assurance of data removal.

The `Kiosk OS` integration and deployment identify a dedicated operating system. Each supported browser choice has a separate variant. The `Browser mode` integration refers to a configuration of an existing browser. ChromeOS web kiosks use `Web runtime` integration with the `Managed web app` deployment. Count deployment profiles separately from distinct browser products.

The `Physical media` integration value identifies a browser distributed on a cartridge or disc. Check `hardwareRequirements` for required accessories.

## Website screenshots and rendering

Since 1.79.0, records in the Screenshot API category include five fields under `details` and in the flat CSV. Other categories leave the columns empty.

- `fullPage` and `pdfOutput` use `Documented` or `Unverified`.
- `captureSchedule` and `changeDetection` use `External`, `Built-in (eligible plans)` or `Unverified`. External means the documented workflow delegates the step to the caller.
- `captureNotes` describes service-specific behavior. Job history alone does not establish archival replay.

Unverified indicates an evidence gap. See the [capture guide](docs/preservation/screenshots.md) for the comparison and sources.

## Visual extraction and web data APIs

From 1.80.0, the Visual extraction and Web data API categories include two fields in JSON `details`, CSV, filters and comparisons. Both describe one documented workflow per product. Products can offer other routes and formats.

- `extractionWorkflow` describes the selected task or API, for example `Desktop task` or `Search and extract`.
- `resultType` distinguishes repeated `Rows`, document-level `Page content` and schema-based `Structured data`. This describes the useful unit, independent of file encoding.

The hosted `scrapegraphai-api` and `context-dev` records have distinct IDs from `scrapegraphai` and `blood-browser`. Repository licenses apply to the named implementation or client. See the [workflow examples](docs/extraction/web-data.md).

## HTTP client defaults

From 1.81.0, HTTP client records expose two fields in JSON `details`, CSV and comparisons. Other tools leave them empty.

- `getRedirects` is filterable. `Automatic` means a default GET follows redirects. `Opt-in` means the caller must enable following them.
- `timeoutPolicy` describes defaults and their scope. Inactivity timers and total transfer deadlines are not directly comparable.

These values describe documented client behavior before user configuration. They do not describe other methods or every downstream build. See the [local HTTP and JSON example](docs/extraction/http-data.md).

## Release Tracker events

Use [the API index](https://browsers.osintech.dev/api/v1/release-events/index.json) for individual records or [download all events](https://browsers.osintech.dev/downloads/release-events.json). The same rows appear in `ecosystem.json` under `releaseEvents`. Existing channel observations retain their schema.

- `product` joins a catalog ID. `kind` gives the main change. `version` is optional across kinds. A retirement may apply to one protocol only.
- `published` is YYYY-MM-DD for a publisher notice, publisher metadata or initial package upload. A YYYY-MM string preserves month precision. Read `basis` as publisher, metadata, package or month. Month-only entries sort after dated entries of that month.
- `discovered` and `verified` are project review dates. `directoryChecked`, `archiveAddition` and `discoveryUrl` describe the directory entry. Never parse the ID as a date.
- `source` is the primary reference. Optional `evidence` narrows a rolling log to a release tag or package. The `summary` describes what the publisher announced.

## Product background

The optional additive fields `profileFacts` and `alternatives` appear in [products](https://browsers.osintech.dev/api/v1/products/mozilla-firefox.json) and catalog JSON. Each [reviewed fact](data/profile-facts.json) supplies a string value, scope, source and ISO review date. Missing facts remain absent. A launch year can denote a named generation or stable milestone. Each comparison candidate supplies its ID, name and common platforms. An empty platform list indicates a specialty-only match. See the [selection rules](SITE.md#product-profiles).

Join [catalog changes](https://browsers.osintech.dev/downloads/changes.json) by product ID to reconstruct the list of recorded edits. From 1.87.0, `profile.` and `citation.` identify changed background and field-source entries. Derived comparison lists can change when another record changes. The eight-field quality denominator and CSV columns remain stable.

## Pricing and access

The optional `access` array in [product JSON](https://browsers.osintech.dev/api/v1/products/firecrawl.json) and catalog exports represents individual offers. A missing or empty list means no offers have been documented. Match all constraints against the same array item. See the [field dictionary](DATA_DICTIONARY.md#pricing-and-access) and [schema](schemas/product.json).

## Ownership evidence

[Download ownership.json](https://browsers.osintech.dev/downloads/ownership.json) or read the organizations member of [ecosystem.json](https://browsers.osintech.dev/api/v1/ecosystem.json). The snapshot review date covers all entries. Entities are keyed by stable slug. Facts and product roles pair a value with an evidence URL. Product keys are catalog IDs. Relationships connect a group parent to a child. Each event stores its ISO date, stage, description and source in order. Empty events indicate an undated relationship. Missing links imply no conclusion. The legacy ownership diagram remains available separately.

## Browser history

[Download history.json](https://browsers.osintech.dev/downloads/history.json) or use the timeline, graveyard and historyReviewed fields in ecosystem.json. The timeline keeps its display dates, with topic and optional entry, related archive IDs or company slug. Graveyard dates retain day or month precision. Each record has a stable id, a nullable catalog product ID, the historical engine, event kind, note and source. Optional version and reason pairs contain scoped text and a URL. The next tuple contains the target catalog ID, the migration scope and the source. An engine transition can point to the same product. A missing value makes no claim.

## Release calendar and archives

[release-calendar.json](https://browsers.osintech.dev/downloads/release-calendar.json) matches releaseCalendar in ecosystem.json. Publications have stable IDs, product IDs, dates, evidence basis, titles, descriptions, URLs and verification days. The channel basis denotes publisher-dated channel updates. Observations join targets by channel ID and preserve the earliest retained UTC day for each version. Several versions can share a day. Channel history entries can include published and checked when the feed identified a publication date.

The snapshots array lists dated checkpoints available under downloads/channel-archive/YYYY-MM-DD.json. The [ICS file](https://browsers.osintech.dev/downloads/releases.ics) contains transparent all-day events with exclusive end dates. DTSTAMP uses midnight UTC on the recorded verification day. UIDs distinguish platform releases and product updates. Calendar membership can change as rolling versions expire. RSS and Atom remain observation feeds.

## Extension packages

The optional `extensionPackages` map in [product JSON](https://browsers.osintech.dev/api/v1/products/single-file.json), catalog JSON and the matching CSV column is keyed by Chrome or Firefox. Each entry includes distribution, listing, identifier, version, manifest number, package SHA-256, review date and four permission arrays. Firefox Add-ons entries also have a slug. Publisher and policy can be null. Missing hosts have no reviewed snapshot. Empty arrays describe the selected manifest fields only.

## Automation configurations

[Moon product JSON](https://browsers.osintech.dev/api/v1/products/moon.json) illustrates the optional `automationConfigs` array, also available in catalog JSON and serialized in the corresponding CSV field. Each object contains `deployment`, `compatibility`, `interfaces`, `source` and `reviewed`. Match multiple properties within the same object. Interfaces include programming languages, client libraries, protocols and human interfaces. A missing combination means it was not recorded. License and repository scope remain product fields.

## Publication metadata

Read the `citation` object in [product JSON](https://browsers.osintech.dev/api/v1/products/popets-2025-0038.json) or catalog JSON. The `authors` and `affiliations` arrays align by index. A null affiliation indicates missing evidence. The `related` list contains contextual catalog IDs. The `abstract` is an editorial summary. Follow `fullText` for the original. The optional `artifact` link can cover several materials. A null `code` or `dataset` does not establish absence.

[CSL JSON](https://browsers.osintech.dev/downloads/references.csl.json), [BibTeX](https://browsers.osintech.dev/downloads/references.bib) and [RIS](https://browsers.osintech.dev/downloads/references.ris) use the catalog ID. Guidance editors use the RIS secondary author field.

## Discovery reviews

[directories.json](https://browsers.osintech.dev/downloads/directories.json) mirrors the catalog's `directories` array. Each directory supplies its base URL, policies, operator, scope, terms, bias, review date, local logo metadata and selected decisions. Resolve each decision's `path` against the directory URL. The `target` is a catalog ID for `existing` and `added`, a contextual ID for `related`, and null for `held` or `excluded`. Only count distinct target IDs when measuring product coverage.

## Privacy evidence

[privacy.json](https://browsers.osintech.dev/downloads/privacy.json) contains one row per finding with a catalog `product` ID. Product API v1 exposes the same rows without that ID in the optional `privacyEvidence` array. Absence means no indexed evidence. Each row links to its source. The `topic` is the primary category. `basis` identifies the source type and `strength` describes what it can establish. These labels are qualitative and have no numeric ordering. Filter `basis` equal to `Lab observation` to isolate controlled tests.

`event` is the documented event date when known. `reviewed` dates the underlying record or review. `platform` may identify a browser host. `build` scopes the finding and may describe a branch. `fix` records reported remediation. A null field conveys no conclusion. Use `sha256` with platform and build for exact artifact matching. A published digest alone does not prove authorship. The same product may have overlapping notices, reports and policy statements. Count distinct IDs for coverage.

## Editorial research register

[backlog.json](https://browsers.osintech.dev/downloads/backlog.json) mirrors the `backlog` object in the site download `downloads/catalog.json`. Its own schema is 1. Published v1 and v2 product snapshots stay independent of this editorial queue. Join using a task's `products` array of public IDs. The site catalog adds `researchTasks` on products with pending tasks.

Each task includes a permanent `id`, plain-text `title`, `section`, work `kind`, editorial `priority`, `status`, `products`, optional revisit date (null when unset) and a one-based `line` in the corresponding release tag's TODO.md. Resolve links against that tag. A task can span multiple products or have no confirmed match. Do not count product links as separate questions.

`pending` and `byKind` exclude closed items. `byStatus` counts all registered items, including closures since tracking began. `linkedProducts` counts distinct products with pending work. The `trend` array lists documented field counts and resource totals from available release reports in version order. An empty status bucket can be omitted.

## Profile facts in 2.2

Read each optional `profileFacts` entry as a unit with `value`, `scope`, `source` and `reviewed`. Preserve unfamiliar keys. Organization founding year and Launch year describe different events. Store seller refers to a regional listing. Headquarters and publisher addresses do not establish jurisdiction. Repository license covers only the indicated repository. Release tag captures the GitHub latest pointer at review, including historical or preview tags. Use the release tracker for channel-specific observations.

## Collections

[collections.json](https://browsers.osintech.dev/downloads/collections.json) is an ordered array. Each entry has a stable `slug`, `title`, `description`, `criteria`, `reviewed` date and ordered `items` containing canonical product IDs. Optional `sections` group the same IDs. Join IDs with the product API for current facts and warnings. The date describes list membership.

## Browser World Map

[world-map.json](https://browsers.osintech.dev/downloads/world-map.json) contains the catalog version and an ordered array named `items`. Join `product` to the catalog ID. The optional `company` identifies an entity in ownership.json. Each item includes a lowercase two-letter country code, evidence basis, entity label, source and review date. A separate `relation` URL can support the connection to the product or parent company. Count distinct products within a country and retain multiple evidence rows. Local geography and country labels are under `world` in ecosystem.json.

## Browser Family Tree

[family-tree.json](https://browsers.osintech.dev/downloads/family-tree.json) is a supplemental download. It carries the catalog version and two label dictionaries, `families` and `kinds`. Each edge links `parent` to `child` by catalog ID and explains the relationship in `kind` and `scope`. Events list affected `products`, a `date`, a display label (`kind`) and a filter key (`category`). Both arrays include family memberships, a source and the evidence review date (`reviewed`). A record can belong to multiple families. Count it once across the full dataset. Never infer a start date from the review date.

## Organization evidence in 2.9.0

[ownership.json](https://browsers.osintech.dev/downloads/ownership.json) and API v1 company entries expose entity `milestones` with `date`, `kind`, `note` and `source`. Preserve year, month or day precision. A transaction can appear on both parties’ profiles. For changes of control use `relationships[].events` in the download or `control[].events` in the company API. A missing event date leaves the date unresolved. Entity `icon` paths are optional and relative to the portal root. Product IDs in `products` map to a role and evidence URL. Join through the child to find a parent.
