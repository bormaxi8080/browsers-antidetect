# Which component owns the profile?

A product sold as an antidetect browser may include a browser distribution, a profile manager, cloud services and a separate integration library. Evaluate each component against the question it can answer.

```text
Team member → profile manager → browser build → website
                     ↕                 ↕
              optional sync      local site state
                     ↕
              team workspace
```

This is a conceptual model. Vendors can combine components or omit them. An application may run locally while storing a copy of its profile remotely.

| Component | Question for a reviewer | Evidence to look for |
| --- | --- | --- |
| Browser distribution | Which upstream project and release does this build incorporate? | Build metadata, release notes and an update record |
| Profile manager | What persists after normal closure and after a crash? | Product documentation and a harmless test preference |
| Synchronization service | Which categories are synchronized and where are copies retained? | Storage documentation, selected options and retention terms |
| Team workspace | Who may view, change, transfer or revoke access? | Role definitions and a test using synthetic records |
| SDK or automation interface | Which component does a library operate? | The SDK version and its documented scope |

## Compare three architectures

- [CloakBrowser Manager](https://cloakbrowser.dev/manager/) describes a self-hosted manager and an underlying browser build. Track their versions independently. A manager update need not identify a new engine revision.
- [AliasMode’s privacy notice](https://aliasmode.com/privacy/) distinguishes Local mode from Cloud and describes local caching. A cloud policy leaves questions about copies on previously authorized devices.
- [Kameleo’s teamwork documentation](https://developer.kameleo.io/concepts/teamwork/) describes local and cloud profiles. Review the selected mode and user role before attributing a behavior to the product as a whole.

The [GoLogin SDK](https://github.com/gologinapp/gologin) illustrates a fourth source type. Its documentation can explain the interface, while the [synchronization guide](https://support.gologin.com/en/articles/14404855-profile-synchronization) covers stored state.

## A useful negative result

If a second profile cannot read a synthetic preference, the test supports a narrow statement about that preference, version and configuration. It leaves the server’s retained copies, cross-device access and the [linkability of observations](../fingerprinting/reading-a-study.md) unresolved. A model that records each question independently makes those gaps visible.

*Publisher documentation reviewed 15 December 2026. No independent product audit.* [Product directory](directory.md) · [Local state](../browsers/profile-storage.md) · [Four storage policies](profile-boundaries.md)
