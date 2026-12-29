# Choosing a browser extension for research

Start with the artifact you need. Finding an old copy of a page, preserving a page you visited and examining an extension package are different tasks. Each requires a different review of permissions.

## Five examples from the source inventory

| Tool | Purpose | What to verify before use |
| --- | --- | --- |
| [Chrome extension source viewer](https://chromewebstore.google.com/detail/chrome-extension-source-v/jifpbeccnghkjeaalbbjmodiffmgedin) · [project](https://github.com/Rob--W/crxviewer) | Inspect a published extension package and its declared permissions. | Match the package ID and version to the store listing. Source inspection alone cannot establish runtime behavior. |
| [Hunchly](https://hunch.ly/) | Organize and preserve web research as you browse. | Which pages and account-specific details can be captured, where they are stored and how exports are reviewed. |
| [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer) | Record items encountered during a supported browsing session for research. | Define the sample and obtain appropriate authorization. Exclude unnecessary personal data. |
| [Wayback Machine](https://chromewebstore.google.com/detail/wayback-machine/fpnmgdkabkmnadcjpehmlllkndpkmiak) | Find historical captures or request a save through the Internet Archive. | Looking up a record and submitting a new URL have different privacy consequences. |
| [Resurrect Pages](https://addons.mozilla.org/en-US/firefox/addon/resurrect-pages/) | Discover alternate copies of unavailable pages. | Confirm the current add-on version, the specific archive used, original URL and capture date. |

The names “Internet Archive” and “Wayback Machine” appear as separate entries in the draft. A shared brand does not establish identical software. Check publisher, identifier and platform before merging their records.

## A review before installation

1. **Identity.** Record the store URL, publisher, ID, version, update date and any official source link.
2. **Access.** Separate site access from API permissions and optional permissions. Compare [Chrome’s permission model](https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions) with [Firefox’s permission messages](https://support.mozilla.org/en-US/kb/permission-request-messages-firefox-extensions).
3. **Data handling.** Find out what is sent to an external service, whether a URL is published, who sees the output and how it can be deleted.
4. **Scope.** Prefer a dedicated test profile and the smallest necessary access. Keep ordinary accounts and confidential pages out of a capture trial.
5. **Export.** Inspect the saved artifact separately. Check whether it contains more data than the visible tab.

## A low-risk acceptance test

For a local capture tool that supports the example, use only the [synthetic article](../examples/article.html). Compare its visible date with the machine-readable value in the saved source. Then use the [two-list exercise](../research/dashboard-coverage.md) to distinguish a screenshot, a list of destinations and a complete export of occurrences.

For a lookup-only tool, document how it identifies an existing archive entry. Avoid submitting private URLs, internal addresses or session-bearing links. If an extension cannot handle a local fixture, record that limitation.

*Listings reviewed 15 December 2026. No extensions were installed or audited.* [Verify a capture](../preservation/verify-a-capture.md) · [Collection tools](../extraction/ecosystem.md)

[Match an extension to a historical listing](extension-review.md)

## Read the host icons

[Chrome](https://browsers.osintech.dev/#catalog?host=Chrome) and [Firefox](https://browsers.osintech.dev/#catalog?host=Firefox) icons identify extension hosts documented in a store, package review or upstream instructions. Check the linked store for current availability. A shared engine does not establish support for another browser. [Hunchly installers](https://support.hunch.ly/article/131-alternate-links-to-hunchly-installers) describe a desktop companion. Its extension has separate browser requirements.
