# The Hound

Truth Hounds describes [The Hound](https://truth-hounds.org/the-hound/) as a restricted browser for authorized users on Windows and macOS. The publisher lists built-in extensions and bookmarks. Access to the browser does not confer permission to use every linked data source.

The [International Renaissance Foundation](https://www.irf.ua/osint-brauzer-the-hound-shho-cze-take-i-yak-cze-dopomagatyme-rozsliduvannyu-mizhnarodnyh-zlochyniv-skoyenyh-v-ukrayini/) described Standard and PRO editions in April 2024. That distinction concerns access and features. It does not establish separate update channels. The [legal aid library](https://warcrimes.legalaid.gov.ua/items/show/128?lang=en) also distinguishes the directory and the browser.

## Engine evidence

In the [28 March 2024 presentation at 14:46](https://www.youtube.com/watch?v=cZagDz_mSTg&t=886s), the presenter names LibreWolf as the basis for The Hound. The [discussion at 29:27](https://www.youtube.com/watch?v=cZagDz_mSTg&t=1767s) mentions the choice again. [LibreWolf](https://librewolf.net/) identifies Firefox as its upstream, and [Mozilla documents Gecko](https://developer.mozilla.org/en-US/docs/Glossary/Gecko) as Firefox’s layout engine. The catalog therefore attributes Gecko to the demonstrated configuration only.

This review used YouTube’s automatically generated Ukrainian transcript of the presentation linked by Truth Hounds. The timestamps point to the relevant passages. The video frames and installed software were not independently checked. Neither a build number nor an engine revision was established for current Windows or macOS packages.

## Profile retention and releases

| Topic | What the presenters described in March 2024 | Limits |
| --- | --- | --- |
| [Cleanup at 11:22](https://www.youtube.com/watch?v=cZagDz_mSTg&t=682s) | Both editions included cookie and search history cleanup and disabled form autofill. | The [5 April 2024 partner report](https://www.irf.ua/osint-brauzer-the-hound-shho-cze-take-i-yak-cze-dopomagatyme-rozsliduvannyu-mizhnarodnyh-zlochyniv-skoyenyh-v-ukrayini/) specifically describes cleanup on close for Windows Standard. |
| [Manual entries at 36:47](https://www.youtube.com/watch?v=cZagDz_mSTg&t=2207s) | An entry added manually in the password manager could remain available after reopening the browser. | Disabling autofill does not imply that all saved entries disappear. |
| [Distribution at 55:03](https://www.youtube.com/watch?v=cZagDz_mSTg&t=3303s) | Users could download Standard and apply for PRO. | These were access arrangements. The publisher now describes access as restricted. |
| [macOS at 1:05:08](https://www.youtube.com/watch?v=cZagDz_mSTg&t=3908s) | The speaker described importing a configured profile into a local LibreWolf installation. Some visual elements did not transfer correctly. | This was a historical workaround. The current packaging, profile path and synchronization policy remain unknown. |
| [Updates at 1:09:40](https://www.youtube.com/watch?v=cZagDz_mSTg&t=4180s) | Users could maintain their own collection of tools and links. | The example concerns editing bookmarks. It establishes no software update schedule or release channel. |

The [publisher](https://truth-hounds.org/the-hound/) lists Windows and macOS today. Confirm the build, update source, data retention and network intermediaries before sensitive use. The separate [tools directory](https://truth-hounds.org/compendium/) is a reading resource.

[Compare research environments](../../research/osint-browsers.md)
