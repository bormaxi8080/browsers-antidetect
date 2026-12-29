# The Hound

Truth Hounds describes [The Hound](https://truth-hounds.org/the-hound/) as a restricted browser for authorized users on Windows and macOS. The publisher lists built-in extensions and bookmarks. Access to the browser does not confer permission to use every linked data source.

The [International Renaissance Foundation](https://www.irf.ua/osint-brauzer-the-hound-shho-cze-take-i-yak-cze-dopomagatyme-rozsliduvannyu-mizhnarodnyh-zlochyniv-skoyenyh-v-ukrayini/) described Standard and PRO editions in April 2024. That distinction concerns access and features. It does not establish separate update channels. The [legal aid library](https://warcrimes.legalaid.gov.ua/items/show/128?lang=en) also distinguishes the directory and the browser.

## Engine evidence

In the [28 March 2024 presentation at 14:46](https://www.youtube.com/watch?v=cZagDz_mSTg&t=886s), the presenter names LibreWolf as the basis for The Hound. The [discussion at 29:27](https://www.youtube.com/watch?v=cZagDz_mSTg&t=1767s) mentions the choice again. [LibreWolf](https://librewolf.net/) identifies Firefox as its upstream, and [Mozilla documents Gecko](https://developer.mozilla.org/en-US/docs/Glossary/Gecko) as Firefox’s layout engine. The catalog therefore attributes Gecko to the demonstrated configuration only.

The presenter identifies LibreWolf in the original Ukrainian audio. The [screen at 14:58](https://www.youtube.com/watch?v=cZagDz_mSTg&t=898s) shows its website. The [password manager at 37:21](https://www.youtube.com/watch?v=cZagDz_mSTg&t=2241s) also displays LibreWolf branding inside the browser. These observations support the historical attribution without establishing an exact version.

The review covered selected frames and audio excerpts. Playback gaps left parts of the discussion dependent on automatic Ukrainian captions. No software was installed or executed for the review.

## Profile retention and releases

| Topic | What the presenters described in March 2024 | Limits |
| --- | --- | --- |
| [Cleanup at 11:22](https://www.youtube.com/watch?v=cZagDz_mSTg&t=682s) | Both editions included cookie and search history cleanup and disabled form autofill. | The [5 April 2024 partner report](https://www.irf.ua/osint-brauzer-the-hound-shho-cze-take-i-yak-cze-dopomagatyme-rozsliduvannyu-mizhnarodnyh-zlochyniv-skoyenyh-v-ukrayini/) specifically describes cleanup on close for Windows Standard. |
| [Manual entries at 36:47](https://www.youtube.com/watch?v=cZagDz_mSTg&t=2207s) | The screen shows a manually added entry in the password manager. The presenter describes retaining it. | The observed entry confirms a save during the session. Persistence after reopening remains a presenter claim. |
| [Distribution at 55:03](https://www.youtube.com/watch?v=cZagDz_mSTg&t=3303s) | The page shown at 55:05 listed Windows only and distinguished Standard from PRO. The presenter described a Standard download and an application for PRO. | These were access arrangements. The publisher now describes access as restricted. |
| [macOS at 1:05:08](https://www.youtube.com/watch?v=cZagDz_mSTg&t=3908s) | The speaker discussed a configured profile on Mac. The transcript describes importing it into LibreWolf with some visual differences. | This was a historical workaround. The current packaging, profile path and synchronization policy remain unknown. |
| [Updates at 1:09:40](https://www.youtube.com/watch?v=cZagDz_mSTg&t=4180s) | Users could maintain their own collection of tools and links. | The example concerns editing bookmarks. It establishes no software update schedule or release channel. |

## Current build evidence

The [publisher’s product page](https://truth-hounds.org/the-hound/) reviewed on 29 December 2026 lists Windows and macOS. It gives no build numbers, release dates or update tracks for either platform. The change from the Windows-only page in the recording establishes a change in advertised support. It leaves open whether macOS now has a separate installer.

### Platform checks on 29 December 2026

| Platform | Public evidence checked | Remaining question |
| --- | --- | --- |
| Windows | No path matched The Hound or Truth Hounds in the [WinGet manifests under T](https://github.com/microsoft/winget-pkgs/tree/df2e95d2e96c4faa94bef34ce0bf1f32d1ec2d3f/manifests/t). | Which build and publisher signature identify the current Windows package? |
| macOS | The [Homebrew Cask index](https://formulae.brew.sh/api/cask.json) contained 7,980 entries. Searching names, tokens and homepages for “hound” returned BloodHound and HistoryHound, both unrelated. | Does Truth Hounds distribute a standalone Mac application or a profile for an existing browser? |

These checks cover specific indexes and names. Private distribution, other publisher names and direct downloads remain possible. The publisher’s download link has no visible version label. An upload directory date cannot establish a release date. No package was retrieved or run.

The [LibreWolf project page](https://librewolf.net/) cannot date a downstream package. Keep the current platform engine fields empty until a versioned source identifies the shipped runtime. Confirm the build, update source, data retention and network intermediaries before sensitive use. The separate [tools directory](https://truth-hounds.org/compendium/) is a reading resource.

## Product artwork

The [publisher’s static mockup](https://truth-hounds.org/wp-content/uploads/2026/04/mockup-768x453.webp) shows a lime hand silhouette beside the product name on the start page. A small tab icon is also visible. Neither identifies the application icon installed by Windows or macOS. The [Browser Logos snapshot](https://github.com/alrra/browser-logos/tree/58881b84c4d73adc03c06fa2c275a7abee02d935) had no path containing “hound”. The [catalog icon](https://github.com/bormaxi8080/browsers-antidetect/blob/main/web/assets/marks/browsers/the-hound.svg) adapts the start page hand to a rounded black square. The native Windows and macOS icons remain unverified.

[Compare research environments](../../research/osint-browsers.md)
