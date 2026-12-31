# Site assets

- DM Sans variable Latin from [Fontsource](https://github.com/fontsource/fontsource), package `@fontsource-variable/dm-sans` 5.3.1. [SIL Open Font License](assets/dm-sans-LICENSE.txt).
- The SVG sprite contains icons from [Lucide](https://github.com/lucide-icons/lucide), `lucide-static` 1.92.0. [Licenses](assets/lucide-LICENSE.txt).
- Product icons identify their respective software. See [the icon registry](../data/icons.yaml) for the source, review date, format and SHA-256 of each mark. Each trademark belongs to its owner. Display here does not imply endorsement or grant a right to redistribute a brand.
- The project mark and globe illustration are original SVGs. Topics use the local Lucide sprite.
- The README, catalog and field guide use the local [OSINTech Yellow badge](assets/buy-me-a-coffee.svg) from OSINTech 1.17.0.

Profile previews use the original globe and the same local DM Sans font. The npm preview step uses the existing Playwright dependency and adds no external packages.

All assets are served locally. The catalog requires no external font provider or icon API.

## Additional browser marks

Angelfish and Konqueror use the original KDE application directory SVGs. The [Otter Browser source](https://github.com/OtterBrowser/otter-browser/tree/dbeb8e9d558830ed994bf5e70fb6bb0ca478cd02/resources/icons) supplies the PNG. The Kiwi Browser README supplies the historical SVG, copyright 2022 Geometry OU. Retain the [Kiwi BSD notice](assets/kiwi-LICENSE.txt). The images identify the products and remain subject to the original trademark and artwork terms.

## How to add a logo

1. Verify the exact product and edition on the publisher's site or in its source tree. Prefer the official symbol. Check the brand guidelines, preserve the original colors and record any special conditions in `note`. Do not substitute a corporate parent, unrelated app or hosting platform.
2. Store the original file at `web/assets/marks/<group>/<id>.<format>`. Prefer a square SVG or a transparent PNG at 128 pixels or larger. Preserve a smaller original when that is the only reliable source.
3. Add the catalog ID under `logos` in [data/icons.yaml](../data/icons.yaml). Use an HTTPS source, a quoted ISO review date and `usage: identification`. Compute the SHA-256 over the actual local file. Set `plate` to `light` or `dark` only when contrast requires a backing.
4. Build and run the [site tests](../SITE.md). Check the light and dark renderings, particularly thin strokes, internal lettering and white shapes. File changes require a new review.

A record without a verified logo uses a topic symbol from the same local sprite as the navigation. The sprite also supplies the fallback if a file cannot load. All four views use the same renderer. Featured order has no effect on icon selection.

## Browser sources

The browser collection includes [Browser Logos](https://github.com/alrra/browser-logos), manufacturer sites, project repositories and named distribution or testing projects where the upstream icon was unavailable. The registry identifies the precise source of each file. Some historic products have only a small site icon. A logo has no bearing on the maintenance status of a product.

SVG files retain their artwork and any included notices. Whitespace at line endings is normalized. Where a vendor embeds a PNG in an SVG wrapper, the registry notes the use of the original PNG bytes. A contrast backing is CSS applied outside the original artwork.

## Tools and references

The linked sources include official project repositories, publisher brand kits and product listings. A store icon can depict a specific platform. A related edition or service is labeled in the registry when used to identify the project. A generic code-hosting logo, a sponsor image or a documentation theme mascot is insufficient evidence of a project identity.

## Papers, standards and historical references

Use the `topics` mapping to identify the subject of a document, dataset, protocol or collection. A calendar marks a schedule, an archive marks historical materials and a paper or book marks research. These illustrations convey subject matter. The visual label is decorative because each link includes the resource name.

For discontinued products, keep the original name and artwork. Arc and Bromite use their own publisher icons. For an archived integration without a standalone mark, retain the archive or history symbol. Do not borrow the identity of a successor or of a supported browser. Track uncertain matches in [TODO](../TODO.md).

## Blood Browser

The [official website](https://bloodbrowser.context.dev/) uses the [Context.dev app icon](https://github.com/context-dot-dev/blood-browser/blob/122090ecb96fc79dd2f4f1afed855645023bce49/apps/web/public/brand/context-dev-app-icon.svg) as its [favicon](https://github.com/context-dot-dev/blood-browser/blob/122090ecb96fc79dd2f4f1afed855645023bce49/apps/web/app/layout.tsx). The local SVG is unchanged and identifies this entry. Context.dev owns the artwork and [excludes its brand assets from the MIT license](https://github.com/context-dot-dev/blood-browser/blob/122090ecb96fc79dd2f4f1afed855645023bce49/THIRD-PARTY.md).

## December 2026 icon review

On 27 December we reviewed the 44 entries with topic symbols in [the previous report](https://github.com/bormaxi8080/browsers-antidetect/blob/90316fe8be42b18b7a9adcd43ed6e3c5b0cf7c0b/reports/icon-coverage.md). Nine entries now use unchanged local artwork. The [registry](../data/icons.yaml) gives the exact sources and hashes. The marks identify products and sites. Their owners retain their rights. The [project license](../RIGHTS.md) grants no rights to reuse these marks.

| Entry | Evidence and scope |
| --- | --- |
| Linked Helper | [Linked Helper](https://www.linkedhelper.com/) uses this compact SVG in its own header. A white backing preserves contrast. No general redistribution license was identified. |
| Chromium Dash | Google's [application manifest](https://chromiumdash.appspot.com/static/manifest.json) supplies the 192 px Chromium icon. |
| Firefox Release Calendar | [What Train Is It Now](https://whattrainisitnow.com/calendar/) publishes its own train icon. |
| Firefox release archive | [Mozilla's release archive](https://www.firefox.com/en-US/releases/) declares the Firefox product icon. |
| Chrome VersionHistory API | The [API reference](https://developer.chrome.com/docs/web-platform/versionhistory/reference) uses the Chrome for Developers touch icon. |
| Chrome for Testing data files | The [project repository](https://github.com/GoogleChromeLabs/chrome-for-testing) displays the Test badge. Reuse the catalog's static PNG for that product. |
| Chrome Releases | The [release blog](https://chromereleases.googleblog.com/) uses a 16 px Chrome favicon. Use the existing higher-resolution Google Chrome mark. |
| Microsoft Edge and Safari release notes | Use each browser's existing mark to identify the product covered by the publisher's release notes. |

## Small image review

Use the white Arc outline on a dark plate in both themes. MoreLogin (203 × 200), Google Search (128 × 128) and Chrome developer documentation (180 × 180) use publisher PNGs. The lxml project illustration (128 × 76) keeps its original aspect ratio. The [registry](../data/icons.yaml) records the exact source files and hashes. No raster file was upscaled.

## 29 December 2026 follow-up

The [37 previous topic entries](https://github.com/bormaxi8080/browsers-antidetect/blob/14d25cef76c5fa8599563a829bba83fca3a95425/reports/icon-coverage.md#records-using-symbols) were reviewed against static project materials. Three have identifiable project artwork. All three are served locally. The [registry](../data/icons.yaml) records their source URLs and local hashes.

| Entry | Source and changes |
| --- | --- |
| HyperAgent | S2 Labs Inc. places a lime lightning bolt beside the project name in the [official banner](https://github.com/hyperbrowserai/HyperAgent/blob/a7ec1f45e2f7b99ea505218b0516d156da7597b5/assets/hyperagent-banner.png). The [editable SVG](assets/marks/automation/hyperagent.svg) traces that bolt on a black square. Adapted 29 December 2026. [Upstream notice and AGPL text](assets/hyperagent-LICENSE.txt). |
| ROM | The [Rxflex header](https://github.com/Rxflex/rom/blob/9c66a06f217940732c5a14d8231f9f59842d3cad/assets/rom-header.svg) contains a separate browser and brackets group. The [square SVG](assets/marks/automation/rom.svg) preserves the group and gradients on white without the banner text. [MIT notice](assets/rom-LICENSE.txt). |
| Public API Lists | The [project account](https://github.com/public-api-lists) uses a braces avatar for the directory. The [150 px PNG](assets/marks/research-tools/public-api-lists.png) is unchanged and used for identification. The [website](https://public-api-lists.github.io/public-api-lists/) uses a link emoji. No separate artwork license was confirmed. |

The [34 remaining entries](../reports/icon-coverage.md#records-using-symbols) keep topic symbols.

- **Automation (11).** The [Browser Harness media directory](https://github.com/browser-use/media/tree/main/browser-harness) and JS README provide banners. The Browserbase example has cover art. The Playwright MCP registry uses the Microsoft avatar. Playwright Computer Use has a cursor graphic. Puppeteer examples, mini-browser, Selenium Wire and vibetest-mcp lack a verified project mark in the material reviewed. WebDriver Classic and BiDi are standards.
- **Extraction (5).** Beautiful Soup uses a book illustration. Firecrawl Simple references upstream artwork. ScrapeServ provides a poster and WebMainBench an architecture diagram. Readability lacks a verified separate mark.
- **Extension directory (1).** The OSINT collection represents many extensions.
- **Research (9).** Blink, Gecko, JavaScriptCore, JA3 and MDN Browser Compatibility Data are distinct from their hosts. Browser Versions lacks a confirmed independent mark. OpenWPM has a diagram and a generic account avatar. Hackers-Arise and the Truth Hounds guide are editorial references.
- **Publications (8).** The study, paper and guidance entries retain subject icons. Publisher and venue marks do not distinguish individual publications.

## Research toolkit

Seven search site icons, the Tsurugi Linux favicon and six Mozilla Add-ons listing icons are stored unchanged for identification. See data/icons.yaml for publishers’ asset URLs and checksums. Rights remain with their respective owners. The Hound uses a hand-traced SVG of the lime hand from the [Truth Hounds mockup](https://truth-hounds.org/wp-content/uploads/2026/04/mockup-768x453.webp) on a rounded black square for product identification. Rights remain with Truth Hounds. The [artwork review](../docs/browsers/products/the-hound.md#product-artwork) distinguishes this catalog adaptation from a native app icon. The two reading resources use book symbols.

## Madify

The local PNG is the unchanged [Madify application icon](https://raw.githubusercontent.com/madriztra/Madify/85593b0dae538e585ca86e658360099177ca9d8d/images/icon.png) shown in the [official README](https://github.com/madriztra/Madify). It matches [assets/icon.png](https://github.com/madriztra/Madify-Source/blob/6a484e8d38da0df375dd1c452b95c91a427cd510/assets/icon.png) byte for byte. Copyright © 2026 madriztra. [MIT license](assets/madify-LICENSE.txt). Used for identification.

Lightning Browser, SmartCookieWeb and SmartCookieWeb Preview use PNGs linked from their respective project READMEs. Fulguris uses the [F-Droid variant](https://f-droid.org/en/packages/net.slions.fulguris.full.fdroid/). Other Fulguris channels have different icons. Each image is stored unchanged for identification.

Iceraven uses the unchanged [release launcher icon](https://raw.githubusercontent.com/fork-maintainers/iceraven-browser/iceraven-2.55.0/app/src/forkRelease/res/mipmap-xxxhdpi/ic_launcher.png) from the 2.55.0 Android project. The [source notice](https://github.com/fork-maintainers/iceraven-browser/blob/iceraven-2.55.0/README.md#license) identifies MPL-2.0.

Internet Explorer 11, Microsoft Edge Legacy and Netscape Navigator 9 use unchanged 128 px PNGs from [Browser Logos](https://github.com/alrra/browser-logos/tree/58881b84c4d73adc03c06fa2c275a7abee02d935/src/archive). The original brand owners retain their rights.

The local [platform sprite](assets/platforms.svg) contains monochrome pictograms drawn for this catalog. They identify documented operating systems and environments. They are not vendor certification marks. Compact labels expose names to assistive technology and expanded profiles display them in text.

Country symbols use unchanged 4:3 SVGs from [flag-icons v7.3.2](https://github.com/lipis/flag-icons/tree/v7.3.2/flags/4x3), copyright Panayiotis Lipiridis, distributed under the [MIT license](assets/flags/LICENSE.txt). The site uses only local files.

Amigo and Yandex Browser Lite use unchanged 128 px PNGs from [Browser Logos](https://github.com/alrra/browser-logos/tree/58881b84c4d73adc03c06fa2c275a7abee02d935/src) for identification. Per-file sources and hashes are recorded in `data/icons.yaml`. The Aurora OS platform glyph is an original generic phone symbol.

## Browser marks reviewed for 1.17.1

These marks identify products in editorial profiles. The respective owners retain their rights. No trademark license is granted. Files are unchanged except for the two format conversions noted below. Direct artwork URLs and hashes are in [the registry](../data/icons.yaml).

| Product | Source and attribution | Edition |
| --- | --- | --- |
| Aurora Browser | [Open Mobile Platform](https://auroraos.ru/applications/aurora_browser) | Official Aurora Browser social image. JPEG converted to PNG at 256 px. |
| Atom Browser | [Mail.ru / VK](https://www.rustore.ru/catalog/app/ru.mail.browser) | Atom product mark from the Android listing ru.mail.browser. Windows build artwork remains unverified. |
| Chromium-Gost | [Chromium-Gost community](https://github.com/deemru/chromium-gost) | Pinned macOS application icon from the project repository. |
| Loona Browser | [Innovative Development LLC](https://apps.appfollow.io/ios/brauzer-luna/1665892408?country=ru) | Apple artwork for app 1665892408, matched by title and developer through AppFollow. |
| Orbitum | [Orbitum](https://www.orbitum.com/ru/about/) | Official 128 px site icon. |
| Rambler Nichrome | [Rambler](https://freevi.net/brauzer-rambler-nixrom-polnaya-kopiya-google-chrome-opozdavshaya-na-polgoda/) | Original 90 px launch-era PNG archived by Freevi. Matched against the 2011 Libymax report. |
| Sputnik Browser | [Sputnik](https://www.rustore.ru/catalog/app/ru.sputnik.browser) | Android listing ru.sputnik.browser. JPEG converted to PNG at 280 px. |
| URAN | [uCoz](https://uran-browser.ucoz.com/) | Official 152 px touch icon on the URAN product page. |

[Libymax’s February 2011 coverage](https://libymax.ru/rambler-vypustil-veselyj-veb-brauzer/) confirms the Nichrome mark.

## Historical engine and plug-in artwork

- [Gecko](https://commons.wikimedia.org/wiki/File:Mozillagecko-logo.svg) uses the unmodified 250 px Commons rendering of Mozilla’s 2006 emblem. The vector is credited to Gnoeee (Jinoytommanjaly). The [MPL 1.1 notice and source link](assets/gecko-LICENSE.txt) ship with the site. This historical emblem identifies the engine and makes no claim about current Firefox branding.
- [Adobe Flash Player 32](https://commons.wikimedia.org/wiki/File:Adobe_Flash_Player_32.svg) uses Adobe’s plug-in icon. Only SVG line endings changed. Commons identifies the design as simple shapes. Adobe retains its trademark. The icon identifies the retired player, without linking to an installer.

See the [review of 35 cards](../reports/2026-12-29/artwork-1.17.2.md) for the retained symbols.

## README illustrations

The catalog download sets `icon.artwork` to `readme` for a project illustration. It is optional and applies only to these thumbnails. The site labels them in the Sources tab. The API v1 export continues to omit artwork. A missing image falls back to the local topic sprite.

The three local PNG thumbnails preserve the source aspect ratio at 310 pixels wide. CSS frames the illustration inside the square card. The images identify the respective projects and imply no endorsement. See [the registry](../data/icons.yaml) for direct sources and local hashes.

- Browser Use, copyright 2026. [Python](https://github.com/browser-use/browser-harness/tree/c65052db6345c6225418da1ef6d955ebdc6c9f59) uses the static PNG embedded in its banner. No animation or SVG code ships. [JavaScript](https://github.com/browser-use/browser-harness-js/tree/10aaae50f14b6f8e23155a2f79161022680eb7fb) uses its own horse illustration. The [MIT notice](assets/browser-use-LICENSE.txt) covers the repositories. The media is hosted separately and these references confer no independent artwork license.
- Browserbase, [archived MCP reference implementation](https://github.com/browserbase/mcp-server-browserbase/tree/3e6f53461949037d5e65dd425da3ceb1263f11d6). The catalog displays the illustration on the right of its cover. [Apache 2.0 repository license and notices](assets/browserbase-LICENSE.txt).

[Review evidence and unresolved standalone logos](../reports/2026-12-29/artwork-1.18.0.md).

## In-App Browsers

Unmodified host icons from the linked store listings identify the apps that open links. These are not separate browser logos. All marks remain with their owners. The registry records the image source and checksum. No store requests occur at runtime.

- [Facebook](https://apps.apple.com/us/app/id284882215) · Meta Platforms, Inc.
- [Instagram](https://apps.apple.com/us/app/id389801252) · Instagram, Inc.
- [X](https://apps.apple.com/us/app/id333903271) · X Corp.
- [TikTok](https://apps.apple.com/us/app/id835599320) · TikTok Pte. Ltd.
- [Telegram](https://apps.apple.com/us/app/id686449807) · Telegram FZ-LLC
- [WeChat](https://apps.apple.com/us/app/id414478124) · Tencent Technology (Shenzhen) Company Limited
- [VK](https://www.rustore.ru/catalog/app/com.vkontakte.android) · VK
- [Messenger](https://apps.apple.com/us/app/id454638411) · Meta Platforms, Inc.
- [LinkedIn](https://apps.apple.com/us/app/id288429040) · LinkedIn Corporation
- [Reddit](https://apps.apple.com/us/app/id1064216828) · Reddit, Inc.
- [Snapchat](https://www.snapchat.com/) · Snap Inc. The site’s standard touch icon avoids the seasonal store variant.
- [LINE](https://apps.apple.com/us/app/id443904275) · LY Corporation
- [KakaoTalk](https://apps.apple.com/us/app/id362057947) · Kakao Corp.
- [Viber](https://apps.apple.com/us/app/id382617920) · Viber Media SARL
- [Google app](https://apps.apple.com/us/app/id284815942) · Google LLC
- [Gmail](https://apps.apple.com/us/app/id422689480) · Google LLC
- [Slack](https://apps.apple.com/us/app/id618783545) · Slack Technologies, LLC
- [Discord](https://apps.apple.com/us/app/id985746746) · Discord Inc.
- [Bluesky](https://apps.apple.com/us/app/id6444370199) · Bluesky PBLLC

The LINE and LIFF profiles share the same LINE host artwork and checksum. LIFF runs inside LINE. The registry retains separate catalog paths for the two contexts.

## Chinese browsers and web components

The China flag uses the same flag-icons release and license as the other flags. EMUI and HarmonyOS use local schematic platform symbols. Store artwork identifies the cited edition. A company address identifies the named organization only.

- [HUAWEI Browser](https://consumer.huawei.com/dam/content/dam/huawei-cbg-site/common/mkt/pdp/mobile-services/browser/img/Huawei-Browser-logo-2x.png) · Huawei
- [Lenovo Browser](https://browser.lenovo.com.cn/favicon.ico) · Lenovo
- [Mi Browser](https://play-lh.googleusercontent.com/f_hDtPj-Z7idGVnd4EY66YSrBtfIT72wYIZYiWA2yxcDWOcVORuv6j-_q9g2QKTWEx6YxEa0iWNYc_tmPIGJPg=s256) · Xiaomi · The global Play listing uses a PRO badge.
- [Quark Browser](https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/92/fd/21/92fd211d-f9a6-83d1-2ce6-df75a4ba898b/AppIcon-0-0-1x_U007ephone-0-1-0-sRGB-85-220.png/256x256bb.png) · Alibaba Group
- [QQ Browser](https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/b6/88/68/b68868c9-0967-95eb-3a42-10eed48ccd7c/AppIcon-0-0-1x_U007emarketing-0-7-0-sRGB-85-220.png/256x256bb.png) · Tencent
- [360 Secure Browser](https://p4.ssl.qhimg.com/t110b9a93016f838be146a5b14d.png) · 360
- [360 Extreme Browser](https://browser.360.cn/ee/favicon.ico) · 360
- [ArkWeb](https://consumer.huawei.com/dam/content/dam/huawei-cbg-site/common/huawei-logo.png) · Huawei · Huawei corporate mark from the official product site.
- [Tencent X5](https://x5.tencent.com/favicon.ico) · Tencent · Official Tencent Browsing Service favicon.
- [UC Kernel for mPaaS](https://img.alicdn.com/imgextra/i1/O1CN012QgtoH1c1Mu70xD3w_!!6000000003540-2-tps-640-640.png) · Alibaba Cloud documentation · Alibaba Cloud mark from the mPaaS product page.
- [mPaaS Browser Kernel](https://img.alicdn.com/imgextra/i1/O1CN012QgtoH1c1Mu70xD3w_!!6000000003540-2-tps-640-640.png) · Ant Group · Alibaba Cloud distribution mark from its mPaaS page.
- [Alipay Mini-Program Engine](https://gw.alipayobjects.com/os/c/cms/images/17o9w91my6ak/d20ee7a1-ff73-4dae-8de4-b412ed5233c4_w32_h32.png) · Alipay · Alipay developer portal favicon.
- [Taobao WindVane](https://www.taobao.com/favicon.ico) · Mobile Taobao · Taobao site mark for the host application.
- [Alipay In-App Browser](https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/3a/58/9e/3a589eaa-0b67-043c-2746-67ad634060f3/AppIcon-0-0-1x_U007epad-0-1-0-85-220.png/256x256bb.png) · Alipay (Hangzhou) Technology Co., Ltd. · Official Alipay app icon from the China App Store.
- [Taobao In-App Browser](https://www.taobao.com/favicon.ico) · Zhejiang Taobao Network Co., Ltd. · Standard Taobao site icon in place of seasonal store artwork.

## Smart TV artwork

The platform symbols are local TV outlines with initials. The browser artwork identifies the documented app or, where labeled, its provider.

- [Samsung Browser for TV](https://d1oxlq5h9kq8q5.cloudfront.net/tvstore/contents/3202010022079/icon_198x198_20260612095108666.png) · Samsung
- [LG Web Browser](https://www.lg.com/favicon.ico) · LG Electronics · LG corporate favicon. The manual illustrates the browser window only.
- [Amazon Silk for Fire TV](https://raw.githubusercontent.com/alrra/browser-logos/58881b84c4d73adc03c06fa2c275a7abee02d935/src/silk/silk_128x128.png) · Amazon · Amazon Internet app artwork from a pinned browser-logos revision. Current launcher artwork may vary.
- [Odin Browser](https://www.vidaa.com/wp-content/uploads/2020/11/Vidaa_Symbol_OnWhite_RGB-300x300.png) · Hisense device documentation · Official VIDAA platform symbol. A separate Odin mark remains unverified.
- [TV Bro](https://play-lh.googleusercontent.com/g1ttfxvYNmgwEvWNPKdQc2ZarPMbroMBAN4g-8OMIyjoVEHQHKTM7Mhk8wh6DUHEh4IC8pegVofwAckjrgw1=s256) · Fedir Tsapana
- [JioSphere for TV](https://play-lh.googleusercontent.com/xlKa8e2YinHfDebkweziKEjgbu8AscJ6hF48MHjdc9Bq7e6TQBsBPraaxgLpPjzLDR0B-5dNqpWgZeUJjUhJcTw=s256-rw) · Jio Platforms Limited
- [HiBrowser](https://play-lh.googleusercontent.com/fxquzH94BIFwRCPTOJLhfBoUm3XbaL8S5JFkAO6YTK408DNZfgBeerAi1hnWuJthQAX506rh39ZwDyqUWLYSXKk=s256) · Hisense Group

## Automotive artwork

Local car outlines identify platforms. Store icons identify the browser, without asserting that every dashboard displays the same launcher artwork.

- [Chrome for cars](https://play-lh.googleusercontent.com/gbkzfC3R1fXcGR4Uag1uRSN_123Tpo_KxhVZFLFCatmthFuO1bzPczUomFtxI42YYEQMJeAaZuIFVrTF58gZYg=s256) · Google · Google Play Chrome product icon. The listing covers multiple device types.
- [Vivaldi Automotive](https://play-lh.googleusercontent.com/Mqe42B_EQQyjjCgonEYQgcFfsIoNoh4Qab33lrqKtjmnOW9kphTwoFba1Cm9mMCj4xyC2DghYB6k3razq4Rt=s256) · Vivaldi Technologies · Vivaldi Browser on Automotive Google Play listing.
- [Tesla Web Browser](https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/c7/f2/b9/c7f2b952-d7a8-3b98-e544-43d31a06304a/ProdAppIcon-0-0-1x_U007epad-0-1-0-0-85-220.png/256x256bb.png) · Tesla · Tesla manufacturer artwork from the official mobile app. The car browser icon remains unverified.
- [Mercedes-Benz MBUX Browser](https://assets.oneweb.mercedes-benz.com/global/1.22.0/favicon/apple-touch-icon.png) · Mercedes-Benz · Official Mercedes-Benz touch icon for the manufacturer. A separate EQB browser mark remains unverified.
- [BMW ConnectedDrive Internet (2008)](https://www.bmw.com/favicon.ico) · BMW · BMW corporate favicon identifies the manufacturer. It does not reproduce the 2008 user interface.

## Console browsers

Local controller and handheld outlines indicate the console type. Sony manual artwork retains its source dimensions. GIFs are stored as static PNGs. Xbox records reuse the existing Microsoft browser family marks. Nintendo DS uses official package artwork. DSi and Wii use the original Japanese wordmarks. The two 3DS entries share Nintendo’s family icon.

- [PlayStation 4 Internet Browser](https://manuals.playstation.net/document/imgps4/icon_browser.png) · Sony Interactive Entertainment · PS4 Internet Browser icon from the official guide.
- [PlayStation 3 Internet Browser](https://manuals.playstation.net/document/en/ps3/current/imgs/cat_0051.gif) · Sony Interactive Entertainment · Internet Browser heading icon from the PS3 Network guide. Static PNG conversion.
- [PSP Internet Browser](https://manuals.playstation.net/document/en/psp/current/img/cmn/in_browser.gif) · Sony Interactive Entertainment · PSP manual browser glyph. Static PNG conversion.
- [PlayStation Vita Browser](https://manuals.playstation.net/document/imgpsvita/icon_menu_browser.png) · Sony Interactive Entertainment · Browser application icon from the Vita guide.
- [Microsoft Edge for Xbox](https://www.npmjs.com/package/@browser-logos/edge/v/2.0.7) · Microsoft · Microsoft Edge family mark. Exact console tile unverified.
- [Internet Explorer for Xbox 360](https://raw.githubusercontent.com/alrra/browser-logos/58881b84c4d73adc03c06fa2c275a7abee02d935/src/archive/internet-explorer_9-11/internet-explorer_9-11_128x128.png) · Microsoft · Internet Explorer family mark. It does not identify the console engine version.
- [Nintendo DS Browser](https://www.nintendo.com/eu/media/images/migration/games_7/packshot/nintendods_1/other_11/nintendo_ds_browser.png) · Nintendo · Nintendo UK product pack artwork. A separate launcher icon remains unverified.
- [Nintendo DSi Browser](https://www.nintendo.co.jp/ds/dsiware/hngj/img/mainvisual_logo_browser.gif) · Nintendo · Nintendo DSi Browser Japanese product logo. Static PNG conversion.
- [Wii Internet Channel](https://www.nintendo.co.jp/wii/features/internet/img/title.gif) · Nintendo · Japanese Internet Channel title from Nintendo. Static PNG conversion.
- [Nintendo 3DS Internet Browser](https://www.nintendo.co.jp/hardware/3dsseries/common/img/icon_browser.png) · Nintendo · Official 3DS family browser icon from Nintendo.
- [New Nintendo 3DS Internet Browser](https://www.nintendo.co.jp/hardware/3dsseries/common/img/icon_browser.png) · Nintendo · Nintendo uses one icon on the shared 3DS family browser page.
- [Wii U Internet Browser](https://www.nintendo.co.jp/hardware/wiiu/common/img/icon_internetbrowser.png) · Nintendo · Nintendo Wii U browser menu icon from the Japanese hardware guide.

## VR / AR Browsers

The headset outline identifies a platform. The following product marks are stored locally.

- [Firefox Reality](https://raw.githubusercontent.com/MozillaReality/FirefoxReality/bc6f43f64e241ebe737778f8327c2dd6375ed507/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png) · Mozilla · Original launcher PNG from Mozilla’s archived repository.
- [Wolvic](https://raw.githubusercontent.com/Igalia/wolvic/369342fd397be45e6def3015bb7ef6fc9f44835f/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png) · Igalia · Original launcher PNG from Igalia’s repository.
- [Meta Quest Browser](https://www.meta.com/experiences/browser/1916519981771802/) · Meta · Square crop of the browser mark in Meta Store product artwork.
- [Safari for Apple Vision Pro](https://ipcdn-web.apple.com/assets/v2/web/65bb36e6-cce0-4492-aeea-5fd1f4bafe8f) · Apple · Safari app icon from the Apple Vision Pro user guide.
- [Microsoft Edge for HoloLens 2](https://www.npmjs.com/package/@browser-logos/edge/v/2.0.7) · Microsoft · Higher-resolution Edge family mark matching the HoloLens guide.

## E-Reader Browsers

The local reader outline represents the platform. Product-specific and family artwork are identified below.

- [Kindle Paperwhite Experimental Browser](https://kindle.s3.amazonaws.com/UserGuide/Paperwhite/Kindle_Paperwhite_User_Guide_enUS.pdf) · Amazon · Kindle reading silhouette from the guide cover. Family artwork, not a browser launcher.
- [Kobo Web Browser](https://help.kobo.com/hc/theming_assets/01M002V169X37H3Z0MMHDRD4ZG) · Rakuten Kobo · Kobo wordmark from the Rakuten Kobo help centre header. Identifies the device family.
- [Sony Reader Browser (PRS-T2)](https://helpguide.sony.net/gbmig/44458041/v1/eng/partimages/01_touch_a0080.png) · Sony · Original Browser tile cropped from the PRS-T2 Applications screen.
- [PocketBook Browser (Verse Pro)](https://support.pocketbook-int.com/fw/634/u/6.9.850/manual/User_Manual_Verse_Pro_EN.pdf) · PocketBook · Browser globe extracted from the Verse Pro manual, page 31.
- [BOOX NeoBrowser](https://shop.boox.com/cdn/shop/files/20260914-111450_192x192.png?v=1789456560) · BOOX · Official BOOX store mark. Device brand only.

## Smart Display Browsers

A local display outline identifies the device platform. Artwork sources and scope follow.

- [Amazon Silk for Echo Show](https://raw.githubusercontent.com/alrra/browser-logos/58881b84c4d73adc03c06fa2c275a7abee02d935/src/silk/silk_128x128.png) · Amazon · Amazon Internet family artwork. Exact Echo Show tile unverified.
- [Firefox for Echo Show](https://raw.githubusercontent.com/mozilla-mobile/firefox-echo-show/0714ef714c8fec633a4f7ff79236d384e891727c/app/src/main/res/mipmap-xxhdpi/ic_launcher.png) · Mozilla · Main launcher icon from the archived Firefox for Echo Show source tree.
- [Google Assistant Smart Display Web Access](https://www.gstatic.com/images/branding/product/2x/assistant_96dp.png) · Google · Google Assistant service mark. No separate browser icon established.
- [Samsung Family Hub Internet](https://images.samsung.com/is/image/samsung/assets/us/explore/family-hub/features/mobile/7e-Samsung-Family-Hub-Features-Mobile-Asset.png?$140_140_PNG$) · Samsung · Internet app icon from the US Family Hub feature list.
- [LG StanbyME Web Browser](https://www.lg.com/favicon.ico) · LG · LG corporate mark. A separate StanbyME browser tile remains unverified.
- [Yandex Station Duo Max](https://cdn-viewer.diplodoc.com/docs-assets/alice/rev/r22885902/ru/station/_assets/screen-station-duo-max/icons/browser.svg) · Yandex · Original browser icon from the Station Duo Max guide, rendered as a static PNG.

## Single-Board Computer Browsers

The board outline identifies an OS environment. These entries reuse the verified local upstream browser marks. Desktop themes and historical package icons may differ.

- [Chromium on Raspberry Pi OS](https://www.npmjs.com/package/@browser-logos/chromium/v/2.0.1) · Chromium Project · Chromium project mark.
- [Firefox on Raspberry Pi OS](https://www.npmjs.com/package/@browser-logos/firefox/v/3.0.10) · Mozilla · Mozilla Firefox product mark.
- [Epiphany on Raspbian](https://raw.githubusercontent.com/alrra/browser-logos/58881b84c4d73adc03c06fa2c275a7abee02d935/src/web/web_128x128.png) · GNOME · GNOME Web family mark for the historical port.
- [Chromium on Armbian Debian](https://www.npmjs.com/package/@browser-logos/chromium/v/2.0.1) · Chromium Project · Chromium project mark.
- [Firefox ESR on Armbian Debian](https://www.npmjs.com/package/@browser-logos/firefox/v/3.0.10) · Mozilla · Firefox family mark for the ESR package.
- [GNOME Web on Armbian Ubuntu](https://raw.githubusercontent.com/alrra/browser-logos/58881b84c4d73adc03c06fa2c275a7abee02d935/src/web/web_128x128.png) · GNOME · GNOME Web product mark.
- [Chromium on DietPi](https://www.npmjs.com/package/@browser-logos/chromium/v/2.0.1) · Chromium Project · Chromium project mark.
- [Firefox on DietPi](https://www.npmjs.com/package/@browser-logos/firefox/v/3.0.10) · Mozilla · Firefox product mark. Exact package channel remains unverified.

## Handheld Device Browsers

The handheld outline identifies a platform. Steam Deck profiles reuse local browser marks. A custom Steam library shortcut can have different artwork.

- [Firefox on Steam Deck](https://www.npmjs.com/package/@browser-logos/firefox/v/3.0.10) · Mozilla · Firefox desktop mark.
- [Google Chrome on Steam Deck](https://www.npmjs.com/package/@browser-logos/chrome/v/2.0.0) · Google · Chrome desktop mark.
- [Microsoft Edge on Steam Deck](https://www.npmjs.com/package/@browser-logos/edge/v/2.0.7) · Microsoft · Edge desktop mark.
- [Zebra Enterprise Browser](https://play-lh.googleusercontent.com/hnsjqnsJRcJIhU6KeNSPc58RUDeojd8ZVJnjZzrJY-DSoBvLC-nw615AJwcwMa96kMiJLknEtm5FwnUzF-pY3w=s192) · Zebra Technologies · Google Play listing for com.zebra.mdna.enterprisebrowser.
- [Datalogic Enterprise Browser](https://datalogic.github.io/img/homepage/home-browser.svg) · Datalogic · Official Enterprise Browser icon from the Datalogic technical documentation index.
- [Honeywell Enterprise Browser](https://automation.honeywell.com/content/dam/honeywell-edam/sps/ppr/en-us/public/products/mobile-computers/common/documents2/sps-ppr-935-098.pdf) · Honeywell · Embedded Enterprise Browser icon from the Android user guide, printed page 8.
- [Ivanti Velocity Web Client](https://play-lh.googleusercontent.com/jdmVm41_sQurZRREcNrv6yafRiFxiXl_FcOrVOklpthE7RmCZZAwAZWjYgdqCq9MlhoSMTeIsCrQGvDrO4xs1g=s192) · Ivanti · Velocity application icon from Google Play, package com.wavelink.velocity.

## Microcontroller Browsers

The chip outline represents the platform. The following notes distinguish launcher artwork, project screenshots and board branding.

- [PIP Micro Web Browser](https://cdn.arduino.cc/header-footer/prod/assets/favicon-arduino/favicon.ico) · Chris Anderson · Arduino platform mark. A separate PIP logo is unverified.
- [PaperWeb](https://raw.githubusercontent.com/Artem76228/PaperWeb/94e4762fab9d795dbd0764144a47d0294e92e5db/paper_3526119.bmp) · Artem76228 · Standalone browser screenshot from the v1.3.0 README. Static BMP converted to PNG.
- [PaperOS Browser](https://raw.githubusercontent.com/Artem76228/PaperOS/9f021cfb0bf45be5c5cafd9822a5675cbee443e9/PaperOS_photos/20260723_124152.jpg) · Artem76228 · PaperWeb launcher tile extracted from the official PaperOS desktop photo.
- [Babe32](https://raw.githubusercontent.com/alunmorris/babe32-ESP32-web-browser-for-cheap-black-display/c427ecd4186af3325cc7305a236aaad18e053753/src/images/Babe32on-black159x290.jpg) · alunmorris · Babe32 splash artwork from the project image directory, converted to PNG.
- [Microbrowser](https://raw.githubusercontent.com/leopck/microbrowser/05ca594660c1a850fdfe40625ffede7be6182afe/docs/screenshots/web-reader.png) · leopck · Reader screenshot from the project documentation, captured in QEMU.
- [Tab5 Web Display](https://raw.githubusercontent.com/yejun/tab5-web-display/b9bfd23c9dfe1283ddefef9b341523156d56437e/docs/home.png) · yejun · Home launcher screenshot from the project README, shown as a thumbnail.

## Kiosk Browsers

- [Fully Kiosk Browser & Lockdown](https://play-lh.googleusercontent.com/L2wK19gzxnI5Jf7eja4tx-ywxbc-Lef40WcufBjRf0c5ivtYzlKd_BcsOzDgbCMa4LnYaxfjvqDssRawpUw7WQ=s192) · Fully Factory GmbH · Google Play icon for de.ozerov.fully.
- [Kiosk Browser Lockdown](https://play-lh.googleusercontent.com/M09MaSddz2EPOSAB_Yqm0W01K2YkC_e3xdCGWYzDQpOBFtNag9TvhInBZ3tYVow2uDO-t2BGeYR5IQlIgTSq2Q=s192) · ProCo IT · Google Play icon for com.procoit.kioskbrowser.
- [Kiosk Pro Lite](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ae/74/eb/ae74ebe2-a0f6-d152-c298-15a873c00bc1/Placeholder.mill/200x200Icon.ApSiOS01-75.webp) · Kiosk Group, Inc. · Apple App Store icon for Lite, ID 409906264.
- [Microsoft Edge kiosk mode](https://www.npmjs.com/package/@browser-logos/edge/v/2.0.7) · Microsoft · Microsoft Edge product mark for its Windows kiosk mode.
- [Firefox kiosk mode](https://www.npmjs.com/package/@browser-logos/firefox/v/3.0.10) · Mozilla · Firefox product mark for its desktop kiosk mode.
- [ChromeOS web kiosk](https://www.npmjs.com/package/@browser-logos/chrome/v/2.0.0) · Google · Chrome browser mark for managed ChromeOS web kiosks. Individual sites may supply different artwork.

- [Porteus Kiosk](https://porteus-kiosk.org/css/images/logo@2x.png) · Porteus Solutions · Official high-resolution wordmark. The card displays the emblem on its left.

- [iCab kiosk mode for Mac](https://www.icab.de/img/iCab4Logo.png) · Alexander Clauss · Original iCab for Mac product icon. The kiosk setting uses the same browser.

- [SiteKiosk Online](https://www.sitekiosk.com/wp-content/themes/sitekiosk/apple-touch-icon.png) · SiteKiosk · SiteKiosk touch icon from the official product site.

- [KioWare](https://play-lh.googleusercontent.com/2DKB8XkvI2vv8-sqBHnbu2wFNTd5uhO8e5vcbNTEBvTdMJPuaRlXdYWnz49_kJ3ISfKEA9860AB4jlIpyvDhkFQ=s192) · KioWare · KioWare for Android icon from Google Play. Other client artwork may differ.

- [SureFox Kiosk Browser](https://play-lh.googleusercontent.com/uRVFgTzoZhH9srlxki4eExT-enDHu9cwq7qFIWCD7LAgifgY3k6pAxXJGM5MyukXmEGRBjjFi1kc8gbUhHoR9eE=s192) · 42Gears Mobility Systems · SureFox Android application icon from the 42Gears Google Play listing.

- [SiteKiosk Classic](https://www.sitekiosk.com/eu/sitekiosk-classic-android-version-history/) · SiteKiosk · Original Android 2.11 build 8554 launcher icon, res/Cn.png (192 × 192). Windows artwork may differ.
  The vendor archive links to `https://www.sitekiosk.com/download/SiteKiosk.apk`. The reviewed APK (SHA-256 `b3095223472dbf267dd748e87127c8d7f90cf12162747256ce33848f545dbd30`) identifies `com.sitekiosk.android.full`. Its application icon reference `0x7f070050` resolves to `launch_sitekiosk_ico`. The local image is the unmodified 640 dpi resource.

- [KioWare Classic for Windows](https://www.kioware.com/kwwmedia/newsmedia/CLASSIC_7.6.0_200px.png) · Analytical Design Solutions, Inc. · Original Classic 7.6.0 release badge from the vendor announcement. The version identifies the artwork.

- [KioWare OS for Linux](https://www.kioware.com/kwwmedia/email/KioWareOS_170px.png) · KioWare · Original KioWare OS badge from the Linux release announcement.

## Embedded Runtimes

- [Android System WebView](https://play-lh.googleusercontent.com/VEAUJxC9ppzMhFqoGgJo7sxl47lg4V2wK6oqbkbJ6f60M6gW0cvqGmWsG5hqWQhTLBruCOFgcGTh9RdXIcsW=s192) · Google · Google Play icon for com.google.android.webview.
- [GeckoView](https://mozilla.github.io/geckoview/assets/geckoview_icon_fullcolor-green.png) · Mozilla · GeckoView icon from Mozilla’s project homepage.
- [WKWebView](https://webkit.org/apple-touch-icon.png) · Apple · WebKit project mark identifying the framework behind WKWebView.
- [Microsoft Edge WebView2](https://api.nuget.org/v3-flatcontainer/microsoft.web.webview2/1.0.4443.33/icon) · Microsoft · Official WebView2 SDK package icon from Microsoft on NuGet.
- [Amazon WebView for Fire TV](https://www.amazon.com/favicon.ico) · Amazon · Amazon provider mark. A separate AWV icon remains unverified.
- [Chromium Embedded Framework (CEF)](https://avatars.githubusercontent.com/u/26285756?s=192&v=4) · CEF Project · Official chromiumembedded organization mark from GitHub.
- [Qt WebEngine](https://github.com/qt.png?size=192) · The Qt Company · Qt project mark from the official GitHub organization.
- [Electron](https://www.electronjs.org/assets/img/logo.svg) · Electron Project · Electron project logo from the official website.
- [WPE WebKit](https://wpewebkit.org/assets/img/logo-blue.svg) · WebKit Project · WPE project logo from its official site.
- [WebKitGTK](https://webkit.org/apple-touch-icon.png) · WebKitGTK Project · WebKit project mark for the GTK port. Dedicated port artwork remains unverified.
- [Ultralight](https://ultralig.ht/apple-touch-icon.png) · Ultralight · Ultralight touch icon from the official site.
- [Tauri](https://github.com/tauri-apps.png?size=192) · The Tauri Programme · Unmodified Tauri organization icon. Original designs by Alve Larsson, Daniel Thompson-Yvetot and Guillaume Chau (CC-BY-NC-ND).
- [NW.js](https://nwjs.io/img/logo.png) · NW.js Authors · Original NW.js logo from the project homepage.

TAURI is a trademark of The Tauri Programme within the Commons Conservancy. [Design credits and logo terms](https://github.com/tauri-apps/tauri#licenses) · [Trademark guidelines](https://tauri.app/about/trademark/)

## Cloud browser infrastructure
- [Browserbase](https://www.browserbase.com/favicon.svg) · Original site icon.
- [Anchor Browser](https://cdn.prod.website-files.com/68e76a236cc487333075990b/68e76a236cc487333075996a_webclip.png) · Original site icon.
- [BrowserCloud](https://browsercloud.io/favicon.svg) · Original site icon.
- [Steel](https://steel.dev/favicons/website-180.png) · Original site icon.
- [Kernel](https://www.kernel.sh/apple-touch-icon.png) · Original site icon.
- [AdsCrawl](https://www.adscrawl.net/apple-touch-icon.png) · Original site icon.
- [Remote Browser](https://remote-browser.dev/logo-mark.png) · Original site icon.
- [Lexmount Browser](https://browser.lexmount.com/apple-touch-icon.png) · Original site icon.
- [HeadlessBrowserAPI](https://headlessbrowserapi.com/wp-content/uploads/2021/01/cropped-headlessbrowserapi-192x192.jpg) · Official 192 by 192 JPEG icon converted to PNG without resizing.
- [StealthBrowser](https://www.stealthbrowser.cloud/icon.svg?48533f3d2620b63e) · Original site icon.
- [Surfsky](https://surfsky.io/apple-touch-icon.png) · Original site icon.
- [Scrapeless](https://www.scrapeless.com/favicon.ico) · Original site icon.

## AI browser agents
- [Browser Use](https://browser-use.com/apple-touch-icon.png) · Original official site icon for identification.
- [Browser Use Cloud](https://cloud.browser-use.com/favicon.ico) · Original official site icon for identification.
- [Stagehand](https://www.stagehand.dev/apple-icon.png?apple-icon.3_vqjztxzz_km.png) · Original official site icon for identification.
- [Notte](https://www.notte.cc/favicons/apple-touch-icon.png) · Original official site icon for identification.
- [ClawEngine.ai](https://clawengine.ai/apple-touch-icon.png) · Original official site icon for identification.

## Crawling and parsing tools
- [Crawl4AI](https://crawl4ai.com/apple-touch-icon.png) · UncleCode · Original artwork for identification.
- [Scrapling](https://scrapling.readthedocs.io/en/latest/assets/logo.png) · D4Vinci · Original artwork for identification.
- [Crawlee for Python](https://crawlee.dev/python/img/favicon.ico) · Apify · Original artwork for identification. Official favicon served as PNG bytes under an ICO filename.
- [DrissionPage](https://www.drissionpage.cn/img/color_logo.png) · g1879 · Original artwork for identification.
- [feapder](https://markdown-media.oss-cn-beijing.aliyuncs.com/2021/02/08/feapder.png) · Boris-code · Original artwork for identification.
- [selectolax](https://selectolax.readthedocs.io/en/latest/_static/logo.png) · rushter · Original artwork for identification.
- [jsoup](https://jsoup.org/favicon@0nJgOf.ico) · jhy · Original artwork for identification. Official favicon served as PNG bytes under an ICO filename.
- [Nokogiri](https://nokogiri.org/images/nokogiri-serif-black.png) · Sparkle Motion · Original artwork for identification.

## Website screenshots and rendering

- [ApiFlash](https://apiflash.com/static/favicons/apple-touch-icon.png) · ApiFlash · Original site icon for identification.
- [Screenshot Machine](https://www.screenshotmachine.com/assets/img/favicon.png) · Devtica s.r.o. · Original site icon for identification.
- [ScreenshotAPI.to](https://screenshotapi.to/apple-icon) · ScreenshotAPI.to · Original site icon for identification.
- [Screenshotlayer](https://screenshotlayer.com/images/icons/screenshotlayer_icon.png) · APILayer · Original site icon for identification.
- [ScreenshotOne](https://screenshotone.com/apple-touch-icon.png) · ScreenshotOne · Original site icon for identification.
- [ScreenshotAPI.net](https://www.screenshotapi.net/icons/apple-touch-icon.png) · ScreenshotAPI.net · Original site icon for identification.

## Visual extraction and web data APIs

- [Browse AI](https://www.browse.ai/apple-touch-icon.png) · Browse AI · Official site icon for identification.
- [Axiom.ai](https://axiom.ai/favicon.ico) · Axiom.ai · Official site icon for identification.
- [Octoparse](https://www.octoparse.com/favicon.ico?v1) · Octoparse · Official site icon for identification.
- [ParseHub](https://www.parsehub.com/static/images/phmini2.png) · ParseHub · Official site icon for identification.
- [Zyte API](https://www.zyte.com/apple-touch-icon.png?v=2) · Zyte · Official site icon for identification.
- [Jina Reader](https://jina.ai/icons/favicon-128x128.png) · Jina AI · Official site icon for identification.
- [Context.dev](https://context.dev/favicon.ico) · Context.dev · Official site icon for identification.
- [Diffbot Extract](https://www.diffbot.com/favicon-192.png) · Diffbot · Official site icon for identification.
- [Tavily](https://tavily.com/apple-icon.png?apple-icon.2rsjznomrsf77.png) · Tavily · Official site icon for identification.
- [ScrapeGraphAI API](https://scrapegraphai.com/favicon.ico?favicon.0sqya9o46_nfp.ico) · ScrapeGraphAI · Official site icon for identification.
- [Kadoa](https://www.kadoa.com/favicon/favicon.svg?light) · Kadoa · Official site icon for identification.
- [Web Scraper Cloud](https://webscraper.io/logo-icon.png) · Web Scraper · Official site icon for identification.
- [Crawlbase](https://crawlbase.com/assets/images/favicon-apple-180-18242c289e.png) · Crawlbase · Official site icon for identification.
- [Gaffa](https://gaffa.dev/favicon.ico) · Gaffa · Official site icon for identification.
- [GcrawlAI](https://gcrawlai.com/assets/favicon.png) · GcrawlAI · Official site icon for identification.
- [HasData](https://hasdata.com/favicon.ico) · HasData · Official site icon for identification.
- [Houyi Collector](https://www.houyicaiji.com/wp-content/themes/twentyseventeen/assets/images/home_icon_cn.png?v=1) · Houyi · Left emblem of the original Houyi wordmark displayed using CSS.
- [Keydatas](https://hcdn2.keydatas.com/img/favicon.ico) · Keydatas · Official site icon for identification.
- [Locoy](https://www.locoy.com/favicon.ico) · Locoy · Official site icon for identification.
- [Nimble](https://cdn.prod.website-files.com/699c65d475d592ff4cf972a8/69a6e7d7b99b10c3a2130733_Group%202147257030%20%283%29.png) · Nimble · Official site icon for identification.
- [Olostep](https://www.olostep.com/images/webclip.png) · Olostep · Official site icon for identification.
- [Parse (parse.bot)](https://parse.bot/favicon.ico) · Parse · Official site icon for identification.
- [Scrape.do](https://scrape.do/favicon.ico) · Scrape.do · Official site icon for identification.
- [ScrapeBadger](https://scrapebadger.com/favicon-192x192.png) · ScrapeBadger · Official site icon for identification.
- [ScraperAPI](https://www.scraperapi.com/wp-content/uploads/favicon-512x512-1-150x150.png) · ScraperAPI · Official site icon for identification.
- [Scrapfly](https://cdn.scrapfly.io/0.1.2548/www/public/favicon.ico?version=0.1.2548) · Scrapfly · Official site icon for identification.
- [ScrapingAnt](https://scrapingant.com/images/webclip.png) · ScrapingAnt · Official site icon for identification.
- [ScrapingBee](https://www.scrapingbee.com/images/favico.png) · ScrapingBee · Official site icon for identification.
- [Scrapingdog](https://www.scrapingdog.com/apple-touch-icon.png) · Scrapingdog · Official site icon for identification.
- [Spider Cloud](https://spider.cloud/apple-touch-icon.png) · Spider · Official site icon for identification.
- [WebCrawlerAPI](https://webcrawlerapi.com/favicon.png) · WebCrawlerAPI · Official site icon for identification.
- [WebScrapingAPI](https://www.webscrapingapi.com/favicon.ico?fd00a0ff5afd0263) · WebScrapingAPI · Official site icon for identification.
- [ZenRows](https://www.zenrows.com/_assets/favicon.svg?v=5) · ZenRows · Official site icon for identification.

## HTTP and data processing

- [HTTPX](https://raw.githubusercontent.com/encode/httpx/master/docs/img/butterfly.png) · Encode · Butterfly artwork from the official HTTPX documentation.
- [aiohttp](https://docs.aiohttp.org/en/stable/_static/aiohttp-plain.svg) · aio-libs · Official aiohttp documentation logo.
- [curl](https://curl.se/logo/curl-symbol.svg) · curl project · Official curl symbol.
- [jq](https://jqlang.org/icon.png) · jq project · Official jq touch icon.

### Search icons reviewed in 1.89.0

The [Bing manifest](https://www.bing.com/manifest.json) lists the 144 × 144 touch icon.
[Mojeek](https://www.mojeek.com/logos/) provides the 156 × 96 linking image.
Both files are unchanged and identify the respective services. The source registry records the exact URLs and hashes. No general redistribution license is implied.

## Standalone browser expansion

The BSD platform badge is an original terminal pictogram for the OS family. It represents no specific BSD distribution. Dillo, Luakit, Vieb, Thorium and Ghostery use pinned project files. Browsh, Responsively App and IronFox use publisher touch icons. See the registry for individual URLs and checksums.

Camino and Cốc Cốc use unmodified marks from the pinned Browser Logos archive and collection respectively. Island, Wavebox, NAVER Whale, Opera Mini, Dolphin Browser and Puffin use publisher site icons. The Dolphin icon is specific to Android.

The 30 extension icons introduced in 1.95.0 use the largest PNG supplied by each Firefox Add-ons listing. The registry pins each image URL and SHA-256. The mark identifies the extension across reviewed hosts.

Version 1.96.0 uses original project site icons and project account marks. BrowserGym, Chrome DevTools MCP, the Playwright binding, Selenium Grid, Cloudflare Browser Run, BrowserStack Automate, Sauce Labs Selenium and Vitest Browser Mode use provider or parent marks. Their metadata preserves this distinction.

The Robot Framework Browser SVG has trailing spaces removed. Its shapes and colors are unchanged.

Publication marks identify a venue or source. Papers from the same venue share one file. The PET Symposium avatar comes from the [official account](https://infosec.exchange/@PET_Symposium) linked from the [proceedings](https://petsymposium.org/popets/2026/). W3C, USENIX, RFC Editor and the NIST index use their original site icons. The NIST mark identifies the hosting index only.

Google Research source pages use the official 128 px Google mark already reviewed for the catalog. The mark identifies the index, not the paper authors or conference.

The six directory marks in `assets/discovery/` identify sources. Their original URLs and SHA-256 digests are recorded in `data/discovery/directories.json`. Product artwork uses the separate icon registry. Rich Results Test uses the Search Console mark and MarkItDown MCP uses Microsoft's account image.

SLSA and Sigstore use the official project account images. The Sigstore mark identifies the parent project of Cosign. See the icon registry for source URLs and digests.

The database download links identify formats with the original [SQLite banner](https://sqlite.org/images/sqlite370_banner.svg) and [JSON logo](https://www.json.org/img/json160.gif). Both images are local, static and unmodified. The projects do not endorse this catalog.

Brave, Waterfox, Onion Browser and Vieb use the unmodified SVG marks from their official sites. The registry records the URLs and hashes. Static SVG checks accept positive integer pixel dimensions and reject active or external content.

The [Brave mark](https://brave.com/static-assets/images/brave-logo-sans-text.svg) from Brave Software and the [Waterfox favicon](https://www.waterfox.net/favicons/favicon.svg) from Waterfox are unmodified product identifiers. The respective owners retain their rights. The project license does not cover these marks. Comparison downloads contain text and links. Printed views retain the product identifiers.

The [qutebrowser project logo](https://qutebrowser.org/icons/qutebrowser.svg) identifies the browser. Only the Inkscape named view and empty descriptive RDF metadata were removed. The visible paths and colors are unchanged. Original file SHA-256: `03bf311c4cf21a492b03cd7bb767ca227fc772561b76c4154e19f664edaab036`.

The [Min browser mark](https://minbrowser.org/splash/logo.png) is the unmodified 256 px PNG from the Min project website. It identifies the product and remains subject to the owner’s rights.

The install icons and Apple touch icon render the project’s own globe from `web/brand.svg` with a pale background. Run `node scripts/app-icons.mjs` to reproduce the PNGs. The maskable version adds safe space for platform crops.

The [Vivaldi site icon](https://vivaldi.com/wp-content/uploads/cropped-favicon-192x192.png) is the unmodified 192 px project mark used for identification. The flags for Iceland, Ireland and Sweden come from [flag-icons 7.3.2](https://github.com/lipis/flag-icons/tree/v7.3.2/flags/4x3) by Panayiotis Lipiridis under the [existing MIT notice](assets/flags/LICENSE.txt).

### Browser World Map

Made with [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) public domain data. The local SVG paths use [1:110m Admin 0 countries, release 5.1.2](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_110m_admin_0_countries.geojson). Run `python -m scripts.world_map /path/to/ne_110m_admin_0_countries.geojson` with that exact file. The converter verifies its digest and projects polygons and label points to a local equirectangular grid. Boundaries follow this dataset and do not express a political position.

The unmodified [Chromium project PNG](https://raw.githubusercontent.com/chromium/chromium/main/chrome/app/theme/chromium/product_logo_256.png) and [KDE Falkon SVG](https://apps.kde.org/app-icons/org.kde.falkon.svg) identify the respective products. Their owners retain all rights to the marks.

## Organization icons · 2026-12-31

Unmodified site icons identify the linked organizations. Trademarks remain with their respective owners. These assets are outside the project license. The Mozilla site mark identifies the corporate profile within the Mozilla brand.

- [google.ico](https://www.google.com/favicon.ico)
- [mozilla-corporation.png](https://www.mozilla.org/media/img/favicons/mozilla/apple-touch-icon.05aa000f6748.png)
- [browser-company.png](https://www.thebrowser.company/favicon-96x96.png)
- [apple.ico](https://www.apple.com/favicon.ico)
- [mozilla-foundation.png](https://www.mozillafoundation.org/favicon.ico)
- [atlassian.ico](https://www.atlassian.com/favicon.ico)
- [microsoft.ico](https://www.microsoft.com/favicon.ico?v2)
