# Kameleo

**Who can recover a local profile after a workstation fails?**

## Scope and sources

| Field | Evidence |
| --- | --- |
| Publisher or project | [Kameleo](https://kameleo.io/downloads) |
| Documented environments | [Windows, macOS and container deployments](https://developer.kameleo.io/getting-started/installation/) |
| Component history | The publisher distinguishes Chroma and Junglefox kernels. [Source](https://help.kameleo.io/article/54-multikernel) |
| Catalog ID | `kameleo` · Reviewed 15 December 2026 |

## What the publisher says

The teamwork guide separates profiles on one workstation from profiles available in the provider’s cloud. Group roles govern access to shared work. [Publisher documentation](https://developer.kameleo.io/concepts/teamwork/)

## What to verify

Record the selected workspace, which group can change permissions and whether a separate approved backup exists. A cloud quota cannot tell a reviewer what was copied.

**Updates.** A profile browser can be upgraded independently of an application update. Preserve both revision fields and the time of the change. [Release notes](https://kameleo.io/release-notes)

**Unknown.** Provider backup lifetime and the handling of a profile left open on a failed device.

## Evidence limits

This is a review of publisher materials. No independent audit or local product test is claimed. For legal ownership, incident history or a specific patch, record an explicit source and effective date before drawing a conclusion.

[Storage policy](https://help.kameleo.io/article/77-what-traces-does-kameleo-leave-is-the-data-online-or-offline) · [Upgrade guide](https://help.kameleo.io/article/69-upgrading-browser-version-for-a-profile) · [Comparison](../comparison.md) · [Profile security](../profile-security.md) · [Update checks](../update-security.md)
