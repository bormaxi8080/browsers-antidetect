# How current is a browser derivative?

There can be several dates between an upstream change and its arrival on a device. A browser’s version number, a product announcement and an installed package answer different questions.

## Trace the release

| Milestone | Evidence | What can still be missing |
| --- | --- | --- |
| Upstream publishes a change | [Chrome Releases](https://chromereleases.googleblog.com/), [Mozilla advisories](https://www.mozilla.org/en-US/security/advisories/), [Apple security releases](https://support.apple.com/en-us/100100) | Whether a particular derivative incorporates it |
| Product publishes a corresponding build | Vendor changelog, source revision or [Edge update notes](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnotes-security) | Whether that build has reached each platform and channel |
| A distribution offers the build | Repository or store publication record for the named platform | Whether a particular device installed it |
| A test machine runs the build | Product version, OS build, package source and observation date | Whether every related component was updated |

For an embedded browser, record the host app, SDK and runtime separately. A new app release can reuse an older system runtime. An upstream release number may also omit a fix backported to an older branch. Look for explicit vendor or source evidence.

## Worked example with invented dates

Suppose an upstream project published a change on 2 April. A derivative explicitly identifies the change in a build published on 5 April. A test machine first records that build on 9 April.

- The documented publication gap is **three calendar days**.
- The interval from derivative publication to first observation is **four days**.
- The exact installation date is unknown unless an update record supplies it.

If the derivative merely announced a new version, the first interval cannot be attributed to this change. Report *incorporation unconfirmed*. Avoid estimating exposure or ranking product safety from release cadence alone.

## Maintenance record

Preserve the product edition, distribution, platform, upstream branch, matching change reference, publication dates, observed version and confidence. If a repository is archived, check for an official successor. For example, [mozilla/gecko-dev](https://github.com/mozilla/gecko-dev) is historical while [mozilla-firefox/firefox](https://github.com/mozilla-firefox/firefox) is the current GitHub tree at this review.

*Sources checked 15 December 2026.* [Release calendars and data](releases.md) · [Engine manuals](engine-documentation.md) · [Profile managers](../antidetect/architecture.md)
