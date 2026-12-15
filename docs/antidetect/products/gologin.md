# GoLogin

**Which event makes a session durable?**

## Scope and sources

| Field | Evidence |
| --- | --- |
| Publisher or project | [GoLogin](https://support.gologin.com/en/articles/3452486-supported-platforms-installation) |
| Documented environments | [Windows, macOS and Linux desktops](https://support.gologin.com/en/articles/3452486-supported-platforms-installation) |
| Component history | The publisher identifies Orbita as Chromium-based. [Source](https://support.gologin.com/en/articles/14853789-orbita-browser) |
| Catalog ID | `gologin` · Reviewed 15 December 2026 |

## What the publisher says

The publisher describes uploading profile state after a normal close. Its guidance warns that unsynchronized changes can be lost during shutdown. [Publisher documentation](https://support.gologin.com/en/articles/14404855-profile-synchronization)

## What to verify

Keep separate timestamps for the last visible change, closing the window and confirmation of synchronization. An older state on a second workstation can mean the last write never completed.

**Updates.** Record the application and browser component versions. A client library release is evidence about that library only. [App and Orbita updates](https://support.gologin.com/en/articles/15451176-gologin-app-and-orbita-browser-updates)

**Unknown.** The exact recovery point after interruption and the service’s retention period for a previous copy.

## Evidence limits

This is a review of publisher materials. No independent audit or local product test is claimed. For legal ownership, incident history or a specific patch, record an explicit source and effective date before drawing a conclusion.

[Comparison](../comparison.md) · [Profile security](../profile-security.md) · [Update checks](../update-security.md)
