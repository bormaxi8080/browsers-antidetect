# Source maintenance

Use the [workflow history](https://github.com/bormaxi8080/browsers-antidetect/actions/workflows/maintenance.yml) for current results. Each run uploads a Markdown bundle named **source-review** followed by the run ID and attempt. The bundle has a 14-day retention setting. The job has read-only repository access. It cannot update editorial dates or deploy a site.

See [discovery review](../scripts/discovery/README.md#scheduled-review) for daily update checks, weekly sitemap comparisons and monthly detail refreshes. These produce separate JSON reports.

## 29 December 2026

The [coverage snapshot](2026-12-29/quality.json) records eight fields across 201 resources. The catalog grew from 182 resources in v1.8.1 to 201 at this checkpoint. The [source recheck](2026-12-29/source-recheck.md) revisits the 45 flagged URLs. Its results describe network responses only. See the [destination review](2026-12-29/destinations.md) for a separate follow-up.

CI checks that documented field counts in each group stay at or above this snapshot. If a correction reduces coverage, retain the original snapshot, explain the change and review a newer baseline before changing the test.

## Catalog artwork

The [icon coverage report](icon-coverage.md) lists every record using a topic symbol and category counts. Run `python -m scripts.icons --write` after changing the registry, catalog or version. CI verifies this report against the build.

## Release baseline

The following files preserve the offline state of the catalog for version 0.12.0. The dated snapshot stays in Git when the live workflow artifact expires.

| Report | What to look for |
| --- | --- |
| [Research coverage](0.12.0/research-coverage.md) | Counts of catalog resources and direct links to original bookmark occurrences |
| [Missing metadata](0.12.0/missing-metadata.md) | Repository license questions and browser editions needing platform-specific evidence |
| [Archived projects](0.12.0/archived-projects.md) | Projects already recorded as archived during editorial review |
| [Outdated sources](0.12.0/outdated-sources.md) | Entries that have reached the 180-day review interval |

### First network review

The [initial run](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/49614104241) checked [commit b5f0491](https://github.com/bormaxi8080/browsers-antidetect/commit/b5f0491b0d8e95aea5357bea50ad7bd80c982b82) during preparation of 0.12.0. Its six online reports retain the previous published version printed by the runner. The results describe that commit, before follow-up edits.

- [External links](0.12.0/broken-links.md) covered 430 distinct URLs. Of the 45 flagged entries, 29 redirected, nine returned 403 and one returned 429. The checker then skipped six more links on the rate-limited host. None returned 404 or 410. DOI redirects are expected for persistent identifiers.
- [Repository checks](0.12.0/repository-status.md) obtained 78 metadata records. The [name](0.12.0/renamed-projects.md), [archive](0.12.0/archive-changes.md) and [license](0.12.0/license-changes.md) comparisons found no changes.
- [Release feeds](0.12.0/browser-releases.md) record three channel values at that point in time. Use live sources for a new report.

**Follow-up.** Twenty source addresses were updated after reviewing the destinations, including the Firefox source manuals, Chrome for Testing, Orion and the Web Platform Tests dashboard. Keep the five DOI links and two Firefox mobile release pointers stable. The latter intentionally resolve to current versions. The Chromium blog and Edge product page remain under review. Requests to the RFC Editor now have a longer pause between checks. The reports above preserve the original responses.

## Schedule and scope

| Trigger | Checks |
| --- | --- |
| Pull request or push to main | Catalog schema, duplicate identifiers and sources, README and navigation, generated files, tests, offline reports and a strict local build |
| Monday at 04:17 UTC | Offline reports, GitHub metadata and release feeds |
| First day of the month at 05:37 UTC | Offline reports, GitHub metadata and cited external URLs |
| Manual dispatch or change to the maintenance workflow on main | Full weekly review |

See the [guide checks](../.github/workflows/guide.yml) and [source maintenance](../.github/workflows/maintenance.yml) definitions. Scheduling uses [GitHub Actions](https://docs.github.com/en/actions/reference/workflows/events-that-trigger-workflows#schedule). Actual start times may vary.

## Interpret a run

| Report | Decision |
| --- | --- |
| `broken-links.md` | Review possible removals, redirects and inconclusive responses separately. Confirm a suspected removal in a browser. |
| `repository-status.md` | Resolve inaccessible or skipped repositories before interpreting an empty change report. |
| `renamed-projects.md` | Verify the new owner and upstream history. Preserve the old name, original inventory ID and stable catalog ID. |
| `archive-changes.md` | Compare GitHub's archive flag with the editorial status. A quiet release feed alone cannot establish archival. |
| `license-changes.md` | Confirm the relevant license files at a named revision. GitHub's reported identifier may be missing or apply to one component. |
| `browser-releases.md` | Verify [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/last-known-good-versions.json) and [Firefox release and ESR](https://product-details.mozilla.org/1.0/firefox_versions.json) records. Check other products against the [release directory](../docs/browsers/releases.md). |

The network check considers explicit HTTPS Markdown links in the guide and repository indexes. It skips the dated research drafts. It removes fragments, groups requests by hostname and sends an unauthenticated HEAD request to each distinct public destination. It leaves redirects for human review. The checker skips private addresses, credentials, query strings and custom ports. A 403, timeout or unsupported method leaves availability unresolved. A 200 still needs a human reading of the claim.

Repository queries use [GitHub repository metadata](https://docs.github.com/en/rest/repos/repos#get-a-repository). Only the GitHub API receives the optional token. The checker stops further repository requests after a 403 or 429. See [rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api).

## Run locally

Install the [documentation dependencies](../README.md#read-locally) and run these commands from the repository root.

```sh
.venv/bin/python scripts/catalog.py
.venv/bin/python -m unittest discover -s tests
.venv/bin/python -m scripts.maintenance
```

The last command writes four offline reports under `reports/generated/`. To request network access explicitly, use `--mode weekly` or `--mode monthly`. Use a separate output directory such as `--out reports/generated/weekly` for each set. The catalog can exceed the unauthenticated GitHub API quota. Use the scheduled workflow for a full run.

A green check confirms the job completed. Open the reports to see findings. Preserve contradictory observations, fix verified errors at the source and regenerate affected references using the [catalog instructions](../data/README.md). Add unresolved work to [TODO](../TODO.md).

## Linux package evidence

[Package evidence](package-evidence.json) records static observations from public downloads. The hashes identify the reviewed bytes. They do not authenticate the publisher. No binaries or profiles are stored in this repository.

To reproduce an observation, compare the download SHA-256 first. Read the indicated file from the archive without installing or executing the package. A different digest requires a new review.

For Fedora IceCat, open the RPM and then the **browser** omni.ja archive with a Mozilla-compatible ZIP reader. The exclamation mark separates the two paths. Compare the file hash before reading defaults. Record the last literal assignment per selected preference in defaults/preferences/icecat.js. This matters because the file sets extensions.update.enabled twice. These values do not include preferences from other layers or the user profile.

For the IceCat storage check, use `usr/lib64/icecat/omni.ja` one level above the browser archive. Compare SHA-256 values under `profile_storage` against uncompressed files relative to the recorded directory. In `modules/ProfileAge.sys.mjs` follow the default `PathUtils.profileDir` and the `writeTimes` method. In `modules/PlacesBackups.sys.mjs` check `getBackupFolder`, `profileRelativeFolderPath` and the zero-backup branch in `create`. Compare the exact profile identifier in `icecat-bin` with `application.ini` and read that file’s opening comment. The active profile path requires a separate runtime observation.

For Iron, check the version and architecture in the Debian control archive. Read the JSON template in the data archive and compare the selected fields. The vendor URL can serve a different build later. A homepage field alone does not establish an automatic request.

## Firefox extension packages

[Firefox evidence](firefox-evidence.json) identifies the Firefox packages reviewed without installation. Compare the SHA-256 of the XPI with the file hash in Mozilla Add-ons metadata. Inspect the named ZIP entries without executing code. Check the manifest version and Gecko identifier against the record. File dates come from the Mozilla API. The subsequent [signature audit](#signature-audit) checks both signature formats. Existing settings, network traffic and other browsers require separate checks.

## Chrome and Firefox comparison

[Paired package evidence](extension-comparison.json) contains the requested IDs, store URLs, manifest fields, package SHA-256 values and hashes of the specific files read. Five pairs were retrieved on 27 December 2026. Chrome's update service received a Chrome 145 compatibility request for CRX3. Results are snapshots of those responses and may differ by client version, region or rollout.

To repeat the review, fetch the matching item through each official distribution channel. Compare the archive digest before inspecting the named ZIP members. Check the extension ID inside the CRX3 signed header against the Chrome listing. For Firefox compare the XPI digest with the version-specific Mozilla metadata. A new digest requires a fresh comparison. See the [signature audit](#signature-audit) for the follow-up checks.

Manifest V2 includes host patterns in permissions. Manifest V3 can list them separately. Optional permissions require a separate grant. A declaration by itself cannot show whether a request happened, what a user allowed or how a recipient retained data.

The single_platform section records Hunchly for Chrome and Chameleon for Firefox separately. Neither is evidence of a corresponding build on the other browser. The LocalCDN Chrome listing labels itself unofficial. No Chrome package was returned for that listing or for the historical ClearURLs ID in the requests we made.

## Signature audit

The [27 December 2026 results](extension-signatures.json) cover six CRX3 and nine XPI archives. Verification is limited to the exact digests recorded above. It does not establish publisher reputation, runtime behavior or revocation status.

The [offline verifier](verify_extensions.py) checks the extension ID and the two signing roles against [Chromium’s production publisher key](https://github.com/chromium/chromium/blob/main/components/crx_file/crx_verifier.cc). For Firefox it checks CMS and COSE, both certificate paths, the add-on IDs and SHA-256 coverage of the archive entries. It follows [Mozilla’s COSE serialization](https://github.com/mozilla-firefox/firefox/blob/main/third_party/rust/cose/src/util.rs). These are OpenSSL path checks with a pinned root, not a full simulation of Firefox installation policy.

Wayback Machine 3.2 has an expired intermediate in its embedded chain. Both verification paths passed using 1 June 2024 as a historical validation date. This does not prove when signing occurred. All other embedded paths passed on the review date. The verifier then validates both Wayback leaf certificates on the current clock using [Mozilla’s replacement](https://github.com/mozilla-firefox/firefox/blob/main/security/manager/ssl/addons-public-intermediate.pem). Both passed. The reported cms and cose statuses refer to the embedded paths only.

To reproduce, place the matching archives in a separate folder. Obtain [addons-public.pem](https://github.com/mozilla-firefox/firefox/blob/main/security/manager/ssl/addons-public.pem) and verify its fingerprint against the results. With OpenSSL 4.1.1, Python 3.12, cryptography 51.0.1 and cbor2 6.3.0, run:

    python reports/verify_extensions.py ARCHIVE_DIRECTORY addons-public.pem addons-public-intermediate.pem

The script requires all 15 matching files. Certificate validity depends on the current clock. Unexpected failures stop verification.

## Network checks

[First-run observations and user actions](extension-network.md) compare fresh profiles against blank controls. The tests recorded attempted hosts at a rejecting proxy without collecting encrypted payloads.

## Extension revocation and blocking

The [27 December 2026 snapshot](extension-status.json) records three independent checks. An absent match is limited to the downloaded lists. No result is a guarantee of safety.

1. **Firefox certificates.** The [Firefox trust domain](https://github.com/mozilla-firefox/firefox/blob/main/security/manager/ssl/AppTrustDomain.cpp#L206-L257) checks explicit distrust. None of the nine XPI archives provided OCSP or CRL distribution URLs on the inspected CMS or COSE signer and intermediate certificates. We compared issuer DER and serial, plus subject DER and SHA-256 of the public key information, with all 947 [OneCRL records](https://firefox.settings.services.mozilla.com/v1/buckets/security-state/collections/onecrl/records), including disabled records. No match for the archived chains, Mozilla root or two published intermediates. The snapshot includes certificate fingerprints. A renewed intermediate and an expired one have separate fingerprints.
2. **Firefox versions.** We checked exact ID:version strings against both [Mozilla blocklist filters and updates](https://firefox.settings.services.mozilla.com/v1/buckets/blocklists/collections/addons-bloomfilters/records). Verify each attachment against its SHA-256, then use [Mozilla rust_cascade](https://github.com/mozilla/rust-cascade) 1.5.0 with the UTF-8 key and no trailing newline. Check all 56 incremental records for blocked, softblocked and unblocked entries. Neither base filter nor the incremental records matched any reviewed version. The [browser logic](https://github.com/mozilla-firefox/firefox/blob/main/toolkit/mozapps/extensions/Blocklist.sys.mjs#L1271-L1369) also considers signing dates and update order. This was an offline comparison of HTTPS snapshots. We did not reproduce the browser’s Remote Settings signature validation.
3. **Chrome.** CRX3 proofs use [public keys](https://github.com/chromium/chromium/blob/main/components/crx_file/crx_verifier.cc), so X.509 issuer and serial checks do not apply. On a Chrome 160.0.8195.19 compatibility request, Google returned all six packages with the same SHA-256 as the original evidence. See the separate [Chrome Safety Check observation](#chrome-safety-check). Unpacked runtime IDs cannot stand in for store IDs.

## Chrome Safety Check

[Observed extension states](chrome-safety-check.json) record what Chrome 159.0.8154.113 displayed on 27 December 2026 in a separate signed-out macOS profile with standard Safe Browsing. Compare the ID in each extension details URL, version, source and enabled state with the package records. Review both chrome://extensions and chrome://settings/safetyCheck after installation and again after reloading.

Five entries were enabled from the Chrome Web Store. Hunchly was already present, disabled and attributed to external software. It was left disabled. No extension-specific Safety Check warning was visible for the six IDs. The dashboard displayed no current recommendations. [Google describes](https://developer.chrome.com/blog/extension-safety-hub) warnings for unpublished items, policy removals and malware. A new profile may not have completed background checks. No scan timestamp or individual pass verdict was shown. This observation cannot establish ongoing safety or the behavior of an enabled Hunchly installation.

## Tampermonkey daily timer

The [Firefox timer replay](extension-network.md#firefox-daily-timer) was tested with the exact reviewed XPI, Node 22.22.3 and Python 3. It runs separately from CI because the repository does not distribute the package. The [test](check-tampermonkey.cjs) rejects other builds.

## Tampermonkey in Chrome

The [options page test](check-chrome.cjs) runs outside CI with a locally supplied, pinned CRX. See the [setup and interpretation](extension-network.md#chrome-options-timer) before comparing results.

## Madify on Windows

The [1.2.3 audit](madify.md) separates Windows signatures, GitHub build provenance, startup and ten-minute network observations, [Ember storage tests](madify.md#ember-tabs-and-private-windows) and an offline replay of Drive sync. See also the [forced stops and profile scans](madify.md#crash-recovery-and-profile-residue), [Ember overlap controls](madify.md#storage-isolation-across-tabs) and [measurements](madify-residue.json). The Windows job requires a disposable hosted runner. The sync and [translation replays](madify.md#translation-request-contents) accept only the pinned portable archive.
