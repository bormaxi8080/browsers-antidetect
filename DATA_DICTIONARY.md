# Catalog field coverage

The [quality page](https://browsers.osintech.dev/#quality) measures field presence. It makes no assessment of safety, suitability, completeness of a vendor disclosure or accuracy of an individual claim. The date on a record is its editorial review date. A build or link check never refreshes it. Reviews become due after 180 days.

## Export contract

Schema 1 retains existing fields, nulls and CSV column order. The column `quality` is a JSON object in CSV and an object in JSON. Each key maps to one of four states. [Group totals](https://browsers.osintech.dev/downloads/quality.json) omit zero counts. Divide Documented by the sum of Documented, Unknown and Not reviewed. A zero denominator displays a dash.

- **Documented** means the field has a recorded value. Notes on engines can be historical. Editions count once regardless of how many platforms are documented.
- **Unknown** means a recorded review did not establish a value. This includes a missing license identifier with a license note or open follow-up and unresolved channels for The Hound.
- **Not reviewed** means the field is in scope and no value or explicit decision is recorded.
- **Not applicable** puts the field outside the current reporting scope. This does not claim a feature is absent.

## Evidence status

The additive `fieldStatus` object in catalog JSON and the appended JSON-valued CSV column classify the same eight fields. Keep `quality` for presence and API v1 compatibility. The classification is frozen at the release date in `audit.asOf`. The live reminder for reviews due today can differ.

- **Conflicting** requires an editorial entry in [field conflicts](data/field-conflicts.json) keyed by record ID and field, citing at least two distinct sources already attached to the record. These URLs appear in `conflictSources`. Do not infer disagreement from missing data.
- **Not applicable** follows the scope rules below.
- **Unknown** covers both inconclusive and unreviewed missing values. The original presence field distinguishes them.
- **Outdated** marks populated fields when the record review is at least 180 days old. It says nothing about product support.
- **Verified** means a populated field has an explicit source mapping in the current review window. For the primary URL this checks the recorded citation itself. It does not establish current reachability or independently validate a vendor claim.
- **Unverified** means a value is present without a dedicated field citation.

Rules apply in the order above. The [audit download](https://browsers.osintech.dev/downloads/quality.json) includes state totals, group and specialty counts and changes from the previous release. Compare documented fields by stable record ID. Added and removed records are separate from gained and lost fields. Value edits without a change in presence appear in the regular change log. In the catalog, selecting a field alone finds applicable records. Combining it with a status tests the same field, including explicit exclusions.

## Applicability

Recorded values always count. For missing values the following rules apply.

| Key | In scope |
| --- | --- |
| publisher, website | Every record. Website is the primary source, which can be documentation. |
| model | All groups except publications and the reference categories below. |
| engine, variants, storage | Browsers, managed profiles, cloud browsers, and automation entries classified as AI browser, headless runtime or shared browser. |
| channels | Browsers, managed profiles, cloud browsers, extensions, automation and scraping. Exclude retired or archived records and the reference categories below. |
| license | Records with a linked repository. The field concerns that repository alone. See repository scope and license notes before reuse. |

Reference categories are Protocol, Discovery directory, Example collection, Articles & practitioner guides, Release reference, Research directory and Engine documentation. The [implementation](scripts/quality.py) defines exact matches. Optional evidence beyond the group scope counts when present.

Use the Field coverage filter to find gaps. Complete means all applicable fields in this report have a value. It does not mean that every platform, dependency or version has been reviewed.

## Release comparisons and evidence

Version 1.9.0 omits missing release channels from the denominator for remote sessions, remote testing, hosted automation, hosted platforms, search result APIs, workflow orchestration and benchmarks. Missing engine notes are out of scope for session isolation and shared workspaces. Recorded values still count.

`fieldSources` maps individual JSON fields to cited links. Every row includes its primary URL. Additional field links in [the evidence registry](data/evidence.json) are selective. A source can support one platform or historical observation only. Consult the guide for scope.

[What’s new](https://browsers.osintech.dev/#changes) compares tagged catalog data by stable ID. `changes.json` lists additions, removals and the changed field names in each update. It excludes editorial page text and artwork. Dates refer to snapshots. A record can change without a new product release. The filtered JSON export limits change IDs to the selection and retains the overall release counts.

## In-App Browsers

The `in-app-browsers` group requires `details.hostApp`, `implementation`, platform variants and sources. The optional notes `userAgent`, `isolation`, `injection`, `externalBrowser`, `linkHistory`, `telemetry`, `miniApps` and `verifiedVersion` describe the scoped evidence. Omitted fields are unconfirmed. Review dates describe editorial checks. Only use a version when the browsing behavior was documented for that build. The download uses `icon.artwork: host` for host icons. Filter the interactive catalog with `hostApp`. The API includes these records in products and categories, outside the standalone browser index.

## Pricing and access

The [offer registry](data/access.json) feeds catalog JSON, the appended JSON-valued `access` CSV column, public product records and profile history. Each offer records edition, scope, source and review date. The optional `accountSource` cites a separate account policy. Dates refer to inspection of public terms. They do not change the product review date.

- `pricing` distinguishes Free software, Freemium tiers, Free trial, Intro credits, Paid and Unverified. A trial has a time limit. Intro credits have no assumed renewal.
- `billing` distinguishes No charge for the stated allowance, Subscription, Pay as you go and Unverified. A zero price applies only within the stated scope. Check overage rules separately.
- `amount` is a decimal string, including "0" for no charge. A missing price is null. Positive quotes include currency and unit. USD denotes US dollar rates, EUR denotes euros. Monthly equivalents paid annually retain the commitment in the unit.
- `account` and `card` are Required, Optional, Not required or null for insufficient evidence. Optional matches Not required. No payment requirement is inferred from the price.
- `deployment` is Local, Hosted, Self-hosted or Unverified for the selected offer. Product source model, repository license and hosting evidence remain separate fields. The pricing filters do not infer licensing.
