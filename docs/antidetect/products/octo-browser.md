# Octo Browser

**Can a mobile observation establish a desktop policy?**

## Scope and sources

| Field | Evidence |
| --- | --- |
| Publisher or project | [Octo Browser](https://docs.octobrowser.net/en/start/system-requirements/) |
| Documented environments | [Desktop requirements cover Windows, macOS and Linux. The storage source concerns mobile profiles](https://docs.octobrowser.net/en/start/system-requirements/) |
| Component history | Octium release notes list Chromium updates. Those notes apply to the named component. [Source](https://docs.octobrowser.net/en/changelog/octium-changelog/) |
| Catalog ID | `octo-browser` · Reviewed 15 December 2026 |

## What the publisher says

Mobile settings describe a choice of data categories and synchronization after a profile stops. Cross-device access therefore depends on both configuration and lifecycle. [Publisher documentation](https://docs.octobrowser.net/en/mobile/profiles/profiles-settings/)

## What to verify

Record the originating platform and selected categories. Keep a separate line for the receiving platform. A category omitted at the source cannot establish a failure at the destination.

**Updates.** Preserve mobile app, desktop client and browser core versions separately when comparing devices. [Mobile installation requirements](https://docs.octobrowser.net/en/mobile/install/)

**Unknown.** Whether desktop defaults match mobile settings and what happens to unsent changes after interruption.

## Evidence limits

This is a review of publisher materials. No independent audit or local product test is claimed. For legal ownership, incident history or a specific patch, record an explicit source and effective date before drawing a conclusion.

[Comparison](../comparison.md) · [Profile security](../profile-security.md) · [Update checks](../update-security.md)
