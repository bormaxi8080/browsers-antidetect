# Browser security advisories

Start with the component and release channel in the observation. Use the publisher's affected and fixed version statements, then check how the relevant build reached the device.

| Source | Look for | Scope question |
| --- | --- | --- |
| [Chrome Releases](https://chromereleases.googleblog.com/) | Security notes in dated platform releases | Which platforms and rollout stages are listed? |
| [Mozilla Foundation advisories](https://www.mozilla.org/en-US/security/advisories/) | Product, advisory ID and fixed releases | Does the record include this ESR line? |
| [Apple security releases](https://support.apple.com/en-us/100100) | OS and Safari release entries | Which OS build supplied the component? |
| [Edge security notes](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnotes-security) | Edge versions and referenced Chromium changes | Does the announcement cover the installed channel? |
| [WebKitGTK advisories](https://webkitgtk.org/security.html) | Affected port and fixed library versions | Has the distribution shipped an update or documented a backport? |

## A defensive review record

Record the advisory URL and publication date, component, channel, affected range, fixed upstream version, distributor notice, installed version, observation time and remaining uncertainty. Keep advisory identifiers as written. A matching identifier across two notices can connect their records without proving identical release timing.

If an upstream fix is public and the distributor has no corresponding statement, label downstream coverage **unconfirmed**. Check the distributor's next notice and local version evidence. Follow the publisher's update guidance for the affected product.

[Update evidence](update-maintenance.md) · [Package provenance](supply-chain.md)
