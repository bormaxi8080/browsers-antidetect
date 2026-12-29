# Camoucat

**What survives closing a local context?**

[Camoucat](https://camoubrowser.com/) · Firefox-based browser project · Reviewed 29 December 2026

## Storage and isolation

CamouBrowser previously used the name Camoufox. The [project documentation](https://github.com/CamouBrowser/camoucore/blob/main/python/camoucat/docs/README.md) describes an optional persistent context backed by a local directory. A new temporary context and a reopened directory have different storage lifetimes.

The [Camoucore project](https://github.com/CamouBrowser/camoucore) also describes named profiles for Pro. An account-backed restore at launch and synchronization at close are separate from local directory persistence. Identify the edition before interpreting a restored session.

## Access and recovery

For local profiles, record who can read the data directory and its backups. For a named profile, record who controls the account. The cited local example does not establish a retention period for a remote copy. Recovery after an interrupted write and the effect of revoking an account on an existing local copy remain unverified.

## Evidence scope

This review covers published documentation. No installation, network capture or recovery test was performed. Record the exact edition before comparing observations.

[Release source](https://github.com/daijro/camoucat/releases) · [Repository](https://github.com/daijro/camoucat) · [Compare reviews](../comparison.md) · [Profile security](../profile-security.md)
