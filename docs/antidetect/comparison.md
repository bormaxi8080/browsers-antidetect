# Comparing managed browser products

Start with the decision that matters for the research. The links below lead to fifteen individual reviews. Each row names an evidence requirement. A single score would conceal differences between local recovery, shared access and updates.

| Review | Deciding question | Evidence to collect |
| --- | --- | --- |
| [Kameleo](products/kameleo.md) | Who can recover a local profile after a workstation fails? | Workspace type, group role and recovery location |
| [CloakBrowser Manager](products/cloakbrowser.md) | Which machine stores a remotely viewed profile? | Host volume, viewer and service records |
| [AliasMode](products/aliasmode.md) | What remains on a device after Cloud access is revoked? | Workspace, local cache and trash retention |
| [AdsPower](products/adspower.md) | Can a user receive a change without publishing one? | Receive and publish rights per category |
| [GoLogin](products/gologin.md) | Which event makes a session durable? | Last completed close and upload |
| [Multilogin](products/multilogin.md) | Does converting storage remove the original copy? | Source and destination storage modes |
| [Octo Browser](products/octo-browser.md) | Can a mobile observation establish a desktop policy? | Data categories and platform pair |
| [Incogniton](products/incogniton.md) | Who is responsible for a local backup? | Local data and operator backups |
| [Dolphin Anty](products/dolphin-anty.md) | Does sharing a profile transfer ownership? | Share, transfer and launch permissions |
| [Donut Browser](products/donut-browser.md) | Who runs synchronization and who can recover the data? | Operator, recovery authority and backup scope |
| [Camoucat](products/camoucat.md) | What survives closing a local context? | Project edition, data directory and account scope |
| [Firefox Multi-Account Containers](products/firefox-multi-account-containers.md) | What follows a container to another device? | Container settings, assigned sites and signed-in state |
| [Ghost Browser](products/ghost-browser.md) | Can separate Workspaces share a login? | Identity type, Workspace and autofill settings |
| [MoreLogin](products/morelogin.md) | Which changes are eligible to sync on close? | Data categories, device authorization and completed uploads |
| [SessionBox](products/sessionbox.md) | Who can recover a synced session after device loss? | Product edition, local key access and retained metadata |

## Two different selection problems

**A shared QA workspace.** Compare whether users can receive updates, publish them, transfer ownership or revoke a device. AdsPower documents direction of sync, Dolphin Anty describes separate sharing and transfer controls, and AliasMode describes a local cache. These statements cover different parts of the same workflow.

**A local research workstation.** Compare who owns the backup, what a storage conversion changes and which release can read the saved state. Start with Incogniton, Multilogin and Kameleo. A product's support for local profiles cannot establish what happens to every service record.

Use [evidence labels](terminology.md) and retain the [security checklist](profile-security.md) with the decision. [See the full directory](directory.md).
