# CloakBrowser Manager

**Which machine stores a remotely viewed profile?**

## Scope and sources

| Field | Evidence |
| --- | --- |
| Publisher or project | [CloakHQ](https://cloakbrowser.dev/manager/) |
| Documented environments | [Windows and macOS desktops, Linux server deployment](https://cloakbrowser.dev/manager/) |
| Component history | CloakHQ describes a Chromium build and a separate management layer. [Source](https://cloakbrowser.dev/manager/) |
| Catalog ID | `cloakbrowser-manager` · Reviewed 15 December 2026 |

## What the publisher says

CloakHQ distinguishes a self-hosted manager from the Chromium-based browser. In the server model a desktop window can display a browser running on another machine. [Publisher documentation](https://cloakbrowser.dev/manager/)

## What to verify

Draw separate boxes for the viewer, server volume and provider account. Record who controls backups. The legal policy distinguishes service session records and license checks. Its deletion eligibility dates do not specify a local profile lifetime.

**Updates.** A manager release and a browser binary are separate artifacts. Retain publisher, package revision and any stated Chromium base independently. [Provider policies](https://cloakbrowser.dev/legal/)

**Unknown.** Upstream revision and signing evidence for a particular binary, plus the retention policy of the server operator.

## Evidence limits

This is a review of publisher materials. No independent audit or local product test is claimed. For legal ownership, incident history or a specific patch, record an explicit source and effective date before drawing a conclusion.

[Comparison](../comparison.md) · [Profile security](../profile-security.md) · [Update checks](../update-security.md)
