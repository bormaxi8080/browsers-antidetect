# TODO

Use the [roadmap](ROADMAP.md) for released work. Keep the [dated drafts](drafts/README.md) intact. The generated [bookmark tracker](drafts/STATUS.md) lists each open source with its review question.

## First review after 0.12.0

The release [coverage report](reports/0.12.0/research-coverage.md) records 28 pending occurrences and one partial review. The [live tracker](drafts/STATUS.md) is authoritative for later decisions.

- [ ] **Browser sources (12 pending).** Confirm editions and maintenance for B001, B008, B029 and B032. Verify the source type or ownership of B012, B015, B017, B025, B027, B078, B102 and B104. Keep B027 distinct from B028 unless upstream evidence connects them.
- [ ] **Extraction and services (12 pending).** Identify the publisher, purpose and output of P001, P004, P007, P008, P012, P013 and P027. Separate service terms, data handling and discovery lists for P016, P020, P024, P028 and P033.
- [ ] **Extensions (4 pending).** Recover the exact store records as described in the web intelligence queue below.
- [ ] **Partial coverage.** Resolve the package provenance question for B030. The [CloakBrowser Manager review](docs/antidetect/products/cloakbrowser.md) covers the manager and storage boundary.
- [ ] Review [missing metadata](reports/0.12.0/missing-metadata.md) against named platform builds and repository revisions. Keep a null value where no defensible answer exists.

## Product evidence

- [ ] Test the [Browser Harness JS recovery claim](docs/automation/agent-review.md) on a synthetic page. Record the revision, model, retries and any human intervention.
- [ ] Review mobile editions separately where the publisher only documents desktop builds. Confirm the app, engine and profile storage for each affected build before adding missing facets.
- [ ] Check publisher and ownership changes against dated announcements. Preserve conflicting reports with their review dates.

## Manual accessibility review

- [ ] Review the catalog and guide with VoiceOver and NVDA. Check the comparison table on physical phones and document any differences from the automated tests.

## Product artwork

- [ ] Confirm permission to redistribute the Linked Helper logo before replacing the network symbol.

- [ ] Check archived releases for standalone artwork for Selenium Wire, the Browserbase example and JA3. Keep their topic symbols while the historical record is uncertain.
- [ ] Check Browser Harness, Browser Harness JS, HyperAgent, Firecrawl Simple, Beautiful Soup and OpenWPM for project-specific marks. Avoid assigning a dependency’s logo or a README banner to the tool.

- [ ] Check for higher resolution replacement symbols for isbot, lxml, CreepJS and Resurrect Pages. Prefer standalone artwork over wide wordmarks for Blacklight, CUAWright and Trafilatura when a publisher supplies it.
- [ ] Review the desktop Comet artwork and AmIUnique website symbol separately from the App Store and Mozilla Add-ons sources. Maintain their scope notes until the publisher confirms a shared identity.

- [ ] Verify a larger standalone MoreLogin symbol and higher resolution Arc and SigmaOS artwork against publisher materials. Preserve the historical Arc identity separately from Dia.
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
