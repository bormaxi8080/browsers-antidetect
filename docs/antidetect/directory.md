# Antidetect browsers and profile managers

A browser build determines which code runs. A profile manager decides how saved state is organized. A team service may hold copies of that state. One product can include all three. Start with the component you need to evaluate.

The entries below summarize publisher documentation reviewed on 15 December 2026. They describe product scope and data handling. We did not install the products, audit their security or test claims about how sites classify visits.

[Compare all fifteen reviews](comparison.md) · [Terminology](terminology.md) · [Profile security](profile-security.md) · [Update evidence](update-security.md)

## Kameleo, Cloak and AliasMode

| Product | What the publisher documents | What to verify |
| --- | --- | --- |
| [Kameleo](https://developer.kameleo.io/concepts/teamwork/) · [Review](products/kameleo.md) | Profiles can live in a local workspace or the provider’s cloud. The latter supports cross-device use and team workflows. | Does the account use a local or cloud profile? Check the [storage description](https://help.kameleo.io/article/77-what-traces-does-kameleo-leave-is-the-data-online-or-offline) before describing what leaves the device. |
| [CloakBrowser Manager](https://cloakbrowser.dev/manager/) · [Review](products/cloakbrowser.md) by CloakHQ | The publisher distinguishes **CloakBrowser**, its Chromium-based browser build, from **Manager**, the self-hosted application that keeps separate profiles and persists local state between launches. | Identify both versions in a report. Check the [CloakBrowser policies](https://cloakbrowser.dev/legal/) for the scope of the service and what information the publisher receives. |
| [AliasMode](https://aliasmode.com/privacy/) · [Review](products/aliasmode.md) | The privacy notice separates Local mode from AliasMode Cloud. It describes encrypted profile synchronization, a local cache and owner and member roles in Cloud. | Which mode was used? Does the review cover the device cache, team membership and any opted-in application analytics? |

**Naming note.** In this directory, *Cloak* means CloakHQ’s CloakBrowser. The manager and the underlying browser have different responsibilities. A statement about where Manager saves cookies does not answer a question about the browser’s compatibility with a web standard.

## Other managed browsers

| Product | Documented capability | Scope or open question |
| --- | --- | --- |
| [AdsPower](https://help.adspower.com/docs/global_settings) · [Review](products/adspower.md) | Data Sync lets a team choose categories of synchronized state and control who can update shared data. | Record global settings, profile overrides and the member’s role. |
| [GoLogin](https://support.gologin.com/en/articles/14404855-profile-synchronization) · [Review](products/gologin.md) | Its documented cloud workflow saves profile data including cookies, local storage and extensions when the profile closes normally. | A local working copy and a synchronized copy can coexist. Check what happens if the application closes unexpectedly. |
| [Multilogin](https://multilogin.com/help/cloud-and-local-storage/) · [Review](products/multilogin.md) | Describes local storage on eligible plans and cloud storage for supported device and team workflows. | Check plan eligibility and the storage choice for each profile. |
| [Octo Browser](https://docs.octobrowser.net/en/mobile/profiles/profiles-settings/) · [Review](products/octo-browser.md) | Mobile profiles allow selected data to sync across devices when a profile stops. | The guide lists different data categories for iOS and Android. Verify desktop behavior separately. |
| [Incogniton](https://docs.incogniton.com/account-management/cloud-saving/backup-locally-saved-data) · [Review](products/incogniton.md) | Its backup guide covers local data when cloud saving is disabled. | Who is responsible for local backups and recovery? |
| [Dolphin Anty](https://dolphin-anty.com/) · [Review](products/dolphin-anty.md) | Describes profile sharing, transfers and permission controls for teams. | Distinguish temporary access from transfer of control. Ask which audit records remain. |
| [Donut Browser](https://donutbrowser.com/) · [Review](products/donut-browser.md) | The publisher describes local profiles, optional encrypted sync and a self-hosted sync service. | Record who operates the service and where any backups are kept. |
| [MoreLogin](https://www.morelogin.com/) · [Review](products/morelogin.md) | Combines isolated browser profiles, cloud browsers, team permissions and hosted Android devices. | A cloud phone and a browser profile have different storage and execution boundaries. Name the product surface precisely. |

## Adjacent tools and important distinctions

| Project | Why it appears here |
| --- | --- |
| [Camoucat (formerly Camoufox)](https://camoubrowser.com/) · [Review](products/camoucat.md) | CamouBrowser describes Camoucat as its Firefox-based browser and lists Camouwolf, a separate Chromium-based project, as a preview. Preserve the old name when citing earlier releases. |
| [SessionBox](https://sessionbox.io/) · [Review](products/sessionbox.md) | Describes separate sessions in the same browser window. Use it as a comparison when the requirement is simultaneous sign-in. |
| [Ghost Browser](https://ghostbrowser.com/) · [Review](products/ghost-browser.md) | Lets a QA team view several application roles side by side. Determine what persists after a session ends. |
| [Firefox Multi-Account Containers](https://support.mozilla.org/en-US/kb/containers) · [Review](products/firefox-multi-account-containers.md) | A Mozilla extension separates site state into color-coded tabs. It provides a useful baseline for comparing storage isolation. |
| [Playwright browser contexts](https://playwright.dev/docs/browser-contexts) | Independent test sessions provide a baseline for checking how a site behaves with fresh state. |

## How to compare two products fairly

Suppose a team wants a reviewer to reopen a synthetic research session on another device. A local profile may require a manual transfer. A synchronized profile can make that task easier while placing a copy in a provider’s storage. Neither arrangement answers whether a former teammate can still read an old copy.

For each product record the browser and manager versions, OS, storage mode, who can read and update the profile, what happens on closure, and the deletion or retention evidence. Label any missing answer *unknown*. Keep claims about isolation, compatibility and linkability in separate rows.

[Compare four storage policies in depth](profile-boundaries.md) · [Read a fingerprinting study](../fingerprinting/reading-a-study.md) · [Browse general-purpose browsers](../browsers/directory.md)

### MoreLogin platform scope

On 29 December 2026 the [download page](https://www.morelogin.com/download/) listed Windows, macOS and Linux clients. [Profile settings](https://support.morelogin.com/en/articles/10137636-quick-create) describe browser choices and selectable operating systems. A profile setting does not establish which engine ships on a particular host. The catalog lists host platforms and leaves their engine and runtime fields open.
