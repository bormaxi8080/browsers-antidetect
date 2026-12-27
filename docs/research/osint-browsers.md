# Choosing a browser for OSINT

Start with the question and the sensitivity of the material. A browser, a search provider and an operating system affect different parts of the evidence.

| Goal | Starting point | Limitation to record |
| --- | --- | --- |
| Reproduce a public page | [Firefox profiles](https://support.mozilla.org/en-US/kb/profile-manager-create-remove-switch-firefox-profiles) | Separate local state still shares a network connection. |
| Compare content blocking | [Brave Shields](https://brave.com/shields/) | Check for missing scripts and embeds. |
| Reduce browser differences | [Mullvad Browser](https://mullvad.net/en/browser/hard-facts) | Browser settings alone do not route traffic through a VPN. |
| Understand network effects | [Tor Browser](https://www.torproject.org/download/) | Region and site availability may change. |
| Review a managed environment | [The Hound](../browsers/products/the-hound.md) | Restricted distribution and preconfigured services require separate review. |

[Tsurugi Linux](https://tsurugi-linux.org/tsurugi_linux.php) is a Linux environment. Its [OSINT desktop features](https://tsurugi-linux.org/documentation_tsurugi_linux_special_features.php) organize tools. A menu change alone provides no isolation guarantee. The [Truth Hounds OSINT Tools Guide](https://truth-hounds.org/osint-tools/) is a separate Ukrainian-language reference.

**Yandex Browser is unsafe for sensitive research under our editorial policy.** Read the [Android findings, reported cessation and scope](privacy-advisories.md#yandex-browser) before comparing products.

## Discovery and capture

[Compare search indexes](search-engines-and-indexes.md). For each public source record the URL, UTC time, browser build, locale, extensions and visible limitations. Preserve a permitted snapshot and checksum alongside your notes. Minimize personal data and respect consent, access restrictions and retention rules.

## Review extensions individually

These Firefox listings identify individual products. Inclusion here does not establish that a particular browser ships them. Check site permissions, maintainer and updates before use.

- [Tampermonkey](https://addons.mozilla.org/en-US/firefox/addon/tampermonkey/) — Manages user scripts. Record script provenance and update sources separately.
- [IP Address and Domain Information](https://addons.mozilla.org/en-US/firefox/addon/ip-address-and-domain-info/) — Displays DNSlytics domain and IP metadata. Check which hosts are shared with the provider.
- [NoScript](https://addons.mozilla.org/en-US/firefox/addon/noscript/) — Controls active content. Blocking scripts can remove evidence from the rendered page.
- [Chameleon](https://addons.mozilla.org/en-US/firefox/addon/chameleon-ext/) — Changes browser attributes. A modified session can affect reproducibility.
- [LocalCDN](https://addons.mozilla.org/en-US/firefox/addon/localcdn-fork-of-decentraleyes/) — Serves local copies of common web libraries. Check for differences from the published page.
- [ClearURLs](https://addons.mozilla.org/en-US/firefox/addon/clearurls/) — Removes tracking parameters. Retain the original citation before rewriting a URL.

## Further reading

AirCorridor, [Choosing the Right Browser for Your Investigations](https://hackers-arise.com/open-source-intelligence-osint-choosing-the-right-browser-for-your-investigations/) (Hackers Arise). Treat this practitioner account as a starting point for comparison. Check vendor documentation for current capabilities and use the [research methodology](methodology.md) for measurements.
