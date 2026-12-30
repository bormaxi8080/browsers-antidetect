# Browser directory

Choose a product by the behavior you need to examine, then look up its [release history](releases.md) and [engine documentation](engine-documentation.md). For managed profiles, see the separate [antidetect browser directory](../antidetect/directory.md).

Each name links to a publisher or project source reviewed in December 2026. The descriptions summarize documented capabilities. Availability can depend on platform, channel and settings. Check current release notes and independent evidence before relying on a security claim.

## Everyday browsers and platforms

| Browser | Distinctive capability | Useful comparison |
| --- | --- | --- |
| [Google Chrome](https://www.google.com/chrome/) | Memory Saver and Energy Saver manage resource use. | Compare a background tab with the same page in the foreground. |
| [Chromium](https://www.chromium.org/chromium-projects/) | Open-source browser project behind Chrome and several other distributions. | Identify what came from upstream and what the distributor added. |
| [Mozilla Firefox](https://www.firefox.com/en-US/) | Reader View simplifies articles. Picture-in-Picture detaches video from a tab. | Compare extracted article text with the original page. |
| [Apple Safari](https://www.apple.com/safari/) | Tab Groups organize pages. Profiles separate browsing contexts. | Test a named Apple OS and Safari release together. |
| [Microsoft Edge](https://explore.microsoft.com/en-us/edge/features/vertical-tabs) | Vertical tabs move tab management into a side pane. | Check how much horizontal space remains for a page. **[Historical privacy notice](../research/privacy-advisories.md#microsoft-edge)** |
| [Opera](https://www.opera.com/features) | Tab Islands, workspaces and sidebar apps group related work. | Distinguish tab organization from storage separation. |
| [Opera GX](https://www.opera.com/gx) | Offers CPU and memory limits alongside a customizable sidebar. | Record resource settings when comparing page performance. |
| [Vivaldi](https://vivaldi.com/features/) | Workspaces, tab stacks and a feed reader support research across many sources. | Compare an article delivered by a feed with the web version. |
| [Samsung Browser](https://www.samsung.com/us/apps/samsung-browser/) | Cross-device browsing, Secret Mode and content blocking on supported devices. | Distinguish the Samsung app from a WebView embedded in another app. |
| [Yandex Browser](https://browser.yandex.com/) | The publisher describes built-in warnings about suspected phishing pages. | Record whether a message comes from the browser or the page itself. **[Unsafe for sensitive research](../research/privacy-advisories.md#yandex-browser)** |

## Privacy and storage

| Browser | Design choice | Question to carry into a review |
| --- | --- | --- |
| [DuckDuckGo](https://duckduckgo.com/duckduckgo-help-pages/privacy/web-tracking-protections) | Documents tracker and cookie protections separately for each platform. | Which behavior comes from the app and which comes from the system web component? |
| [Brave](https://brave.com/shields/) | Shields combines tracker blocking, cross-site cookie controls and fingerprinting protections. | Which controls were active for this site? |
| [Tor Browser](https://support.torproject.org/tor-browser/features/fingerprinting-protections/) | Uses shared browser characteristics to reduce how easily users stand out. | Which group is the comparison population? |
| [Mullvad Browser](https://mullvad.net/en/browser) | Developed with the Tor Project to reduce fingerprinting without requiring the Tor network. | Which findings concern the browser and which concern the network path? |
| [Firefox Focus](https://www.firefox.com/en-US/mobile/focus/) | Mobile browser with a prominent control to erase browsing data. | Which data disappears on erasure and which survives elsewhere? |
| [Onion Browser](https://onionbrowser.com/) | Provides Tor browsing on iOS and describes short-lived tabs. | Which results are specific to the iOS app? |
| [LibreWolf](https://librewolf.net/) | Firefox derivative with privacy-oriented settings and changes to telemetry. | Which defaults differ from the corresponding Firefox build? |
| [Waterfox](https://www.waterfox.com/) | Combines interface customization, built-in ad blocking and DNS privacy options. | Which protections apply to this release by default? |
| [Epic Privacy Browser](https://epicbrowser.com/) | Chromium-based browser with integrated ad and tracker blocking. | Which features does the publisher document for the tested platform? |
| [Helium](https://helium.computer/) | Blocks ads and trackers by default and supports Chromium extensions. | Does the result hold in a clean profile without extra extensions? |
| [Cromite](https://github.com/uazo/cromite) | A Bromite fork with content blocking and privacy changes. | Is the cited feature from Cromite or its predecessor? |
| [ungoogled-chromium](https://github.com/ungoogled-software/ungoogled-chromium) | Modifies Chromium to reduce dependencies on Google web services. | Who distributed the tested binary and which revision was used? |

## Workspaces, reading and research

| Browser | What makes it useful |
| --- | --- |
| [Floorp](https://floorp.app/) | Firefox-based browser with workspaces, container integration and split views. |
| [Zen](https://zen-browser.app/) | Workspaces, Compact Mode and Split View organize a research session. |
| [Orion](https://orionbrowser.com/) | Combines WebKit with support for extensions from several browser ecosystems. Confirm compatibility extension by extension. |
| [SigmaOS](https://sigmaos.com/) | The developer announced the end of SigmaOS and points users to Dew. Older editions offered split-screen workspaces. |
| [Dia](https://www.diabrowser.com/) | Integrates an assistant that can work across tabs. Review which page content a task shares. |
| [Min](https://minbrowser.org/) | Groups tabs into tasks and offers local full-text search over visited pages. |
| [GNOME Web / Epiphany](https://apps.gnome.org/Epiphany/) | Integrates web browsing into the GNOME desktop. Useful when comparing a Linux application with other WebKit ports. |
| [Falkon](https://www.falkon.org/) | KDE browser with themes, extensions and an integrated ad blocker. [Privacy notice](../research/privacy-advisories.md#falkon) |
| [SeaMonkey](https://www.seamonkey-project.org/) | Bundles a browser, mail and news clients, feeds and an HTML editor. Identify which component produced an observation. |
| [Arc](https://arc.net/) | **Desktop retirement.** The publisher says Arc is no longer available and describes migration to Dia. Retain the product name when interpreting older reports. |

## Alternative interfaces and engines

| Browser | What it lets you examine |
| --- | --- |
| [qutebrowser](https://qutebrowser.org/) | Keyboard-driven navigation with a minimal interface. |
| [Nyxt](https://nyxt.atlas.engineer/) | Searchable commands and operations across several tabs. |
| [Lynx](https://lynx.invisible-island.net/) | Text-oriented browsing. Check whether essential content remains understandable without a visual layout. |
| [NetSurf](https://www.netsurf-browser.org/) | Compact, cross-platform browser with its own layout engine. |
| [Pale Moon](https://www.palemoon.org/) | Desktop browser built on Goanna, with its own extension ecosystem. |
| [Madify](https://getmadify.github.io/) | Windows browser with a Rust interface and Microsoft WebView2. Record the runtime version alongside the [Madify release](https://github.com/madriztra/Madify) and check [translation and sync](../research/privacy-advisories.md#madify) before using sensitive pages. |
| [Basilisk](https://www.basilisk-browser.org/) | Uses the Unified XUL Platform and supports classic extensions. Verify assumptions inherited from older Firefox documentation. |
| [Ladybird](https://ladybird.org/) | Independent browser and engine under development. Tie compatibility findings to a specific revision. |

## Development and testing

| Browser or edition | Typical use |
| --- | --- |
| [Firefox Developer Edition](https://www.firefox.com/en-US/channel/desktop/developer/) | Explore developer tools and upcoming changes separately from release Firefox. |
| [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/) | Select a versioned Chrome build for a repeatable test. Check availability for the intended platform. |
| [Safari Technology Preview](https://developer.apple.com/documentation/safari-technology-preview-release-notes) | Examine upcoming WebKit behavior and compare it with released Safari. |
| [Polypane](https://polypane.app/) | Inspect multiple viewport sizes and accessibility findings side by side. |
| [Blisk](https://blisk.io/) | Preview mobile and desktop layouts together. Record emulation separately from a physical-device run. |

## Additional distributions and editions

| Browser | What to record |
| --- | --- |
| [iCab for Mac](https://www.icab.de/) | The publisher documents kiosk mode. Keep the Mac edition separate from iCab Mobile. |
| [HUAWEI Browser](https://consumer.huawei.com/en/mobileservices/browser/) | Huawei describes AppGallery updates on EMUI and extension support on selected HarmonyOS computers. Check the device and region. [Edition evidence](https://consumer.huawei.com/ae-en/support/content/en-us00706913/) |
| [Lenovo Browser](https://browser.lenovo.com.cn/) | The Windows 10 and later edition uses Chromium and can open PDFs. Mobile engine coverage remains open. [Edition evidence](https://lestore.lenovo.com/detail/L80050) |
| [Mi Browser](https://play.google.com/store/apps/details?id=com.mi.globalbrowser&hl=en) | The global Android package offers private browsing. Xiaomi documents history controls for MIUI 13. [Edition evidence](https://trust.mi.com/docs/miui-privacy-white-paper-global/4/7/) |
| [Quark Browser](https://www.quark.cn/documents/help/get-started) | Quark combines browsing, search and cloud file tools. Its platform guide does not establish the engine used by each edition. [Edition evidence](https://home.alibabagroup.com/en-US/document-1837325276262957056) |
| [QQ Browser](https://browser.qq.com/) | Tencent describes X5 for the product family. The current runtime needs separate evidence for each edition. [Edition evidence](https://www.tencent.com/zh-cn/products/qq-browser/) |
| [360 Secure Browser](https://browser.360.cn/) | The Windows download page promotes tab management and AI tools. Compare its installer with the separate Extreme edition. [Edition evidence](https://browser.360.cn/ee/) |
| [360 Extreme Browser](https://browser.360.cn/ee/) | 360 advertises Chromium for Windows. A separate Mac privacy notice covers Extreme Browser X. [Edition evidence](https://browser.360.cn/mac/userx_privacy.html) |
| [Maxthon](https://www.maxthon.com/) | Offers cross-device synchronization. Record the account setting and platform of each copy. **[Historical privacy notice](../research/privacy-advisories.md#maxthon)** |
| [SRWare Iron for Linux](https://www.srware.net/forum/topic/4816) | Check the Home button destination in the [Linux download](https://www.srware.net/iron/). See the [package review](../research/privacy-advisories.md#srware-iron). |
| [Lunascape](https://www.lunascape.org/en/download) | The [Phoebe release notes](https://github.com/lunascape/phoebe-installer/blob/d564848353fa5e9ed24d0a6a49c8c22b0ecdc883/RELEASENOTES.md) record Electron 42.5.2 for desktop 1.0.1-beta.10. Check the build before applying this finding. [Privacy notice](../research/privacy-advisories.md#lunascape) |
| [UC Browser](https://www.ucweb.com/) | The [Android listing in Indian English](https://play.google.com/store/apps/details?id=com.UCMobile.intl&hl=en_IN) names U4. The description does not identify the underlying engine revision. **[Historical privacy notice](../research/privacy-advisories.md#uc-browser)** |
| [GNU IceCat (Fedora package)](https://packages.fedoraproject.org/pkgs/icecat/icecat/index.html) | Fedora describes a Firefox ESR derivative with bundled extensions. See the [Fedora 44 build and add-on review](../research/privacy-advisories.md#gnu-icecat). |
| [FREE Browser](https://github.com/woheller69/browser) | The project documents script support and cookie banner controls. Match the repository owner when comparing products with similar names. |
| [Nook](https://github.com/nook-browser/Nook) | The publisher distinguishes Mac beta builds from releases. Record hardware requirements and the exact channel. |

## Edition-specific evidence

**Lunascape.** The desktop download page linked [0.50.1](https://github.com/lunascape/phoebe-installer/releases/tag/v0.50.1) on 29 December 2026. The installer repository also lists [1.2.0-alpha.9](https://github.com/lunascape/phoebe-installer/releases/tag/v1.2.0-alpha.9). The specific runtime identified for 1.0.1-beta.10 bundles [Chromium 148 and V8 14.8](https://releases.electronjs.org/release/v42.5.2). Neither the download version nor the latest alpha can be assigned that runtime from this evidence alone.

The [desktop manual](https://github.com/gu-corp/lunascape-user-guide/blob/d71f73a994725b754da3ae959fcf775439b1b217/desktop/features/windows/profiles.md) describes separate history, cookies, bookmarks and extension state for each profile. Its built-in password manager shares saved credentials across profiles. In [private windows](https://github.com/gu-corp/lunascape-user-guide/blob/d71f73a994725b754da3ae959fcf775439b1b217/desktop/features/windows/private-window.md), bookmarks and downloaded files can remain after closing. These are documented behaviors. No profile isolation or deletion tests were performed for this review.

**UC Browser.** The [English listing](https://play.google.com/store/apps/details?id=com.UCMobile.intl&hl=en) and the Indian English listing describe the same Android package, `com.UCMobile.intl`. Only the latter named U4 during this review. The [private browsing page](https://www.ucweb.com/feature/privacy-protection) discusses recording visits. It does not identify a persistent profile directory or establish what remains after a crash.

## Release channels and profile storage

A numbered release documents a published build. Labels such as Stable, Beta and Nightly require explicit publisher evidence. A historical entry carries no promise of current support.

- [Opera GX Early Bird](https://blogs.opera.com/news/2026/06/step-into-summer-with-a-massive-update-from-gx/) enables experimental features in Settings. The desktop release entry stays the same when the switch is enabled.
- [Epic 1.2](https://apps.apple.com/us/app/epic-privacy-browser-w-vpn/id1502032811) appears in the 2020 iOS history. [UC Browser](https://apps.apple.com/ca/app/uc-browser/id1048518592) has a separate Canadian iOS version history. Neither listing identifies a desktop update channel.
- [SessionBox One](https://chromewebstore.google.com/detail/sessionbox-one-multi-logi/gmechnknnhcmhlciielglhgodjlcbien?hl=en) has a versioned Chrome extension. Its [publisher](https://sessionbox.io/blog/general/sessionbox-extension-only-update) describes extension-only operation. Workstation updates require separate evidence.
- [Dolphin Anty](https://docs.dolphin-anty.com/en/faq/browser-version-update.md) describes automatic browser updates. [Incogniton](https://incogniton.com/blog/no-more-streaming-errors-how-incognitons-widevinecdm-integration-transforms-your-browsing-experience/) documents a feature requiring browser version 125 or later. [MoreLogin](https://support.morelogin.com/en/collections/10925292-version-log) maintains a numbered release log. A browser component version alone cannot identify the desktop application's update track.

Storage entries identify the data and mode covered by the source. A private window tells us little about what survives a crash in a regular profile.

| Product | What the source documents | What remains open |
| --- | --- | --- |
| [Safari Technology Preview](https://developer.apple.com/safari/technology-preview/) | iCloud exposes Safari favorites, bookmarks and Reading List. | Cookie sharing and separation of local data stores. |
| [SigmaOS](https://docs.sigmaos.com/privacy-policy) | The policy describes local storage and optional sync of history, cookies and workspace names. Sync defaults to off. | Availability after the announced sunset. |
| [iCab](https://icab.de/news.html) | Saved sessions can include navigation history on macOS 12 and later. iCloud covers selected data including tabs and bookmarks. | Whether session cookies transfer. |
| [Blisk 25](https://blisk.io/blog/25-0-115-28) and [Cromite](https://github.com/uazo/cromite/blob/master/docs/PRIVACY_POLICY.md) | Blisk describes a fresh incognito profile. Cromite describes in-memory private browsing until the last private window closes. | Residual data on disk after a crash. |
| [Nook profile model](https://github.com/nook-browser/Nook/blob/92e4fcd56eb43b2a620fb38cd7ec6c5993085596/Nook/Models/Profile/ProfileEntity.swift) and [page sessions](https://github.com/nook-browser/Nook/blob/92e4fcd56eb43b2a620fb38cd7ec6c5993085596/Packages/NookWeb/Sources/NookWeb/PageSession.swift) | SwiftData persists profile records. The same development revision describes private window profiles as ephemeral. | Correspondence to signed releases and actual deletion. |
| [Onion Browser](https://github.com/OnionBrowser/OnionBrowser/blob/fcdf1a10ff4e82cf64beb92fa6609d81f8400ffa/OnionBrowser/Helpers/WebsiteStorage.swift) | WebKit site data cleanup can exclude selected domains. | When cleanup runs and how exceptions behave after a restart. |
| [Bromite preferences](https://github.com/bromite/bromite/wiki/New-preferences) | The historical setting lets users disable tab persistence. | Storage of cookies and other data independently of tabs. |
| [Iron Portable](https://www.srware.net/forum/topic/52) | A 2008 SRWare administrator reply identifies a local Profile folder. A [2024 Windows discussion](https://www.srware.net/forum/topic/4658) also describes it. | Current Windows builds and Linux paths. |

### GNU IceCat on Fedora 44

The [reviewed x86_64 RPM](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/package-evidence.json) was `153.9.0-2.rh1.fc44`. Its application-level `omni.ja` includes two examples of local profile storage.

- `ProfileAge.sys.mjs` uses the selected profile directory by default and writes timestamp metadata to `times.json`.
- `PlacesBackups.sys.mjs` creates a `bookmarkbackups/` subdirectory for bookmark exports when backups are enabled. A zero backup limit disables that operation.

The executable contains the identifier `mozilla/icecat`. The accompanying `application.ini` repeats it and explicitly warns that the application ignores that file by default. The identifier alone cannot establish an absolute path. This [static review](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/README.md#linux-package-evidence) involved no browser launch or profile creation.

## A practical example

A report says “broken in DuckDuckGo.” Start with the operating system. DuckDuckGo’s [platform comparison](https://duckduckgo.com/duckduckgo-help-pages/privacy/web-tracking-protections) describes WebKit behavior on Mac and Android WebView behavior on Android. Record the app release and system version before comparing the result with another browser.

[Family tree](family-tree.md) · [Engine matrix](engine-matrix.md) · [Look up a version](releases.md) · [Identify the engine](engines-and-products.md) · [Compare browser-visible signals](../fingerprinting/browser-signals.md)

## Edition checks on 29 December 2026

[Opera GX desktop downloads](https://www.opera.com/download) list Windows, macOS and Linux. Opera [identifies Chromium](https://www.opera.com/gx/compare/chrome) as the desktop base. Blink and V8 describe the [upstream architecture](https://www.chromium.org/developers/how-tos/getting-around-the-chrome-source-code/). No binary was inspected. Mobile builds are outside this mapping.

Mozilla [documents the transition to GeckoView](https://hacks.mozilla.org/2018/09/focus-with-geckoview/) for Firefox Focus on Android. This is historical engine evidence. The [Android project](https://github.com/mozilla-firefox/firefox/tree/main/mobile/android/focus-android) and [iOS project](https://github.com/mozilla-mobile/firefox-ios) have separate release histories.

## Additional browser references on 29 December 2026

| Browser | Evidence and limits |
| --- | --- |
| [Angelfish](https://apps.kde.org/angelfish/) | KDE’s touch-oriented browser. The [build configuration](https://github.com/KDE/angelfish/blob/master/CMakeLists.txt) requires Qt WebEngine. Check mobile packages separately from Linux desktop packages. |
| [Konqueror](https://apps.kde.org/konqueror/) | KDE documents web browsing alongside file management. The [current source](https://invent.kde.org/network/konqueror) includes a Qt WebEngine component. Do not extrapolate this to early KHTML editions. |
| [Otter Browser](https://github.com/OtterBrowser/otter-browser) | A configurable interface inspired by classic Opera. [Build options](https://github.com/OtterBrowser/otter-browser/blob/dbeb8e9d558830ed994bf5e70fb6bb0ca478cd02/CMakeLists.txt) expose QtWebKit and QtWebEngine separately. The available backend depends on the package. |
| [Kiwi Browser](https://github.com/kiwibrowser/src.next) | The Android browser’s maintainers announced the end of maintenance after January 2025. Use this entry for historical comparisons. The source repository’s availability does not indicate ongoing browser updates. |

## Android browser branches

[Stéphane Lenclud’s overview](https://slions.net/threads/open-source-web-browsers-for-android.76/) documents two Lightning forks. The [SmartCookieWeb discussion](https://github.com/CookieJarApps/SmartCookieWeb-Preview/discussions/136) explains why Preview needs a separate engine record.

| Browser | Evidence and limits |
| --- | --- |
| [Lightning Browser](https://github.com/anthonycr/Lightning-Browser) | Android browser with a side or bottom drawer for tabs. The 5.1.0 source uses Android WebView. [Distribution](https://f-droid.org/en/packages/acr.browser.lightning/) |
| [Fulguris](https://github.com/Slion/Fulguris) | Android browser with named tab sessions. The project distributes separate Google Play, direct download and F-Droid variants. [Distribution](https://f-droid.org/en/packages/net.slions.fulguris.full.fdroid/) |
| [SmartCookieWeb](https://github.com/CookieJarApps/SmartCookieWeb) | Lightning fork with an adjustable toolbar and content controls. Rendering uses the Android WebView provider. [Distribution](https://github.com/CookieJarApps/SmartCookieWeb/releases) |
| [SmartCookieWeb Preview](https://github.com/CookieJarApps/SmartCookieWeb-Preview) | Android browser with built-in GeckoView and content blocking. Engine updates depend on the packaged library. [Distribution](https://github.com/CookieJarApps/SmartCookieWeb-Preview/releases) |
| [Iceraven](https://github.com/fork-maintainers/iceraven-browser) | The [tagged README](https://github.com/fork-maintainers/iceraven-browser/blob/iceraven-2.55.0/README.md) describes a Firefox for Android fork using GeckoView. [Release 2.55.0](https://github.com/fork-maintainers/iceraven-browser/releases/tag/iceraven-2.55.0) lists Fenix 162.0 and three APK architectures (arm64-v8a, armeabi-v7a and x86_64). |

### Android release identity on 29 December 2026

- **Lightning Browser**. [F-Droid metadata](https://gitlab.com/fdroid/fdroiddata/-/raw/master/metadata/acr.browser.lightning.yml) maps 5.1.0 (101) to the lightningPlus flavor of [v5.1.0](https://github.com/anthonycr/Lightning-Browser/releases/tag/v5.1.0). GitHub published the tag release on 1 October 2019 with source archives. F-Droid added its build on 2 November 2019. The [build file](https://github.com/anthonycr/Lightning-Browser/blob/v5.1.0/app/build.gradle) identifies acr.browser.lightning (101) and acr.browser.barebones (102) as different flavors. [LightningView](https://github.com/anthonycr/Lightning-Browser/blob/v5.1.0/app/src/main/java/acr/browser/lightning/view/LightningView.kt) constructs WebView tabs. These records establish no Google Play version.
- **Iceraven**. The [build configuration](https://github.com/fork-maintainers/iceraven-browser/blob/iceraven-2.55.0/app/build.gradle) combines io.github.forkmaintainers with the .iceraven suffix for the release build. The upstream Fenix version is separate from the Iceraven package version. The [maintainers](https://github.com/fork-maintainers/iceraven-browser/blob/iceraven-2.55.0/README.md) give no guarantee of update frequency or stability.

These checks cover published metadata and source only. They do not verify APK signatures or runtime behavior.

## Platform icons

Icons show the union of documented editions. Open the product profile for individual platform and runtime pairings. For historical releases, the icons describe past availability. For development builds, check the release channel before assuming general availability. Missing icons indicate insufficient edition data or an inapplicable field.

For example, [Blisk](https://blisk.io/product) emulates mobile layouts on desktop hosts. [Lunascape](https://www.lunascape.org/en/download) lists both desktop and mobile apps. Its desktop beta engine evidence does not establish the engine used on mobile. For [Nyxt](https://nyxt.atlas.engineer/download), the catalog distinguishes GNU/Linux packages from ports under development.

## Russian browser projects and editions

[Filter by recorded country](https://browsers.osintech.dev/#catalog?group=browsers&country=Russia). The profile specifies whether the flag identifies an origin, publisher, team or contributor. The warnings below reflect a precaution for sensitive work where these ties matter. No new binaries were tested. The historical references document earlier editions and are not download recommendations.

| Browser | Edition and provenance |
| --- | --- |
| [Yandex Browser Lite](https://yandex.ru/support/browser-mobile-lite/ru/) | Lightweight Android edition. The standard Android browser and Lite have separate package identities. [Country evidence](https://nic.yandex.com/contact/) |
| [Aurora Browser](https://auroraos.ru/applications/aurora_browser) | Mobile browser for Aurora OS. The 2.2.0 release notes identify the target operating system. [Country evidence](https://auroraos.ru/about) |
| [Loona Browser](https://loonabrowser.ru/) | Mobile browser also known as Luna. Its publisher posted a December 12 shutdown notice without a year. [Country evidence](https://www.loonabrowser.ru/legal/agreement) |
| [Orbitum](https://www.orbitum.com/ru/about/) | Desktop browser with integrated social network features. Historical system requirements include Windows. [Country evidence](https://spark.ru/startup/orbitum) |
| [Rambler Nichrome](https://www.cnews.ru/news/line/rambler_vypustil_svoj_brauzer_na_osnove) | Rambler browser generation launched in 2011 and subsequently known as Rambler Browser. [Country evidence](https://3dnews.ru/966085/svoyo-rodnoe-sravnitelniy-obzor-chetiryoh-rossiyskih-brauzerov) |
| [Sputnik Browser](https://www.company.rt.ru/press/news/d434438/) | Former Rostelecom group browser. The original update domain changed hands. Use historical references only. [Country evidence](https://www.cnews.ru/news/top/2024-08-02_fsb_rekomendovala_prekratit) |
| [Amigo](https://hi-tech.mail.ru/news/38926-amigo-vse/) | Social browser from Mail.ru Group. Historical reporting connects the earlier Internet@Mail.ru name with this line. [Country evidence](https://hi-tech.mail.ru/news/38926-amigo-vse/) |
| [Atom Browser](https://www.vedomosti.ru/technology/articles/2023/03/28/968363-brauzer-atom-ot-vk-vklyuchen-v-reestr-otechestvennogo-po) | Desktop browser from Mail.ru Group, later VK. The Windows beta was announced in 2019. [Country evidence](https://www.vedomosti.ru/technology/articles/2023/03/28/968363-brauzer-atom-ot-vk-vklyuchen-v-reestr-otechestvennogo-po) |
| [URAN](https://forum.ucoz.ru/forum/41-67178-5) | Browser associated with the uCoz site builder. The uCoz team confirmed that support had ended by June 2021. [Country evidence](https://www.ucoz.ru/details) |
| [Chromium-Gost](https://github.com/deemru/chromium-gost) | Community Chromium derivative with contributions from CryptoPro specialists. CryptoPro disclaims ownership. [Country evidence](https://cryptopro.ru/contacts) |

## Independent engines and keyboard navigation

Reviewed 30 December 2026. The BSD badge follows the project's family-level description. Check packages for a particular system and release. A terminal interface may still use a graphical browser for rendering.

- **[Dillo](https://dillo-browser.github.io/)** — Compact FLTK browser with its own layout engine. The Windows port requires Cygwin. [Repository](https://github.com/dillo-browser/dillo)

- **[Luakit](https://luakit.github.io/)** — Keyboard-driven GTK browser with a Lua configuration layer for navigation and interface behavior. [Repository](https://github.com/luakit/luakit)

- **[Browsh](https://www.brow.sh/docs/introduction/)** — A Firefox extension renders pages for a text terminal. The command-line client also runs in a container. [Platform evidence](https://www.brow.sh/docs/installation/) [Repository](https://github.com/browsh-org/browsh)

- **[Vieb](https://vieb.dev/)** — Vim-style modes and keyboard commands drive this Electron browser. [Platform evidence](https://vieb.dev/download) [Repository](https://github.com/Jelmerro/Vieb) [Release history](https://github.com/Jelmerro/Vieb/releases)

## Development tools and alternative distributions

- **[Responsively App](https://responsively.app/)** — Displays a site at several viewport sizes side by side and mirrors interactions for responsive layout testing. [Platform evidence](https://responsively.app/download) [Repository](https://github.com/responsively-org/responsively-app) [Release history](https://github.com/responsively-org/responsively-app/releases)

- **[Thorium](https://github.com/Alex313031/thorium)** — A Chromium fork with its own build options and defaults. This repository publishes Linux builds and links to other platform repositories. [Release history](https://github.com/Alex313031/thorium/releases)

- **[IronFox](https://ironfoxoss.org/)** — Android browser built from Firefox releases with changes to bundled libraries and privacy settings. [Release history](https://ironfoxoss.org/download)

## Discontinued desktop browsers

Use archived notices for historical comparison. These editions no longer receive maintenance.

- **[Ghostery Desktop Browser](https://github.com/ghostery/user-agent-desktop)** — Discontinued Firefox fork with built-in tracker blocking. Ghostery now points users to its extension for Firefox. [Platform evidence](https://github.com/ghostery/user-agent-desktop/releases)

- **[Camino](https://caminobrowser.org/blog/2013/)** — A native Mac browser built around Gecko. The project lists 2.1.2 as its last stable release. [Platform evidence](https://caminobrowser.org/download/) [Engine notes](https://caminobrowser.org/features/) [Release history](https://caminobrowser.org/releases/2.1.2/)

## Managed work and productivity

- **[Island Enterprise Browser](https://www.island.io/product/enterprise-browser)** — A managed desktop browser with organizational controls for data transfer. The Island extension for other browsers is a separate deployment.

- **[Wavebox](https://wavebox.io/platform)** — Organizes web apps into groups and spaces in a side dock for switching between accounts. [Platform evidence](https://wavebox.io/download)

## Regional and mobile browsers

- **[Cốc Cốc](https://coccoc.com/en)** — Browser for Vietnamese users with a localized new tab page and built-in search tools. This entry covers Windows. [Platform evidence](https://coccoc.com/)

- **[NAVER Whale](https://whale.naver.com/en/)** — Dual Tab places two pages side by side and can split them back into separate tabs. [Platform evidence](https://whale.naver.com/en/download/)

- **[Opera Mini](https://www.opera.com/browsers/opera-mini)** — Mobile browser with data-saving modes and offline saved pages. This entry covers Android. [Platform evidence](https://help.opera.com/en/mini/android/)

- **[Dolphin Browser](https://dolphin.com/)** — Supports custom touch gestures for navigation. Check store availability separately from the feature page.

- **[Puffin Cloud Browser](https://play.google.com/store/apps/details?id=com.cloudmosa.puffinCloudBrowser)** — Cloud servers render web content while the Android client draws the result. Consider this remote processing boundary before entering sensitive information.
