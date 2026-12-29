# Firefox Multi-Account Containers

**What follows a container to another device?**

[Firefox Multi-Account Containers](https://support.mozilla.org/en-US/kb/containers) · Firefox extension · Reviewed 29 December 2026

## Storage and isolation

The extension organizes tabs into containers inside Firefox. Mozilla describes separate cookies and site storage for different containers. Tabs assigned to the same container reuse its site state. The container color helps the reader identify that boundary.

[Mozilla’s synchronization description](https://blog.mozilla.org/security/2020/02/06/multi-account-containers-sync/) lists container names, colors, icons and site assignments. A site assignment can reveal which services someone groups together even when the destination device requires a fresh sign-in.

## Access and recovery

Check which devices are signed in to the Mozilla account before enabling sync. Someone with access to the unlocked Firefox profile can select its containers. Restoring a container name or assignment does not establish that a login cookie was restored. Recovery of deleted assignments and the timing of device revocation remain open.

## Evidence scope

This review covers published documentation. No installation, network capture or recovery test was performed. Record the exact edition before comparing observations.

[Release source](https://github.com/mozilla/multi-account-containers/releases) · [Repository](https://github.com/mozilla/multi-account-containers) · [Compare reviews](../comparison.md) · [Profile security](../profile-security.md)
