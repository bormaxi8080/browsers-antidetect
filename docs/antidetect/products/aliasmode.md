# AliasMode

**What remains on a device after Cloud access is revoked?**

## Scope and sources

| Field | Evidence |
| --- | --- |
| Publisher or project | [AliasMode](https://aliasmode.com/) |
| Documented environments | [Windows and macOS, including the documented Mac beta](https://aliasmode.com/docs/macos/) |
| Component history | Review the engine and optional components listed in each release. [Source](https://aliasmode.com/changelog/) |
| Catalog ID | `aliasmode` · Reviewed 15 December 2026 |

## What the publisher says

The privacy notice separates Local mode from Cloud. Cloud has workspace owner and member roles, device revocation and a local cache. The notice assigns a 30-day period to trashed profiles. [Publisher documentation](https://aliasmode.com/privacy/)

## What to verify

Distinguish removal from the workspace, expiry from trash and erasure of local cached data. Record which event a test or a policy describes.

**Updates.** The changelog and Mac documentation identify app revisions. Keep the profile engine label and signing status separate from that app revision. [Project repository](https://github.com/aliasmode/aliasmode)

**Unknown.** Whether a previously offline workstation has removed an old cache and which backups remain.

## Evidence limits

This is a review of publisher materials. No independent audit or local product test is claimed. For legal ownership, incident history or a specific patch, record an explicit source and effective date before drawing a conclusion.

[Comparison](../comparison.md) · [Profile security](../profile-security.md) · [Update checks](../update-security.md)
