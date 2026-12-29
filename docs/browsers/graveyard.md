# Browser graveyard and transition register

A support deadline, an obsolete engine generation and a quiet release feed are different observations. This register separates them as of 15 December 2026.

## Documented transitions

| Product or generation | What ended and why | Successor or remaining scope |
| --- | --- | --- |
| [Presto-era Opera](https://blogs.opera.com/security/2017/01/legacy-opera-presto-source-code-appearance-online-sharing-sites/) | Opera describes use of Presto until 2013. Its [Opera 15 design note](https://blogs.opera.com/security/2017/01/legacy-opera-presto-source-code-appearance-online-sharing-sites/) describes the product redesign. | Retain the old engine for historical records. Later Chromium-based builds need a new baseline. |
| [Microsoft Edge Legacy](https://blogs.windows.com/msedgedev/2021/03/09/microsoft-edge-legacy-end-of-support/) | Desktop support ended on 9 March 2021 during the move to Chromium-based Edge. | The successor retained the Edge name. Record which generation a report used. |
| [Internet Explorer 11](https://blogs.windows.com/windowsexperience/2022/06/15/internet-explorer-11-has-retired-and-is-officially-out-of-support-what-you-need-to-know/) | Microsoft retired the desktop application on specified Windows 10 editions on 15 June 2022 as it moved users to Edge. | The announcement excludes some LTSC and Server editions and distinguishes the underlying MSHTML component. |

## Historical evidence and open transitions

**Bromite.** The project lists [108.0.5359.156](https://github.com/bromite/bromite/releases/tag/108.0.5359.156) dated 19 December 2022. Its [release history](https://github.com/bromite/bromite/releases) and repository archive flag were checked separately. GitHub did not mark the repository archived at review time. The reason for a release gap remains unknown. [Cromite](https://github.com/uazo/cromite) identifies itself as a fork. This alone cannot transfer maintenance guarantees between the projects.

**Arc.** The [publisher's notice](https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect) schedules the macOS and Windows shutdown for 22 December 2026. On 29 December 2026 the [farewell page](https://arc.net/) confirmed retirement and directed users to Dia. The notice establishes the planned date only. See the [macOS Chromium release history](https://resources.arc.net/hc/en-us/articles/20498293324823-Arc-for-macOS-2024-2026-Release-Notes) and the separate [ownership change](ownership.md).

[Release timeline](timeline.md) · [Maintenance review](update-maintenance.md)
