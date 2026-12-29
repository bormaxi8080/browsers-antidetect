# TODO

Use the [roadmap](ROADMAP.md) for released work. Keep the [dated drafts](drafts/README.md) intact. The generated [bookmark tracker](drafts/STATUS.md) lists each open source with its review question.

## Catalog metadata follow-up

- [x] Check [Lunascape desktop and UC Browser for Android](docs/browsers/directory.md#edition-specific-evidence) by edition and identify the [current directory](https://truth-hounds.org/compendium/) separately from [The Hound](docs/browsers/products/the-hound.md).
- [ ] Obtain build-specific evidence for Lunascape 0.50.1, the current Phoebe alpha and both mobile editions. Confirm the UC desktop engine and the Android U4 revision. Keep the historical Phoebe beta and the regional Android listing scoped to those editions.
- [x] Review the 12 repository license gaps from the December 29 catalog pass. Record SDK, document and README declarations separately from repository-wide licenses.
- [x] Review the seven remaining repositories at pinned revisions. Keep distribution terms, package metadata and publication rights separate. The offline missing-metadata report uses each unresolved record’s `licenseFollowUp` even when a license note is present.
- [ ] Verify the Phoebe desktop agreement given the different scopes of sections 1.1 and 2.2 of the [group terms](https://terms.gu-group.com/terms). Check redistribution of Maxthon release files separately from the [end-user license](https://www.maxthon.com/en/docs/eula/).
- [ ] Obtain explicit licenses for AdsPower localAPI examples, GoLogin’s Python SDK, Runable’s mini-browser CLI and npm package, and Noi’s public resources and desktop binaries. Recheck release-specific notices later in authorized disposable environments if public documentation remains insufficient.
- [ ] Verify the 2026 fingerprinting [code and datasets](https://fingerprinting.study/download.html) separately. Only the extended paper has a confirmed CC BY 4.0 notice.
- [ ] Verify a standalone license for vibetest and the scope of any licenses outside the three Kameleo SDK directories or W3C documents.
- [x] Review the 20 channel and storage gaps across 17 resources. Record the scope of [release and storage evidence](docs/browsers/directory.md#release-channels-and-profile-storage) and distinguish Opera GX Early Bird from update channels.
- [x] Record [Fedora 44 IceCat profile files](docs/browsers/directory.md#gnu-icecat-on-fedora-44) from the pinned RPM and [historical Windows Standard cleanup](docs/browsers/products/the-hound.md#profile-retention-and-releases) from the April 2024 partner article.
- [ ] Obtain current build numbers, release notes and update tracks for The Hound on Windows and macOS. Check profile location, sync and persistence with the publisher. Standard and PRO were edition names. Defer normal exit, restart and crash checks for cookies, search history and site data to authorized disposable environments.
- [ ] Follow up on channels beyond public release records. Check Epic and UC desktop and Android tracks, SessionBox Workstation, post-sunset SigmaOS availability, Dolphin Anty and Incogniton desktop app versus browser component versions, and MoreLogin preview eligibility. Avoid inferring current support from past versions.
- [ ] Confirm regular UC Browser profile persistence, current Iron locations by platform, released Nook behavior, Bromite cookie retention and Onion Browser cleanup timing. Check cookie sharing separately from iCloud items in iCab and Safari Technology Preview. Verify SigmaOS session sync availability before relying on its policy.
- [ ] Defer disk, restart and crash tests for private modes in Blisk, Cromite, Nook, iCab and UC Browser, domain exceptions in Onion Browser and cross-device cookie checks to authorized disposable environments.
- [ ] Defer installation, VM work and runtime measurements. With authorized disposable environments, verify profile boundaries, shared passwords, persistence after normal exit and crashes, and actual update behavior for the documented editions.

## OSINT source review

- [x] Review the [2024 presentation transcript](docs/browsers/products/the-hound.md#engine-evidence) for browser lineage, profile retention and distribution. The demonstration used LibreWolf. The Gecko attribution is inferred from upstream documentation.
- [x] Compare [selected original audio and frames](docs/browsers/products/the-hound.md#engine-evidence) with the presentation transcript. Confirm LibreWolf branding, a saved entry in the open session and the historical Windows-only page.
- [ ] Resolve the gaps in the account of persistence after reopening and the exact macOS import process with written publisher documentation. Verify whether current macOS support means a standalone installer or a profile. Seek dated build evidence for each platform. Defer checking runtime versions, manually saved login retention and profile migration to authorized disposable Windows and macOS environments. Keep updates to the curated links separate from software releases.
- [x] Check [the publisher’s static artwork and public package indexes](docs/browsers/products/the-hound.md#platform-checks-on-29-december-2026). Neither the image date nor the download URL establishes a build version.
- [x] Replace the globe with a [catalog adaptation](docs/browsers/products/the-hound.md#product-artwork) of the hand from the publisher’s static mockup.
- [ ] Check any future standalone Windows and macOS icons and reuse terms against the publisher’s release materials.
- [ ] Confirm the current engine, license, edition availability, signing identity and extension versions from dated publisher material. Verify package contents only in a later authorized review.
- [ ] Verify the exact DNSlytics and Chameleon packages mentioned in the article and Tsurugi edition contents. Keep independent listings separate from any bundle claims.
- [ ] Verify operator support, image providers, API terms, retention and regional differences per search service before adding feature flags. Review search marks for product-specific alternatives to site favicons.
- [ ] Check for dedicated artwork for the two editorial references. Retain book icons until then.

## Privacy evidence follow-up

- [x] Verify [Madify 1.2.3 GitHub build provenance and Authenticode status](reports/madify.md#release-files), compare Windows startup traffic with default, empty and synthetic bookmark lists and [replay sync serialization and local cleanup](reports/madify.md#what-sync-copies-and-what-survives-opt-out) with synthetic records.
- [ ] Compare a verified Microsoft Store package and the installed GitHub edition on Windows 10 and 11 using the same WebView2 build. Check package publisher, installed executable signatures, runtime version and the six-hour update interval.
- [x] Compare [page and quick translation payloads](reports/madify.md#translation-request-contents) on synthetic text, including hidden and dynamically added elements, without sending data to Google.
- [x] Compare [ten-minute Windows sessions](reports/madify.md#ten-minute-network-tests) against a standalone WebView2 host, test [Ember expiry and private-window restart](reports/madify.md#ember-tabs-and-private-windows) and observe [translation of new content](reports/madify.md#translation-on-windows).
- [x] Compare [normal closure, host termination, process-tree termination and session restore](reports/madify.md#crash-recovery-and-profile-residue) on Windows Server 2025. Scan profile files for readable markers and [compare five storage types across Ember and regular tabs](reports/madify.md#storage-isolation-across-tabs).
- [ ] Resume Madify 1.2.3 isolation tests when disposable Windows 10 and Windows 11 environments are available. Match WebView2 versions and record each OS build and runtime separately. Use synthetic same-origin pages to check cookies, localStorage, sessionStorage, IndexedDB and Cache Storage in both directions.
  - [ ] Compare two distinct named profiles with both open, then close and reopen each profile.
  - [ ] Compare two simultaneous private windows in one profile and across profiles, with a regular window as a control. Check again after closing one private window and after reopening both.
- [ ] Repeat the Madify expiry and restart checks on Windows 10 and 11 with matching WebView2 versions. Test downloads that delay expiry and vary the interval between writing a regular cookie and exiting.
- [ ] Compare real application faults and interrupted VM shutdown with forced process stops. Check authorized disposable images for traces outside the readable profile scan, including crash dumps, pagefile, deleted files and compressed or encrypted stores. Keep secure erasure unverified.
- [ ] With synthetic pages, check successful translation responses, embedded frames and native quick-translation clicks separately from the offline replay. Measure delayed traffic beyond ten minutes, cache expiry, redirected icons, third-party icon URLs and whether in-progress sync can cause icon requests after opt-out.
- [ ] Test Madify sync with a dedicated authorized test account and two isolated devices. Check deletion, in-flight uploads at opt-out, re-sync after clearing history, Drive file removal and OAuth revocation separately. Verify deployed sign-in helper retention independently. Ask whether device-local paths and permissions can be excluded from uploads.

- [ ] Track independent retests of current Android and desktop Yandex Browser, Edge device identifiers, Maxthon consent and UC Browser data protection. Record edition, policy and remediation before changing notices.
- [ ] Confirm AdsPower incident scope and remediation against a first-party postmortem. Separate historic incidents from current behavior.
- [ ] Finish a version-by-version review of other browsers, AI agents, hosted automation, profile managers and capture extensions. Prioritize permissions, publisher transfers, retention and update channel integrity. Record package IDs and dates for negative as well as positive findings. Absence of an advisory is not a safety rating.

## Browser privacy review, December 2026

- [ ] Compare Vivaldi’s documented ID check-in with clean desktop, Android and iOS builds. Confirm Samsung settings by region and Onion Browser behavior with current iOS and Orbot.
- [ ] Check the documented DuckDuckGo conversion exception across platforms. Compare Brave regular and Tor window behavior on controlled pages without personal data.
- [ ] Verify distribution overrides for Firefox Developer Edition, Chromium, Chrome for Testing and Safari Technology Preview. Compare Opera and Focus policy statements to current builds. Do not infer behavior from a shared engine.

## Automation and hosted profile follow-up

- [ ] For [GoLogin](https://support.gologin.com/en/articles/14405342-restore-deleted-profiles), [Multilogin](https://multilogin.com/help/how-to-use-trash-bin/), [AdsPower](https://help.adspower.com/docs/trash) and [Octo](https://docs.octobrowser.net/en/profiles/trash-bin/), distinguish the documented recovery windows from backup destruction. Verify regional storage, key custody, deleted-profile backups and team revocation for GoLogin, Multilogin, Incogniton, Kameleo, AdsPower, Octo, Dolphin, SessionBox, Ghost Browser and MoreLogin. Do not equate encryption with provider blindness.
- [ ] Check publisher identity, bundled binaries and optional sync in AliasMode, Donut, Camoucat and CloakBrowser Manager separately from underlying engines. Keep allegations about other distributions out of these records.
- [ ] Confirm Browserling saved-link expiration and Browser.lol retention. Test Browserless masking with synthetic forms. Verify Hyperbrowser and TestMu masking, custom contract overrides and actual purge times across these services. Keep self-hosted deployments separate.
- [ ] Document Atlas retirement in the lifecycle schema. Verify effectiveness of Comet’s per-site task restrictions by build and compare agent data boundaries by model, extension and build. Identify analytics versus actual task payloads for remaining agent projects.

## Extensions, search and capture follow-up

- [x] Check [Matomo selection](reports/extension-network.md#how-tampermonkey-selects-matomo-events) and [Firefox consent persistence](reports/extension-network.md#firefox-consent-and-restart) for Tampermonkey 5.5.1.
- [x] Check [Firefox withdrawal and local ID persistence](reports/extension-network.md#firefox-consent-withdrawal) in one sampled Tampermonkey 5.5.1 profile through restart and re-enabling.
- [x] Replay the [Firefox Matomo timer](reports/extension-network.md#firefox-daily-timer) with controlled time, withdrawal, a new grant and both sampling outcomes.
- [x] Check [Chrome withdrawal and local visitor ID persistence](reports/extension-network.md#chrome-consent-withdrawal) across reload, restart and a new grant under controlled sampling.
- [x] Compare the [Chrome options timer](reports/extension-network.md#chrome-options-timer) across withdrawal, reload and restart with sampling selected and excluded.
- [ ] Repeat the [Chrome timer test](reports/extension-network.md#chrome-options-timer) for at least 48 real hours using direct Chrome Web Store installations. Leave sampling untouched and record which profiles enter the sample naturally.
- [ ] Revoke consent with two Chrome settings tabs already open. Compare the original tab, the second tab, a newly opened tab and a restored tab. Test closing and reloading separately to verify the published workaround.
- [ ] Check whether the Chrome service worker and offscreen document cancel their own timers on withdrawal. Attribute attempts to each context and record suspension, browser restart, sleep and wake.
- [ ] Repeat the [Firefox timer test](reports/extension-network.md#firefox-daily-timer) for at least 48 real hours in idle and active profiles. Record background page unloads, wakeups and restarts separately from scheduled pings.
- [ ] Compare immediate and delayed consent across multiple fresh profiles with equal observation windows. Investigate why the [delayed Firefox grant](reports/extension-network.md#firefox-consent-withdrawal) produced no observed analytics connection until restart.
- [ ] Attribute earlier Chrome and Firefox connection attempts to initialization, daily pings, error reporting or other events where evidence permits. Keep blocklist checks separate. Distinguish blocked attempts from confirmed delivery.
- [ ] Check when the local Matomo visitor ID expires in Chrome and Firefox. Compare withdrawal, re-enabling, extension updates and reinstalling. Record only whether IDs match. Distinguish visitor lifetime from sampling decision expiry.
- [ ] Check the publisher's documentation for server-side retention, deletion requests and whether withdrawing consent affects previously collected records.
- [ ] Retest the Chrome opt-out finding on newer stable releases. Record the browser and extension versions and the first verified change in behavior before revising the 5.5.1 advisory.

- [ ] Check the Nook development findings against a signed release, including SponsorBlock defaults and web suggestion controls. Review retention of reports from local PrivacyTests runs. Verify manager and engine separately for CloakBrowser.
- [ ] Verify a publisher-linked Chrome package for ClearURLs (historical ID lckanjgmijmafbedllaakclkaicjfmnk). The [LocalCDN listing](https://chromewebstore.google.com/detail/localcdn/njdfdhgcmkocbgbhcioffdbicglldapd) labels itself unofficial. Chrome 145 and 159 compatibility requests returned neither package. Recheck availability and attribution before comparing behavior. Do not substitute similarly named extensions for Chameleon, Zeeschuimer or Resurrect Pages.
- [ ] Verify retention and operator details for the Chameleon Firefox package’s geoip-lookup.vercel.app endpoint. Resolve the earlier ipapi.co reference by release. Check Hunchly native application data handling separately from Chrome permissions and confirm deletion of 4CAT datasets independently of the recent list.
- [ ] Match installed builds against the [five package pairs](reports/extension-comparison.json). Check notice dates and whether NoScript consent actually syncs across devices. Repeat the [restart tests](reports/extension-network.md#restart-tests) with a controlled successful rule response and matched Firefox actions. Test different synthetic domains separately from the repeated Site Info domain. Firefox WebDriver blocked direct Site Info navigation. Verify the Firefox UI separately. Distinguish DNSlytics My IP from active-tab lookup. No test here established payload content or server retention. Check live availability and retention at the five Resurrect Pages destinations. Verify ClearURLs update frequency and LocalCDN resource refresh behavior outside packaged files.
- [ ] Check the Yandex app’s own history controls and server retention separately from documented web settings. Identify the PeekVoya lookup processor and check whether lookup logging is active, what retention applies to logs and cached results, and how server deletion requests work. Check which Mojeek API contracts enable zero retention. Verify actual deletion independently at Marginalia and Mojeek. Check hosted Browsertrix backup expiry and revocation of links after sharing.
- [ ] Check masking in Stillio, Visualping, Hunchly and Zeeschuimer exports. Verify backup lifetimes and deletion propagation to external storage and notifications. Confirm Blacklight’s current cache interval beyond the 2024 notice. Check AmIUnique’s research data lifetime separately from its documented cookies.

## Catalog privacy review queue

See the [dated coverage table](docs/research/privacy-review.md). Retain the package version, affected setting, supporting URL and any fix when promoting a question to an advisory.

All previously pending resources now have scoped notices. The follow-up sections below track remaining uncertainties.


## Runtime observations to verify separately

- [ ] Compare the deployed Redis job removal schedule with Firecrawl Simple defaults. Check RSSHub overrides and actual backup lifetimes without collecting real user data.
- [ ] Verify whether upstream tags match the reviewed default branches for Browserbase MCP, CUAWright, HyperAgent and Vibetest. Confirm log redaction in ExecuteAutomation MCP and distinguish demo tracing from the Playwright Computer Use library.
- [ ] Confirm context deletion and device revocation separately for Ghost Browser, Firefox containers and NetworkChuck. Check the scope and expiration of host-side dashboard records.

## Browser evidence to revisit

- [ ] Confirm current release behavior for the older iCab 6.0 sync note, Blisk cloud uploads and Ladybird’s alpha warning. Test only with synthetic content.
- [ ] Verify Helium’s stated 30-day maximum for crash reports and inspect the Developer Edition URL checkbox by build. Check actual diagnostic payloads and deletion periods in SeaMonkey, Min, Helium, Orion and Developer Edition. Distinguish optional crash reports from usage statistics.
- [ ] Compare DNS and geolocation settings by OS in Waterfox, Pale Moon and Basilisk. Verify optional Zen startup connections by release. Verify the age and scope of SigmaOS Airis terms before generalizing to other AI tools.

## Scope checks after the second privacy review

- [ ] Verify the password backend selected by each packaged Falkon release, including existing user settings. Check the GNOME Web suggestion setting in distribution defaults. Do not publish any user secrets.
- [ ] Reconcile the Lunascape iOS marketing text with its App Store location tracking disclosure. Establish which features, permissions, regions and app versions apply. Do not generalize to other platforms.
- [ ] Compare the [Firefox package findings](reports/firefox-evidence.json) with installed settings and Chrome builds. Refresh [OneCRL and both Firefox blocklists](reports/README.md#extension-revocation-and-blocking) on version changes. Repeat the [Chrome Safety Check observation](reports/chrome-safety-check.json) after background refresh and version changes. Verify a clean store-only Hunchly installation separately from the disabled externally added copy. No per-item verdict or scan time was shown. Test Hunchly native messaging only in an isolated environment without personal cases. Verify the Opera viewer separately and check network paths outside the reviewed Chrome and Firefox URL helper.
- [ ] Review the provider and retention terms of Camoucat Pro separately from the open-source engine. Verify Epic proxy logs. Compare the current Tsurugi image to its LAB documentation.
- [ ] Check CreepJS network retention separately from the displayed fingerprint. JA3 alone cannot attribute a connection to an individual. Confirm Blood Browser server logging outside model-assisted runs.

## IceCat package follow-up

- [ ] Defer checking the active IceCat directory to a disposable Fedora 44 environment. Compare fresh and existing profiles, custom paths, actual timestamp files and backup settings. Do not infer the home directory layout from the embedded identifier.
- [ ] Confirm effective settings with a clean Fedora 44 profile and compare distribution overrides. Check loaded add-on versions against bundled files. Verify update behavior and outbound requests separately.
- [ ] Match the pinned f44 packaging revision to the Koji build task and check package signatures against the distribution key before making an independent provenance claim.

## SRWare Iron Linux follow-up

- [ ] Check whether a new isolated profile imports the homepage template. Distinguish first run, later startup and pressing Home. Verify any HTTPS upgrade before reporting plaintext traffic.
- [ ] Verify signed release provenance, Linux update delivery and diagnostic destinations separately. Compare the package digest on each review because the vendor reuses the download URL.

## Browser Intelligence Database development plan

The milestones below are proposed work, starting from [v1.8.1](https://github.com/bormaxi8080/browsers-antidetect/tree/v1.8.1). Start with 1.9.0–1.12.0. Keep the guide, catalog and public data in English. Use GitHub Actions to build and verify static releases for GitHub Pages. Preserve the [existing compatibility commitments](SITE.md#compatibility-from-100) and [release policy](CONTRIBUTING.md#releases).

[Coverage targets](#coverage-targets) · [Bookmark decisions](#first-review-after-0120) · [Product evidence](#product-evidence) · [Artwork](#product-artwork) · [Maintenance](#maintenance-follow-up)

### 1.9.0 — Data Quality

**High priority.** Make missing evidence visible in search, comparisons and exports.

- [x] Define which fields apply to each resource type. Distinguish `Unknown`, `Not applicable` and `Not reviewed` while preserving the meaning of existing null values. Document the mapping in `DATA_DICTIONARY.md`.
- [x] Publish [field coverage by group](https://browsers.osintech.dev/#quality), show coverage on each card and export field states.
- [ ] Refine the group rules for individual specialties. Track evidence per field and detect losses on individual records even when group totals increase.
- [x] Keep platform, engine and runtime in the same edition for strict filtering. Test Firefox Focus with and without a platform filter.
- [x] Check Firefox Focus for Android, Arc for macOS and Opera GX desktop against publisher documentation. Record [MoreLogin host platforms](docs/antidetect/directory.md#morelogin-platform-scope) separately from selectable profile settings.
- [ ] Seek an edition-specific MoreLogin host and kernel compatibility table. Leave engine and runtime pairs unassigned until then. Defer installation and binary checks for desktop and mobile variants.
- [x] Let readers opt into separately labeled unconfirmed results. Keep strict matches as the default and preserve the option in shared links and filtered exports.
- [x] Publish **Data Quality & Freshness** with the latest editorial review, per-record dates, stale entries, field coverage and a changelog link.
- [ ] Add the last catalog change date, unavailable sources, per-record correction history and catalog growth. Preserve dated summaries beyond the lifetime of Actions artifacts.
- [x] [Triage all 45 flagged URLs](reports/2026-12-29/source-recheck.md) from the 430-URL baseline and retain a dated [coverage snapshot](reports/2026-12-29/quality.json). CI checks documented counts by group.
- [ ] Review the 29 redirect destinations, eight refusals and two rate-limited or deferred URLs before changing citations. Schedule an inventory-wide comparison separately.

The 29 December 2026 working catalog contains 201 resources, including 55 browsers, 34 automation entries, 12 extensions and 49 research tools. All 201 identify a publisher or project. Of 55 browsers, 44 have at least one platform variant. This measures presence only. See the [current group counts](https://browsers.osintech.dev/downloads/statistics.json).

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

**High priority.** Reconcile all 153 start.me bookmark occurrences. The [tracker](drafts/STATUS.md) starts with 111 published, 28 pending, one partial and 13 excluded.

- [ ] Work through the [original ID batches](#first-review-after-0120). Cover 360 Extreme Browser, AOL Desktop Gold, CCleaner Browser, Comodo IceDragon, browsers.fyi, Browsers.wiki and Wannabrowser. Keep historical and current editions separate.
- [ ] Review AIL Project, SpiderSuite, hrequests, Oxylabs, Scrapfly, Thordata, Web-Use, ZennoLab, HeroBaza, Melissa, Monstro and the remaining leads in the tracker. Resolve the [four extension identities](#web-intelligence) and the [B030 package question](#managed-profiles).
- [ ] Record a decision per occurrence. Published needs a cited guide link, merged needs a canonical ID, historical needs a dated record, excluded needs a reason and pending needs an open question. Keep partial coverage visible until the outstanding component is resolved. Preserve original IDs and validate totals without double counting.
- [x] Confirm [Arc desktop retirement](docs/browsers/graveyard.md) from the farewell notice.
- [ ] Investigate Bromite and verify the last Comodo IceDragon release beyond the dated announcement. Preserve announced dates and distinguish confirmed shutdowns from gaps in release history.

### 1.11.0 — Product Profiles

**High priority.** Use the evidence model from 1.9.0.

- [x] Add [individual documentation reviews](docs/antidetect/comparison.md) for Camoucat, Firefox Multi-Account Containers, Ghost Browser, MoreLogin and SessionBox. Identify the product type, data boundaries and recovery limitations.
- [ ] Defer controlled recovery checks for Camoucat interrupted writes, Firefox assignment deletion, Ghost Browser reset residue, MoreLogin upload interruption and SessionBox device revocation. Use synthetic profiles in an isolated environment.
- [ ] Show applicable tabs only. Use Overview, Technical, Privacy, Releases, Research and Sources. Include the developer, ownership, platforms, license, release information, official links, documentation, repository, last review and evidence coverage.
- [ ] Generate **Related Products** links by developer, parent company, engine, category, fork and successor. Explain each link and connect relevant research and documentation. Extend relationships as 1.13.0 adds verified entities.
- [ ] Refine Automation & AI into Browser Testing Frameworks, Browser Control Protocols, Headless Browsers, AI Browser Agents, Computer Use, MCP Integrations, Desktop Automation, Workflow Automation, CRM & Productivity Automation, and Research & Benchmarking. Preserve stable IDs, existing filters and specialties such as Linked Helper's LinkedIn automation.

### 1.12.0 — Permanent Links

**High priority.** Generate static pages from the same records as the catalog.

- [x] Publish static [resource pages](https://browsers.osintech.dev/resources/arc/) at `/resources/<id>/` with titles, descriptions, canonical URLs, Open Graph metadata, core facts, sources and [sitemap entries](https://browsers.osintech.dev/sitemap.xml). Retain `#resource/<id>` for interactive views.
- [ ] Evaluate compatibility aliases for singular `/resource/<id>/`. Verify per-product social images beyond the shared site preview and test Telegram and LinkedIn.
- [ ] Verify shared filters, comparison selections and back navigation across static and interactive pages. Check reload, stale data and invalid IDs under the deployed prefix.
- [ ] Add **What's New** from versioned data differences. Separate additions, edits, corrections, new publications and research, discontinuations and ownership changes. Link to the affected records and historical snapshots. Retain the project changelog.

### 1.13.0 — Browser Intelligence

**High priority.** Extend the [ecosystem](https://browsers.osintech.dev/#ecosystem) with dated relationships.

- [ ] Build **Browser DNA** with parent projects, upstream repositories, rendering and JavaScript engines, first releases, forks, developers, owners, engine transitions, end of support and successors. Distinguish forks, engine use, editions and corporate relationships.
- [ ] Add graph zoom, year filtering, historical views, accessible text equivalents and links to product pages.
- [ ] Build **Browser Ownership Intelligence** with company pages, developer, legal entity, parent, jurisdiction, founding year, acquisitions, related products, privacy policy, terms and dated sources. Preserve conflicting evidence and historical ownership.

### 1.14.0 — Release Tracker

**High priority.** Extend the [release directory](docs/browsers/releases.md) and source maintenance workflow.

- [ ] Cover Chrome, Chromium, Microsoft Edge, Firefox, Firefox ESR, Brave, Vivaldi, Opera, Tor Browser, Safari and WebKit. Track product, platform, channel, version, publication date, release URL and last source check.
- [ ] Automate only stable official feeds. Use manual review otherwise. Keep scheduled dates, shipped versions, staged rollouts and installed builds distinct. Retain last known data with a visible stale flag when a feed fails.
- [ ] Publish release history, a calendar, RSS, Atom, JSON and a comparison of source freshness.

### 1.15.0 — Research Library

**Medium priority.** Expand from eight papers toward 50–100 verified works.

- [ ] Cover browser fingerprinting, privacy, web tracking, measurement, TLS fingerprinting, architecture, web extraction, archiving, research ethics and reproducibility.
- [ ] Include DOI and other identifiers, authors, affiliations, year, venue, full text when available, datasets, code, methods, sampling frame, findings, limitations and disclosed conflicts. Link related versions under a shared citation key.
- [ ] Offer RIS alongside BibTeX. Validate identifiers, links, duplicates and both citation exports.

### 1.16.0 — Extensions Intelligence

**Medium priority.** Build on the store identity checks in 1.10.0.

- [ ] Classify extensions by Web Archiving, Metadata Inspection, Screenshot & Evidence Capture, Accessibility, Privacy Inspection, Developer Tools, Technology Identification and Document Analysis.
- [ ] Record Chrome Web Store and Firefox Add-ons identifiers, publisher, requested permissions, consent, manifest version, source availability, update history, third-party transfers, retention and dated store availability. Keep similarly named products separate until verified.

### 1.17.0 — Compare & Collections

**Medium priority.** Reuse stable links and field applicability rules.

- [ ] Keep the four-product limit. Add differences-only mode, hide empty rows, compare editions, cite individual cells and save multiple comparison sets. Provide Markdown, CSV and a print layout for PDF alongside existing exports.
- [ ] Give each editorial collection a permanent URL, description, selection criteria, update date and links to canonical cards.
- [ ] Launch Open Source Browsers, Privacy-Oriented Browsers, Browsers for Developers, Independent Browser Engines, Web Archiving Toolkit, Browser Research Toolkit, AI Browser Agents, Historical Browsers, Browser Diagnostics and Academic Research Resources.
- [ ] Add private collections, notes, saved filters and JSON import/export for favorites, collections and settings across devices. Validate imports, handle duplicate or retired IDs and keep private state out of shared URLs.
- [ ] Offer optional offline access without accounts or server-side storage. Show the cached version and test upgrades, cache clearing and recovery from stale records.

### 1.18.0 — Public Data API

**Medium priority.** Publish static JSON from the same reviewed sources as the site.

- [ ] Generate `/api/v1/` under the project prefix with `index.json`, `catalog.json`, `statistics.json`, `categories.json` and indexed directories for browsers, products, companies, engines, publications, releases and changes. Use canonical IDs for individual files such as `products/linked-helper.json`.
- [ ] Publish JSON Schema in `schemas/`, version the data contract, document compatibility and migrations, and test stable IDs, cross-references and consistency with the existing downloads.
- [ ] Provide developer documentation, request examples, checksums, historical snapshots and [reuse terms](RIGHTS.md). Keep draft records, private state and assets without redistribution permission out of exports.

### 1.19.0 — Privacy & Supply Chain

**Medium priority.** Link findings to specific editions and verified publishers.

- [ ] Track telemetry, crash reporting, account requirements, synchronization, search providers, retention, third-party processors, account deletion, portability and independent audits. Publish dated privacy policy changes and separate vendor statements from observations.
- [ ] Expand official security advisories, security update history, code signing, distribution channels, upstream dependencies, reproducible builds, response policies, public incidents and end-of-life notices. Cite affected revisions, evidence and official update guidance.

### 1.20.0 — Community

**Medium priority.** Make research and contributions reproducible.

- [ ] Add `docs/architecture.md`, `CITATION.cff`, `CONTRIBUTORS.md`, `SECURITY.md` and `EDITORIAL_POLICY.md`. Link the data dictionary and schemas from the contributor guide. Document selection criteria, corrections, conflicts of interest and private security reporting.
- [ ] Add GitHub Issue Forms for new products, product updates, broken links, discontinued browsers, research papers, incorrect information and product artwork. Request primary sources and rights information where appropriate.
- [ ] Enable GitHub Discussions for research and publish GitHub Releases with tested datasets, release notes, license notices and checksums.

### 2.0.0 — Browser Intelligence Database

**Strategic milestone.** Integrate the research database and updated interface. Reserve a major release for a documented breaking change to public paths, stable identifiers or data semantics. Continue compatible work in 1.x otherwise.

- [ ] Publish a migration guide, field and ID mappings, compatibility tests and historical snapshots before any breaking change.

### Coverage targets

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

- [x] Identify [14 guide references](docs/research/collections.md#bookmark-source-review) without creating unsupported catalog profiles. The tracker now has 111 direct, 14 referenced, 14 pending, one partial and 13 excluded.
- [ ] **Browser sources (6 pending).** Verify the distribution channel for [360 Extreme Browser](https://browser.360totalsecurity.com/) before inferring engine support. Check the original identity and scope of B012, B015, B027, B078 and B102. Keep B027 distinct from B028. Check whether IceDragon shipped after 65.0.2.15 before claiming a final release.
- [ ] **Extraction and services (4 pending).** Recover exact upstream identities for P004, P007, P012 and P013. Check maintenance for hrequests and retention terms for hosted APIs before product comparisons.
- [ ] **Extensions (4 pending).** Recover the original store IDs. Compare E007 with E010 before merging. [Ubikron Pro](https://chromewebstore.google.com/detail/ubikron-pro/edfkaefjonbohokoldemepfolefiplgd) and [Web Archive](https://chromewebstore.google.com/detail/web-archive/obffcbmimfeagglkonmdmnhcolhjcobf) are candidates for E009 and E011. Titles alone cannot confirm identity. E012 still needs the original publisher and listing.
- [ ] **Partial coverage.** Resolve the package provenance question for B030. The [CloakBrowser Manager review](docs/antidetect/products/cloakbrowser.md) covers the manager and storage boundary.
- [ ] Review [missing metadata](reports/0.12.0/missing-metadata.md) against named platform builds and repository revisions. Keep a null value where no defensible answer exists.

## Product evidence

- [ ] Test the [Browser Harness JS recovery claim](docs/automation/agent-review.md) on a synthetic page. Record the revision, model, retries and any human intervention.
- [ ] Review mobile editions separately where the publisher only documents desktop builds. Confirm the app, engine and profile storage for each affected build before adding missing facets.
- [ ] Check publisher and ownership changes against dated announcements. Preserve conflicting reports with their review dates.

## Manual accessibility review

- [ ] Review the catalog and guide with VoiceOver and NVDA. Check the comparison table on physical phones and document any differences from the automated tests.

## Product artwork

- [ ] Track explicit reuse terms for the Linked Helper compact site mark. The [artwork review](web/ASSETS.md#december-2026-icon-review) documents its identification-only use.

- [x] Review the [37 remaining topic entries](web/ASSETS.md#29-december-2026-follow-up). Identify HyperAgent, ROM and Public API Lists. Check the public release pages for Browserbase MCP, Selenium Wire and JA3.
- [ ] Track separate icon files for HyperAgent and ROM and explicit artwork terms for the Public API Lists avatar.
- [x] Separate 13 intentional reference symbols from 21 unresolved artwork requests. Validate one decision per topic in CI.
- [ ] Recheck [remaining topic symbols](reports/icon-coverage.md#records-using-symbols) when maintainers publish dedicated artwork. Prioritize Browser Harness and its JS edition, mini-browser, the Browserbase example, Playwright MCP and Computer Use, Puppeteer examples, Selenium Wire, vibetest-mcp, Beautiful Soup, Firecrawl Simple, Readability, ScrapeServ, WebMainBench, OpenWPM, JA3 and Browser Versions. Keep unrelated publisher, dependency and sponsor marks out of product cards.

- [x] Upgrade Arc, MoreLogin, lxml, Google Search and Chrome VersionHistory with [publisher artwork](web/ASSETS.md#small-image-review).
- [ ] Find larger originals for Bing, Marginalia, Mojeek, Tsurugi Linux and the Wayback Machine. Check for higher resolution replacement symbols for isbot, CreepJS and Resurrect Pages. The isbot banner includes animated HTML and cannot be embedded as a static logo. Prefer standalone artwork over wide wordmarks for Blacklight, CUAWright and Trafilatura when a publisher supplies it.
- [ ] Review the desktop Comet artwork and AmIUnique website symbol separately from the App Store and Mozilla Add-ons sources. Maintain their scope notes until the publisher confirms a shared identity.

- [ ] Check for SigmaOS artwork larger than the 36 px farewell favicon.
- [ ] Recheck the Cromite, Mullvad Browser and Iron distribution images against a named, signed upstream release. Record any edition-specific differences in [the registry](data/icons.yaml).

## Research queue

- [ ] Resolve pending bookmark identities in small batches. Preserve the original ID and attach a primary source, a dated review and a guide link before marking an entry published.
- [ ] Review partial matches by component. Record which question remains open when a source describes only a related product.
- [ ] For historical entries, capture a second source when the original publisher page disappears. Label archived copies with the snapshot date.

## Browser ecosystem

- [ ] Recheck the [Arc announcement](docs/browsers/graveyard.md) after 22 December 2026. Preserve the original announced date alongside any confirmed outcome.
- [ ] Extend the matrix with platform-specific evidence for remaining distributions. Collect a dated build record before assigning an engine to a mobile edition.
- [ ] Look for an explicit upstream maintenance statement for Bromite. Leave the reason for the gap unknown until documented.

## Managed profiles

- [ ] Document the distribution, revision and signing trail for a specific CloakBrowser package separately from Manager (B030).
- [ ] For each [product review](docs/antidetect/comparison.md), add dated legal entities, incident references, policy changes and independent findings when a source identifies the exact component and revision. Record unresolved conflicts.
- [ ] Use authorized synthetic workspaces to study offline revocation, recovery and cache deletion. Publish sanitized observations separately from vendor statements.

## Fingerprinting

- [x] Add a [synthetic sampling exercise](docs/fingerprinting/measurement.md) with missing outcomes and confidence intervals.

## Automation and extraction

- [ ] Compare the same malformed HTML fragment with named parser backends and document recovery differences. Keep the current single-article exercise deterministic.
- [ ] Resolve the current owner and publication status of Web-Use (B104) before linking its repository. Confirm where hosted processors retain source documents before publishing retention comparisons.

## Research library

- [ ] Verify missing identifiers and companion datasets against proceedings. Track preprints and extended versions under a single citation key.
- [ ] Expand historical coverage beyond the initial eight records. Record each study’s sampling frame and conflicts of interest where disclosed.

## Web intelligence

- [ ] Recover original listing IDs for E007, E009, E011 and E012. Check publisher, consent boundaries and output retention before merging any similarly named records.
- [ ] Add an openly licensed archive with a known missing resource. Test offline replay and record the difference between available and recovered content.

## Maintenance follow-up

- [ ] Review the [first network report](reports/0.12.0/broken-links.md) after the next weekly run. Check the nine restricted responses and seven rate-limited or skipped references manually using publisher sources. Keep the original status separate from later checks.
- [ ] Revisit the Chromium Blog redirect and Edge vertical tabs page. Prefer a stable publisher URL without marketing parameters. Keep persistent DOIs and moving release pointers intact.
- [ ] Add structured release sources beyond Chrome for Testing and Firefox when the publisher offers a stable feed. Preserve the difference between an announced release, staged rollout and a user’s installed build.
- [ ] Review the new report against the 0.12.0 baseline before committing any change in license, project ownership or archive status.

## Publication checklist

- [x] Provide accessible navigation, keyboard search, theme controls and links to historical snapshots.
- [x] Test platform and engine filters, comparisons, interactive diagrams and CSV export.
- [x] Restrict Pages to the tested build and add [public release verification](scripts/verify_pages.py).
- [x] Document compatibility for paths, catalog IDs, export fields and links to older versions.
