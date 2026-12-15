# From upstream code to an installed browser

A browser can arrive through a vendor installer, an OS update, a distribution repository or an application bundle. Follow a particular artifact across those boundaries.

| Checkpoint | Evidence to keep | What remains open |
| --- | --- | --- |
| Upstream | Release tag, revision, engine branch and date | Local patches and build configuration |
| Distributor | Package name, release channel, supported architectures and change log | Which artifact the user received |
| Delivery | Official source, signed metadata or installer signature, signer identity and verification result | The build's relationship to source |
| Local installation | OS build, app version, runtime version and observation time | Whether the relevant update was actually loaded by the running process |

## Three verification routes

- **Standalone download.** The [Tor Project's verification guide](https://support.torproject.org/tor-browser/getting-started/verifying-tor-browser/) pairs an archive with a signature and explains signer verification. Record the version and the verified identity. A checksum from the same download location alone cannot authenticate a publisher.
- **Distribution repository.** [Brave's Linux instructions](https://brave.com/linux/) identify package sources and key material. Record the repository and package revision. A distribution can apply patches on its own schedule.
- **Embedded runtime.** Microsoft's [WebView2 distribution models](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/evergreen-vs-fixed-version) separate managed updates from an app carrying a specific runtime. Identify the responsible updater first.

## Worked interpretation

A fictional desktop app has a valid package signature and a newly dated installer. Its runtime is unchanged. Report a verified package identity and the observed runtime version separately. To claim coverage of a security fix, also identify the affected component and a matching [advisory](security-advisories.md) or documented backport.

[Ownership map](ownership.md) · [Embedded browsers](embedded.md) · [Update review](update-maintenance.md)
