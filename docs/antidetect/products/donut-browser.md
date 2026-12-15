# Donut Browser

**Who runs synchronization and who can recover the data?**

## Scope and sources

| Field | Evidence |
| --- | --- |
| Publisher or project | [Donut Browser](https://donutbrowser.com/) |
| Documented environments | [macOS, Windows and Linux](https://donutbrowser.com/docs/install/) |
| Component history | The product page describes a Chromium engine. Identify the selected distribution for the build in scope. [Source](https://donutbrowser.com/) |
| Catalog ID | `donut-browser` · Reviewed 15 December 2026 |

## What the publisher says

The publisher describes optional encrypted synchronization and a self-hosted option. Local encryption and encryption of synchronized copies have different boundaries. [Publisher documentation](https://donutbrowser.com/)

## What to verify

Document the selected service, backup operator and recovery authority. Ask which fields remain visible as metadata and what happens if the only recovery credential is lost.

**Updates.** Associate an installed package with its release tag, then record the browser component and the sync service revision separately. [Project repository](https://github.com/donutbrowser/donutbrowser)

**Unknown.** Independent verification of the encryption implementation and the retention rules of each deployment.

## Evidence limits

This is a review of publisher materials. No independent audit or local product test is claimed. For legal ownership, incident history or a specific patch, record an explicit source and effective date before drawing a conclusion.

[Comparison](../comparison.md) · [Profile security](../profile-security.md) · [Update checks](../update-security.md)
