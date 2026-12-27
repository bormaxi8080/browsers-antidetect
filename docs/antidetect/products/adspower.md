# AdsPower

**Can a user receive a change without publishing one?**

## Scope and sources

| Field | Evidence |
| --- | --- |
| Publisher or project | [AdsPower](https://www.adspower.com/download) |
| Documented environments | [Desktop downloads for Windows, macOS and Linux, with separate mobile listings](https://www.adspower.com/download) |
| Component history | The publisher associates SunBrowser with Chrome and FlowerBrowser with Firefox. [Source](https://help.adspower.com/docs/creating_browser_profiles) |
| Catalog ID | `adspower` · Reviewed 15 December 2026 |

## What the publisher says

Data Sync settings determine which data categories reach the cloud. Group permissions can allow receipt of shared updates while withholding the ability to update cloud state. [Publisher documentation](https://help.adspower.com/docs/global_settings)

## What to verify

Create a permissions table with separate read and write columns. An unchanged remote preference can reflect a group policy even when another member can see the profile.

**Updates.** Capture the application release from the download history. Identify the selected browser family and kernel separately for each profile. [Release history](https://www.adspower.com/release)

**Unknown.** Retention of earlier cloud versions and the treatment of profile state after a user leaves a group.

## Evidence limits

This is a review of publisher materials. No independent audit or local product test is claimed. For legal ownership, incident history or a specific patch, record an explicit source and effective date before drawing a conclusion.

[Comparison](../comparison.md) · [Profile security](../profile-security.md) · [Update checks](../update-security.md)

See the [January 2025 wallet extension incident](../../research/privacy-advisories.md#adspower).
