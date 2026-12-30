# Browser versions and release calendars

A calendar gives an expected date. Release notes document what shipped. A distribution dashboard may show several builds reaching different groups at the same time. To identify the software used in a particular test, record the version from that installation.

These links were reviewed on 15 December 2026. The live sources carry current version numbers.

## Chrome and Chromium

| Source | Use it for |
| --- | --- |
| [Chromium Dash · Releases](https://chromiumdash.appspot.com/releases) | Look up a Chrome milestone, channel and full build number. Check platform and distribution percentages when several builds appear together. |
| [Chromium Dash · Schedule](https://chromiumdash.appspot.com/schedule) | Find milestone dates and planned transitions between channels. |
| [Chrome Releases](https://chromereleases.googleblog.com/) | Confirm published updates by platform, including maintenance releases and rollout announcements. |
| [Chrome VersionHistory API](https://developer.chrome.com/docs/web-platform/versionhistory/reference) | Look up platform, channel, version and release history programmatically. A version can have multiple release records. |
| [Chrome for Testing availability](https://googlechromelabs.github.io/chrome-for-testing/) | Find matching test binaries for a specific platform. [Google’s explanation](https://developer.chrome.com/docs/automation-and-testing/chrome-for-testing) covers why these versioned binaries exist. |
| [Chrome for Testing data files](https://github.com/GoogleChromeLabs/chrome-for-testing) | Distinguish known-good builds, latest builds per milestone and versions with corresponding downloads. |

**Common mix-up.** A Chromium revision, a Chrome milestone and a full Chrome version serve different purposes. If a bug report includes only the first component of a version number, two machines on that milestone could still be running different patch releases.

## Firefox and Firefox ESR

| Source | Use it for |
| --- | --- |
| [Firefox release archive](https://www.firefox.com/en-US/releases/) | Read notes for individual desktop releases, point updates and Extended Support Release (ESR) builds. |
| [Firefox Release Calendar](https://whattrainisitnow.com/calendar/) | Compare Nightly and Beta start dates, release days and the corresponding ESR lines. |
| [Mozilla’s channel guide](https://firefox-admin-docs.mozilla.org/guides/firefox-channels/) | Decide whether a comparison concerns rapid release, ESR or a pre-release channel. |
| [Current versions by channel · JSON](https://product-details.mozilla.org/1.0/firefox_versions.json) | Check Mozilla’s machine-readable release, developer and ESR version fields. Preserve the field name and lookup date. |
| [Major release history · JSON](https://product-details.mozilla.org/1.0/firefox_history_major_releases.json) and [stability updates · JSON](https://product-details.mozilla.org/1.0/firefox_history_stability_releases.json) | Reconstruct when a main release or point update appeared. Use the notes for the actual change description. |
| [Firefox for Android](https://www.firefox.com/en-US/firefox/android/notes/) and [Firefox for iOS](https://www.firefox.com/en-US/firefox/ios/notes/) | Verify a mobile release using the correct platform’s notes. |

**Worked example.** Mozilla’s [Firefox 153.0 release notes](https://www.firefox.com/en-US/firefox/153.0/releasenotes/) give 21 July 2026 as its first offer to release-channel users. That date establishes the beginning of availability. It cannot tell you when a particular device updated or whether the device was on ESR.

## Other browsers and embedded components

| Product | Release sources | Keep distinct |
| --- | --- | --- |
| Safari | [Safari release notes](https://developer.apple.com/documentation/safari-release-notes) · [Safari Technology Preview](https://developer.apple.com/documentation/safari-technology-preview-release-notes) · [WebKit blog](https://webkit.org/blog/) | Shipped Safari, preview build, WebKit development and the OS release |
| Microsoft Edge | [Stable channel notes](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnote-stable-channel) · [Release schedule](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-release-schedule) | Published build versus target week, including Extended Stable |
| WebView2 | [SDK and runtime notes](https://learn.microsoft.com/en-us/microsoft-edge/webview2/release-notes/) | The SDK used to build the app and the runtime installed on a device |
| DuckDuckGo | [Apple app releases](https://github.com/duckduckgo/apple-browsers/releases) · [Android releases](https://github.com/duckduckgo/Android/releases) | App tag, distribution channel and system web component |
| Brave | [Release notes](https://brave.com/latest/) · [Version dashboard](https://versions.brave.com/) | Brave product version and Chromium baseline |
| Opera | [Desktop release blog](https://blogs.opera.com/desktop/) | Stable, beta and developer announcements |
| Vivaldi | [Desktop releases](https://vivaldi.com/blog/desktop/) · [Minor updates](https://vivaldi.com/blog/desktop/updates/) | Snapshots, feature releases and maintenance updates |
| Tor Browser | [Tor Project application releases](https://blog.torproject.org/category/applications/) | Tor Browser release, platform and the Firefox base named in the announcement |
| Zen | [Release notes](https://zen-browser.app/release-notes/) | Zen’s own release number and any upstream version it cites |
| Floorp | [Project releases](https://github.com/Floorp-Projects/Floorp/releases) | Distribution version, prerelease label and upstream engine revision |

## Cross-browser references and test frameworks

[Browser Release Calendar](https://browsercalendar.com/) and [Patrick Brosset’s Browser Versions](https://patrickbrosset.com/lab/browser-versions/) help compare timelines across products. Confirm any date used in a report against the publisher’s notes. [MDN browser compatibility data](https://github.com/mdn/browser-compat-data/tree/main/browsers) connects browser versions with feature support.

For automated tests, read [Playwright’s release notes](https://playwright.dev/docs/release-notes) or [Puppeteer’s supported browsers](https://pptr.dev/supported-browsers). A framework’s bundled revision can differ from a locally installed channel. Include the executable that actually ran.

## Minimum record for a reproducible result

| Field | What belongs here |
| --- | --- |
| Product | Browser or host app, edition, full version and channel |
| Environment | OS version, device category and any embedded runtime version |
| Test | Date, automation library and version if applicable, actual executable and test mode |
| Evidence | Local version observation, publisher’s release URL, date checked and any unknowns |

[Find a browser](directory.md) · [Read engine documentation](engine-documentation.md) · [Compare WebKit with Safari](../automation/webkit-and-safari.md)

## Product updates

[Browse product updates](https://browsers.osintech.dev/#ecosystem?view=releases&tab=events) or [download event data](https://browsers.osintech.dev/downloads/release-events.json). The December 30 review used [CrawlRoute](https://crawlroute.com/updates/) for discovery and checked 200 entries against 137 publisher pages. The tracker includes 164 events for 36 profiles. The [review queue](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/discovery/updates.md) explains the remaining 36.

- **Published** records the date on the official notice or release notes. A month stays a month when the publisher gives no day. Two Anchor posts and three Kernel entries use publisher metadata. Four selectolax releases use the first PyPI file upload, labeled separately.
- **Discovered** records when this project collected the lead. **Verified** records when an editor checked the publisher evidence. Verification covers the announcement, without testing the product or confirming rollout to individual accounts.
- **Archive addition** preserves the directory's backfill label. Its own check date appears on the directory link. Neither date establishes when a feature became available.

Use the change filter to find security notices or API changes. Choose **With version number** to find numbered releases across all change types. A retirement can affect one capability. For example, [curl](https://curl.se/changes.html) removed support for SMB while continuing to ship the tool. The [Playwright release log](https://github.com/microsoft/playwright/releases) includes multiple versions on one page. Follow the release evidence link for the specific tag.

Browser channel feeds below retain their original update schedule. Product updates are a manually reviewed snapshot, separate from the browser RSS and Atom feeds.

## Reading the automated tracker

[Release tracker](https://browsers.osintech.dev/#ecosystem?view=releases) links observations to Browser DNA through catalog product IDs. Use the tracker link on a DNA page to isolate that product.

- Chrome desktop and Android rows show one recent active segment per platform. A rollout fraction applies to that segment only.
- [Opera Desktop](https://blogs.opera.com/desktop/feed/) rows require an explicit four-part stable or developer update title. [Vivaldi Desktop](https://vivaldi.com/blog/desktop/feed/) snapshots use the short build number in the headline. Major announcements and stable Vivaldi posts can omit full versions. Check those manually.
- [Iceraven](https://github.com/fork-maintainers/iceraven-browser/releases.atom) and [Lightning](https://github.com/anthonycr/Lightning-Browser/releases.atom) use the first matching numeric release tag in publisher feed order. The Atom entry update time can change after publication. A source tag can exist without an APK.
- A stale result preserves the last known version and check date. A recent check can still return an old release.

### Additional channel boundaries

- [Chromium snapshots](https://www.chromium.org/getting-involved/download-chromium/) report a LAST_CHANGE revision per build platform. Do not compare these numbers with Chrome milestones.
- [Safari](https://developer.apple.com/documentation/safari-release-notes) requires a dated release note. The tracker skips beta entries. [Technology Preview](https://developer.apple.com/documentation/safari-technology-preview-release-notes) has its own release counter.
- [WebKitGTK](https://webkitgtk.org/atom.xml) publishes releases for the GTK port. Its version does not identify the WebKit build in Safari.
- Vivaldi Stable uses the [macOS appcast](https://update.vivaldi.com/update/1.0/mac/appcast.xml) and the vivaldi-stable package in the [amd64](https://repo.vivaldi.com/stable/deb/dists/stable/main/binary-amd64/Packages) and [arm64](https://repo.vivaldi.com/stable/deb/dists/stable/main/binary-arm64/Packages) indexes. Both indexes also carry Snapshot packages.

## Release Tracker 2.0

Choose a product, channel and platform in [Browser channels](https://browsers.osintech.dev/#ecosystem?view=releases). For example, compare [Edge Dev on Linux x64](https://browsers.osintech.dev/#ecosystem?view=releases&browser=microsoft-edge&channel=Dev&platform=Linux+x64) with the Windows ARM64 feed. The [Edge Enterprise API](https://edgeupdates.microsoft.com/api/products?view=enterprise) identifies separate Windows x64, Windows ARM64, macOS universal and Linux x64 releases. The latest publication time is evaluated independently for Stable, Beta and Dev on each platform.

The [Chrome VersionHistory API](https://developer.chrome.com/docs/web-platform/versionhistory/reference) supplies Windows x64 Beta, Dev and Canary in addition to Stable. Chrome for Testing has separate artifacts. Mozilla Release, ESR, Beta, Developer Edition and Nightly describe Firefox channels. Where a feed does not specify an operating system, the filter names its scope.

[Calendar](https://browsers.osintech.dev/#ecosystem?view=releases&tab=calendar) shows dated channel publications alongside reviewed product updates. Select a day for its agenda. [Download ICS](https://browsers.osintech.dev/downloads/releases.ics) includes the full collection regardless of filters. An entry is an all-day publication record. This is a retrospective calendar. It excludes future plans, month-only evidence, observation dates, article modifications and rollout start times. Check the publisher before drawing conclusions about installed versions.

Observation history combines retained versions and dated snapshots. Multiple versions on one UTC day may lack an exact order. A missing or old observation alone gives no maintenance verdict.
