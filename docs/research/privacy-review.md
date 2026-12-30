# Catalog privacy review

Snapshot of 546 records on 30 December 2026. See the open questions below for pending privacy checks. The ten new editorial precautions describe provenance and support risks, without new behavioral measurements. Each row describes a catalog entry. Several entries refer to the same software family. Counts measure coverage, not the prevalence of spyware.

## Findings worth checking first

- [Falkon](privacy-advisories.md#falkon) — check which password backend is actually active.
- [Lunascape on iOS](privacy-advisories.md#lunascape) — compare the developer’s App Store tracking label with its product description.
- [ClearURLs](privacy-advisories.md#clearurls) — optional logging can retain query strings removed from the cleaned URL.
- [Blood Browser](privacy-advisories.md#blood-browser) — confirm which endpoint sees model-assisted tasks.
- [Nook](privacy-advisories.md#nook-browser) — distinguish the development branch from a signed build.

## Evidence standard

We screened catalog descriptions and reviewed public documentation, privacy notices, maintainer advisories and independent reports where available. In the second pass we revisited 69 pending resources. That pass added 66 notices. A third pass covered [PeekVoya’s lookup policy](privacy-advisories.md#peekvoya), the [Fedora 44 IceCat package](privacy-advisories.md#gnu-icecat) and [SRWare Iron for Linux](privacy-advisories.md#srware-iron). These notices cover documented behavior, including optional features. We found no basis in this pass to classify a new product as spyware. We did not run product binaries, inspect private user data or measure network traffic. Some product pages were unavailable. A primary link identifies the resource and does not certify its availability.

1. Match the publisher, package, platform and feature. Do not inherit a finding from a similarly named project.
2. Separate a published policy from a measured finding. Preserve fixes and disputed scope. A documented transfer can be legitimate.
3. Follow each linked notice to the underlying evidence. Check current release settings before making a deployment decision.

| Result | Records |
| --- | ---: |
| Access or retention | 53 |
| Data transfer | 44 |
| Reference | 75 |
| Telemetry or logs | 26 |
| Scope limitation | 24 |
| Component | 31 |
| Historical finding | 12 |
| Sensitive use warning | 13 |
| Open question | 268 |

**Sensitive use warning** is an editorial recommendation. **Historical finding** includes corrected defects and prior measurements. **Scope limitation** describes trust boundaries or product lifecycle. Other linked notices describe specific data handling. One main label is shown per record. Open questions and source gaps need further research. References and components are separated because applying a browser verdict to them would be misleading.

[Advisories and sources](privacy-advisories.md) · [Review queue](https://github.com/bormaxi8080/browsers-antidetect/blob/main/TODO.md#catalog-privacy-review-queue)

## Browsers

| Entry and primary link | Review result | Evidence or remaining question |
| --- | --- | --- |
| [Dillo](https://dillo-browser.github.io/) | Open question | Which cookie settings and cache paths apply to each distribution? |
| [Luakit](https://luakit.github.io/) | Open question | Which WebKit data stores are shared across windows and Lua configurations? |
| [Browsh](https://www.brow.sh/docs/introduction/) | Open question | What page data remains in the Firefox profile after a terminal session? |
| [Vieb](https://vieb.dev/) | Open question | How do configured containers separate cookies and local storage? |
| [Responsively App](https://responsively.app/) | Open question | Do mirrored viewports share authentication cookies and browser storage? |
| [Thorium](https://github.com/Alex313031/thorium) | Open question | Which upstream services are enabled by default in Linux packages? |
| [IronFox](https://ironfoxoss.org/) | Open question | How do optional sync and push services affect network requests? |
| [Ghostery Desktop Browser](https://github.com/ghostery/user-agent-desktop) | Open question | Which profile data can users export before migrating to Firefox? |
| [Camino](https://caminobrowser.org/blog/2013/) | Open question | What data remained in legacy profiles after migration to another browser? |
| [Island Enterprise Browser](https://www.island.io/product/enterprise-browser) | Open question | What session metadata can administrators collect under each policy? |
| [Wavebox](https://wavebox.io/platform) | Open question | Which account state crosses the boundary between spaces? |
| [Cốc Cốc](https://coccoc.com/en) | Open question | Which search suggestions and typing data leave a desktop profile? |
| [NAVER Whale](https://whale.naver.com/en/) | Open question | How does Dual Tab handle shared cookies and account sign-in? |
| [Opera Mini](https://www.opera.com/browsers/opera-mini) | Open question | Which page content is processed remotely under each data-saving mode? |
| [Dolphin Browser](https://dolphin.com/) | Open question | What data does the gesture feature retain on the device? |
| [Puffin Cloud Browser](https://play.google.com/store/apps/details?id=com.cloudmosa.puffinCloudBrowser) | Open question | Which navigation and session records are retained by the remote renderer? |
| [SingleFile](https://addons.mozilla.org/en-US/firefox/addon/single-file/) | Open question | Which embedded account details survive export? |
| [Save Page WE](https://addons.mozilla.org/en-US/firefox/addon/save-page-we/) | Open question | Which embedded resources remain remote after saving? |
| [WebScrapBook](https://addons.mozilla.org/en-US/firefox/addon/webscrapbook/) | Open question | What credentials and metadata accompany a server upload? |
| [Copyfish](https://addons.mozilla.org/en-US/firefox/addon/copyfish-ocr-software/) | Open question | Where is each OCR request processed? |
| [FireShot](https://addons.mozilla.org/en-US/firefox/addon/fireshot/) | Open question | Which export options send captures off the device? |
| [Exif Viewer](https://addons.mozilla.org/en-US/firefox/addon/exif-viewer/) | Open question | Does inspecting a remote image trigger a second download? |
| [Flagfox](https://addons.mozilla.org/en-US/firefox/addon/flagfox/) | Open question | Which lookups disclose the visited hostname? |
| [Privacy Badger](https://addons.mozilla.org/en-US/firefox/addon/privacy-badger17/) | Open question | What site exceptions persist after browser cleanup? |
| [Decentraleyes](https://addons.mozilla.org/en-US/firefox/addon/decentraleyes/) | Open question | Which missing libraries cause remote fallback? |
| [uBlock Origin](https://addons.mozilla.org/en-US/firefox/addon/ublock-origin/) | Open question | What data accompanies filter list updates? |
| [Firefox Multi-Account Containers](https://addons.mozilla.org/en-US/firefox/addon/multi-account-containers/) | Open question | Which container settings sync between devices? |
| [Facebook Container](https://addons.mozilla.org/en-US/firefox/addon/facebook-container/) | Open question | What happens when account links cross container boundaries? |
| [Dark Reader](https://addons.mozilla.org/en-US/firefox/addon/darkreader/) | Open question | How are per-site settings synchronized? |
| [WAVE Evaluation Tool](https://addons.mozilla.org/en-US/firefox/addon/wave-accessibility-tool/) | Open question | Which evaluation modes transmit page URLs? |
| [Read Aloud](https://addons.mozilla.org/en-US/firefox/addon/read-aloud/) | Open question | Which voices process text remotely? |
| [Web Developer](https://addons.mozilla.org/en-US/firefox/addon/web-developer/) | Open question | Which tools submit page data to validators? |
| [React Developer Tools](https://addons.mozilla.org/en-US/firefox/addon/react-devtools/) | Open question | What component data appears in saved profiles? |
| [Vue.js devtools](https://addons.mozilla.org/en-US/firefox/addon/vue-js-devtools/) | Open question | What state is included in exported debugging sessions? |
| [Redux DevTools](https://addons.mozilla.org/en-US/firefox/addon/reduxdevtools/) | Open question | Are action payloads redacted from exports? |
| [Stylus](https://addons.mozilla.org/en-US/firefox/addon/styl-us/) | Open question | Which update checks reveal installed styles? |
| [Simple Translate](https://addons.mozilla.org/en-US/firefox/addon/simple-translate/) | Open question | Which service receives each text selection? |
| [To Google Translate](https://addons.mozilla.org/en-US/firefox/addon/to-google-translate/) | Open question | What page context accompanies the selected text? |
| [Tab Session Manager](https://addons.mozilla.org/en-US/firefox/addon/tab-session-manager/) | Open question | Which session details are included in cloud backups? |
| [OneTab](https://addons.mozilla.org/en-US/firefox/addon/onetab/) | Open question | How long do shared tab lists remain accessible? |
| [Tree Style Tab](https://addons.mozilla.org/en-US/firefox/addon/tree-style-tab/) | Open question | Which tree relationships persist after session cleanup? |
| [Sidebery](https://addons.mozilla.org/en-US/firefox/addon/sidebery/) | Open question | What remains in automatic snapshots after deleting a panel? |
| [Link Gopher](https://addons.mozilla.org/en-US/firefox/addon/link-gopher/) | Open question | Are private URL parameters preserved in the results? |
| [Search by Image](https://addons.mozilla.org/en-US/firefox/addon/search_by_image/) | Open question | Which providers receive a URL or the image itself? |
| [Update Scanner](https://addons.mozilla.org/en-US/firefox/addon/update-scanner/) | Open question | How long are prior page snapshots retained? |
| [PageProbe](https://addons.mozilla.org/en-US/firefox/addon/pageprobe/) | Open question | What content is included in external alerts? |
| [Cypress](https://github.com/cypress-io/cypress) | Open question | Which test artifacts are uploaded when recording is enabled? |
| [WebdriverIO](https://github.com/webdriverio/webdriverio) | Open question | What request details appear in reporter logs? |
| [Nightwatch.js](https://github.com/nightwatchjs/nightwatch) | Open question | How are screenshots retained after failed assertions? |
| [TestCafe](https://github.com/DevExpress/testcafe) | Open question | How does proxy mode affect test traffic logs? |
| [CodeceptJS](https://github.com/codeceptjs/CodeceptJS) | Open question | Which failure artifacts include page content? |
| [Appium](https://github.com/appium/appium) | Open question | Which device logs survive a driver session? |
| [Selenide](https://github.com/selenide/selenide) | Open question | Which failure reports contain page source? |
| [Watir](https://github.com/watir/watir) | Open question | What session information enters Ruby logs? |
| [Robot Framework Browser](https://github.com/MarketSquare/robotframework-browser) | Open question | Which keyword arguments appear in reports? |
| [Taiko](https://github.com/getgauge/taiko) | Open question | Does command history retain entered values? |
| [chromedp](https://github.com/chromedp/chromedp) | Open question | What data enters protocol debug logs? |
| [Rod](https://github.com/go-rod/rod) | Open question | Which trace options record page contents? |
| [Playwright for Python](https://github.com/microsoft/playwright-python) | Open question | What context data is included in trace archives? |
| [PuppeteerSharp](https://github.com/hardkoded/puppeteer-sharp) | Open question | Where does the library store downloaded browser binaries? |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Open question | What diagnostic information can reach a connected model? |
| [agent-browser](https://github.com/vercel-labs/agent-browser) | Open question | Which snapshots persist after a session ends? |
| [Midscene.js](https://github.com/web-infra-dev/midscene) | Open question | Which screenshots are sent to the chosen model? |
| [BrowserGym](https://github.com/ServiceNow/BrowserGym) | Open question | Which benchmark traces retain observations? |
| [Browser MCP](https://github.com/BrowserMCP/mcp) | Open question | How is access to existing tab content scoped? |
| [Vitest Browser Mode](https://vitest.dev/guide/browser/) | Open question | Which data is retained by browser test reporters? |
| [BrowserStack Automate](https://www.browserstack.com/docs/automate/selenium) | Open question | How long are session logs kept under each plan? |
| [Sauce Labs Selenium](https://docs.saucelabs.com/web-apps/automated-testing/selenium/) | Open question | Which test artifacts can team members download? |
| [BrowserCat](https://www.browsercat.com/docs) | Open question | What is retained after disconnecting a client? |
| [Cloudflare Browser Run](https://developers.cloudflare.com/browser-rendering/) | Open question | How long are rendered results and request logs retained? |
| [Selenium Grid](https://www.selenium.dev/documentation/grid/) | Open question | How are node profiles cleaned between sessions? |
| [Moon](https://aerokube.com/moon/latest/) | Open question | Which artifacts remain on persistent cluster volumes? |
| [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview) | Open question | Which audit artifacts retain the tested URL or page content? |
| [PageSpeed Insights](https://pagespeed.web.dev/) | Open question | How long are submitted URLs and reports available? |
| [Rich Results Test](https://search.google.com/test/rich-results) | Open question | How long does Google retain submitted code samples? |
| [Schema Markup Validator](https://validator.schema.org/) | Open question | How are pasted samples retained by the hosted validator? |
| [Nu Html Checker](https://validator.github.io/validator/) | Open question | Which local reports include source fragments? |
| [lychee](https://lychee.cli.rs/) | Open question | Which destination URLs appear in shared build logs? |
| [MarkItDown MCP](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) | Open question | Which converted file contents reach the configured model provider? |
| [Sigstore Cosign](https://docs.sigstore.dev/cosign/verifying/verify/) | Open question | Which verification modes contact remote services and what metadata do they send? |
| [Facebook In-App Browser](https://engineering.fb.com/2022/09/30/android/launching-a-new-chromium-based-webview-for-android/) | Open question | Which current builds share storage with the system browser? |
| [Instagram In-App Browser](https://help.instagram.com/1076828371437103/) | Open question | Do current iOS and Android builds handle external links and cookies differently? |
| [X In-App Browser](https://www.fastcompany.com/91425207/xs-ux-update-wants-to-save-your-links-from-social-medias-black-hole) | Open question | Which implementation handles links on each current platform? |
| [TikTok In-App Browser](https://ads.tiktok.com/resources/help/article/about-clear-cookies-and-cache-in-tiktoks-in-app-browser?lang=en) | Open question | Which data survives browser clearing on each platform? |
| [Telegram Browser](https://telegram.org/blog/w3-browser-mini-app-store) | Open question | Does the Android history writer run in current releases and what persists? |
| [WeChat In-App Browser](https://pay.wechatpay.cn/doc/v3/merchant/4012791869) | Open question | Which cookies are shared between merchant pages and Mini Programs? |
| [VK In-App Browser](https://www.rustore.ru/catalog/app/com.vkontakte.android) | Open question | Do ordinary links and VK Mini Apps share browser state? |
| [Messenger In-App Browser](https://open-web-advocacy.org/files/OWA%20-%20DMA%20Interventions%20-%20In-App%20Browsers%20v1.2.pdf#page=46) | Open question | Which links use the system browser, and is storage shared with Facebook? |
| [LinkedIn In-App Browser](https://open-web-advocacy.org/files/OWA%20-%20DMA%20Interventions%20-%20In-App%20Browsers%20v1.2.pdf#page=42) | Open question | How do browser choice and entry point affect cookies on current Android and iOS? |
| [Reddit In-App Browser](https://dbgao.github.io/raid-21.pdf#page=7) | Open question | Which current link types allow a browser handoff on Android and iOS? |
| [Snapchat In-App Browser](https://developers.snap.com/marketing-api/Ads-API/creatives) | Open question | How do ordinary links differ from ad attachments on Android and iOS? |
| [LINE In-App Browser](https://developers.line.biz/en/docs/liff/differences-between-liff-browser-and-line-in-app-browser/) | Open question | Do ordinary pages and LIFF sessions share cookies on either platform? |
| [LIFF Browser](https://developers.line.biz/en/docs/liff/overview/) | Open question | What cached content remains after the LIFF window closes on each OS? |
| [KakaoTalk In-App Browser](https://developers.kakao.com/docs/en/kakaologin/utilize) | Open question | When does a linked service session persist across browser restarts? |
| [Viber In-App Browser](https://help.viber.com/hc/en-us/articles/9732679198493-Rakuten-Viber-settings) | Open question | Which setting takes precedence when a bot requests a different browser? |
| [Google app In-App Browser](https://support.google.com/websearch/answer/7013866?co=GENIE.Platform%3DAndroid&hl=en) | Open question | Which site data follows a search result when reopened in an external browser? |
| [Gmail In-App Browser](https://support.google.com/mail/answer/6562?co=GENIE.Platform%3DAndroid&hl=en) | Open question | How do account policy and browser choice affect Android links, and which iOS builds offer internal viewing? |
| [Slack In-App Browser](https://slack.com/release-notes/ios) | Open question | Which current Slack builds offer internal links outside managed workspaces? |
| [Discord In-App Browser](https://discord.com/blog/discord-patch-notes-april-6-2026) | Open question | Which iOS link routes support internal viewing and which Android builds contain the fix? |
| [Bluesky In-App Browser](https://github.com/bluesky-social/social-app/blob/f48f479098a5b3d0c9d038343a30c838c7feedcd/src/lib/hooks/useOpenLink.ts) | Open question | Which signed releases match the reviewed link handler and persist the browser choice? |
| [HUAWEI Browser](https://consumer.huawei.com/en/mobileservices/browser/) | Open question | What persists after private browsing on each supported device? |
| [Lenovo Browser](https://browser.lenovo.com.cn/) | Open question | Which profile data syncs between PC and mobile editions? |
| [Mi Browser](https://play.google.com/store/apps/details?id=com.mi.globalbrowser&hl=en) | Open question | How do regional releases differ from the MIUI 13 policy? |
| [Quark Browser](https://www.quark.cn/documents/help/get-started) | Open question | Which cloud and browsing functions require a signed-in account? |
| [QQ Browser](https://browser.qq.com/) | Open question | Which editions synchronize website data with a QQ account? |
| [360 Secure Browser](https://browser.360.cn/) | Open question | What does the Windows edition synchronize by default? |
| [360 Extreme Browser](https://browser.360.cn/ee/) | Open question | How do Windows and Mac editions handle account data? |
| [ArkWeb](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/web-component-overview) | Open question | How do different host applications partition ArkWeb data? |
| [Tencent X5](https://x5.tencent.com/) | Open question | Which settings and storage boundaries apply when the system provider takes over? |
| [UC Kernel for mPaaS](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/mpaas-10-1-68-upgrade-guide) | Open question | Which deployments still load the older component? |
| [mPaaS Browser Kernel](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/mpaas-kernel-introduction) | Open question | Which signed releases use which kernel revisions and storage configuration? |
| [Alipay Mini-Program Engine](https://open.alipay.com/channel/ampe.htm) | Open question | What data is shared between mini programs on supported devices? |
| [Taobao WindVane](https://pic.huodongjia.com/ganhuodocs/2017-07-01/1498898953.05.pdf#page=1) | Open question | Which cached resources survive a change of account? |
| [Alipay In-App Browser](https://aipay.alipay.com/article/97406) | Open question | Which ordinary URLs open internally and which share state with payment pages? |
| [Taobao In-App Browser](https://pic.huodongjia.com/ganhuodocs/2017-07-01/1498898953.05.pdf) | Open question | Which current mobile versions still use WindVane and how do they open outside links? |
| [Samsung Browser for TV](https://www.samsung.com/us/tvs/smart-tv/samsung-tv-apps-detail/?appId=3202010022079) | Open question | Which TV models support clearing all site data? |
| [LG Web Browser](https://eguide.lgappstv.com/manual/w20_mr10/atsc/Contents/useful/webbrowser_k_u_b/enga/w50__useful__webbrowser_k_u_b__enga.html) | Open question | Which webOS versions retain cookies after history deletion? |
| [Amazon Silk for Fire TV](https://docs.aws.amazon.com/silk/latest/developerguide/what-is-silk.html) | Open question | What persists after closing a private TV session? |
| [Odin Browser](https://dtc-aus-api.hisense.com/medias/100U6SAU-Spec.pdf?context=bWFzdGVyfG1hbnVhbHw2MDkyNHxhcHBsaWNhdGlvbi9wZGZ8YURWaUwyZzFOUzg0T1RBNE1qa3hOekF5T0RFMEx6RXdNRlUyVTBGVkxWTndaV011Y0dSbXwwNGE3ODZkNmRlMjdiYmU1YmNkOTA0MTVhMWVkM2EwNTcxYTQyN2FhYjY2ODFkYzkwYmU3YjlhMGIyZWEzY2I5#page=1) | Open question | Which controls are available for clearing browsing data on U6SAU? |
| [TV Bro](https://play.google.com/store/apps/details?id=com.phlox.tvwebbrowser&hl=en) | Open question | Which provider and storage policy apply to each installed package? |
| [JioSphere for TV](https://play.google.com/store/apps/details?id=com.jio.web.androidtv&hl=en) | Open question | Which regional builds support private sessions and how is data cleared? |
| [HiBrowser](https://play.google.com/store/apps/details?id=com.hisense.odinbrowser&hl=en) | Open question | How does the Android edition handle history and account data? |
| [Chrome for cars](https://support.google.com/chrome/answer/14444697?hl=en) | Open question | What local browsing data survives a car profile reset? |
| [Vivaldi Automotive](https://help.vivaldi.com/android/android-install/vivaldi-in-android-automotive-os/) | Open question | Which data remains in each car profile after Vivaldi Sync is disconnected? |
| [Tesla Web Browser](https://www.tesla.com/ownersmanual/model3/en_us/GUID-94B0E05E-F642-4C8E-8FED-E5EB45FA27DA.html) | Open question | Which settings and site data remain after Clear Web Cache Data on each Model 3 build? |
| [Mercedes-Benz MBUX Browser](https://static.oneweb.mercedes-benz.com/css-oom-assets/en-ca/pdf/mercedes-eqb-suv-2023-august-x243-mbux-operators-manual-2.pdf#page=434) | Open question | Does deleting cookies, form data and cache also clear account sessions and history? |
| [BMW ConnectedDrive Internet (2008)](https://www.press.bmwgroup.com/global/article/attachment/T0012238EN/29191#page=17) | Open question | What did the intermediary BMW service retain, and when did the original service end? |
| [PlayStation 4 Internet Browser](https://manuals.playstation.net/document/en/ps4/browser/browse.html) | Open question | Does clearing browsing history affect saved bookmarks or site data? |
| [PlayStation 3 Internet Browser](https://manuals.playstation.net/document/en/ps3/current/browser/browser.html) | Open question | Which PS3 firmware versions offer separate site data deletion? |
| [PSP Internet Browser](https://manuals.playstation.net/document/en/psp/current/network/browser/index.html) | Open question | How do history and cache settings vary by PSP firmware? |
| [PlayStation Vita Browser](https://manuals.playstation.net/document/en/psvita/browser/) | Open question | Which data can be removed independently of bookmarks? |
| [Microsoft Edge for Xbox](https://news.xbox.com/en-us/2021/09/23/september-2021-xbox-update/) | Open question | Which browser data is removed when an Xbox profile is deleted? |
| [Internet Explorer for Xbox 360](https://news.xbox.com/en-us/2012/10/22/new-xbox-entertainment-experiences-launching-this-week-across-your-favorite-devices/) | Open question | Which local records survive removal of a dashboard pin? |
| [Nintendo DS Browser](https://www.nintendo.com/en-gb/Games/Nintendo-DS/Nintendo-DS-Browser-272068.html) | Open question | Which settings persist on the cartridge after power-off? |
| [Nintendo DSi Browser](https://www.nintendo.co.jp/ds/dsiware/hngj/index.html) | Open question | Which site data persists when the browser is removed? |
| [Wii Internet Channel](https://www.nintendo.co.jp/wii/features/internet/spec.html) | Open question | What data survives channel deletion? |
| [Nintendo 3DS Internet Browser](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/browser.html) | Open question | Which items persist on the SD card after history deletion? |
| [New Nintendo 3DS Internet Browser](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/modal_net.html) | Open question | Which browser preferences persist across console profiles? |
| [Wii U Internet Browser](https://www.nintendo.co.jp/hardware/wiiu/internetbrowser/browser/index.html) | Open question | Which origin data is shared across Wii U users? |
| [Porteus Kiosk](https://porteus-kiosk.org/) | Open question | Which cookies and saved form entries survive an idle restart for each persistence setting? |
| [iCab kiosk mode for Mac](https://www.icab.de/news.html) | Open question | Does the Mac kiosk mode clear site data or affect iCloud synchronization between visitors? |
| [SiteKiosk Online](https://www.sitekiosk.com/) | Open question | Which browser data remains after idle logout with each supported engine? |
| [KioWare](https://www.kioware.com/) | Open question | Which site storage and downloaded files persist after the configured reset on Windows and Android? |
| [SureFox Kiosk Browser](https://docs.42gears.com/v2/surefox-android/introduction/) | Open question | What data survives each idle action and the optional cookie and cache cleanup on return home? |
| [SiteKiosk Classic](https://www.sitekiosk.com/eu/sitekiosk-classic-windows-version-history/) | Open question | Which site data remains after logout in each Windows skin and on existing Android installations? |
| [KioWare Classic for Windows](https://www.kioware.com/new_releases_of_kioware_for_android__classic/) | Open question | Which cookies and cached pages survive a Classic session reset? |
| [KioWare OS for Linux](https://account.kioware.com/news.aspx?nid=254) | Open question | Which site data survives a timeout, forced restart or power loss on each Linux image? |
| [ChromeOS web kiosk](https://support.google.com/chrome/a/answer/9781496?hl=en) | Open question | How do origin grants and stored site data change after a managed device restarts? |
| [Firefox kiosk mode](https://support.mozilla.org/en-US/kb/firefox-enterprise-kiosk-mode) | Open question | What persists if the kiosk process terminates before a private session closes? |
| [Microsoft Edge kiosk mode](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-configure-kiosk-mode) | Open question | Which downloads remain after timeout under each Windows policy? |
| [Kiosk Pro Lite](https://apps.apple.com/us/app/kiosk-pro-lite/id409906264) | Open question | Which visitor form data persists after the Lite idle timer returns to the start? |
| [Kiosk Browser Lockdown](https://play.google.com/store/apps/details?id=com.procoit.kioskbrowser&hl=en_US) | Open question | Does the installed standalone edition remove form data and cookies on timeout? |
| [Fully Kiosk Browser & Lockdown](https://www.fully-kiosk.com/) | Open question | Which WebView data survives an idle reload under each clearing option? |
| [Tab5 Web Display](https://github.com/yejun/tab5-web-display) | Open question | Which cookies and history survive a host server restart? |
| [Microbrowser](https://github.com/leopck/microbrowser) | Open question | What browsing data remains on the gateway after an interactive session? |
| [Babe32](https://github.com/alunmorris/babe32-ESP32-web-browser-for-cheap-black-display) | Open question | What URL and image data do the configured intermediaries retain? |
| [PaperOS Browser](https://github.com/Artem76228/PaperOS) | Open question | Which tab histories persist after a reboot and what remains on the SD card? |
| [PaperWeb](https://github.com/Artem76228/PaperWeb) | Open question | Are saved text copies still readable after deleting bookmarks? |
| [PIP Micro Web Browser](https://github.com/zigwart/PIP-Arduino-Web-Browser) | Open question | Which page contents remain in CACHE.HTM after power loss? |
| [Ivanti Velocity Web Client](https://play.google.com/store/apps/details?hl=en&id=com.wavelink.velocity) | Open question | Which web session data persists after operators switch host profiles? |
| [Honeywell Enterprise Browser](https://automation.honeywell.com/content/dam/honeywell-edam/sps/ppr/en-us/public/products/mobile-computers/common/documents2/sps-ppr-935-098.pdf) | Open question | Which cookies and cached pages are shared between portals on the same terminal? |
| [Datalogic Enterprise Browser](https://datalogic.github.io/browser/overview/) | Open question | Are site cookies removed when an administrator removes a URL from the allowed list? |
| [Zebra Enterprise Browser](https://techdocs.zebra.com/enterprise-browser/4-0/guide/about/) | Open question | Which site data survives returning to the start page when a shared TC22 changes hands? |
| [Microsoft Edge on Steam Deck](https://support.microsoft.com/en-us/edge/xbox-cloud-gaming-in-microsoft-edge-with-steam-deck) | Open question | Do a cloud gaming shortcut and normal browsing share the same Edge cookies? |
| [Google Chrome on Steam Deck](https://store.steampowered.com/news/posts/?enddate=1648691448&feed=steam_community_announcements) | Open question | Which Chrome profile is used when launching from the Steam library? |
| [Firefox on Steam Deck](https://store.steampowered.com/news/posts/?enddate=1659486521&feed=steam_community_announcements) | Open question | Which profile data migrated when SteamOS switched Firefox to Flatpak? |
| [Firefox on DietPi](https://dietpi.com/docs/software/desktop/#firefox) | Open question | Which Firefox profile files persist across reboots on a standard DietPi desktop? |
| [Chromium on DietPi](https://dietpi.com/docs/software/desktop/#chromium) | Open question | Where does the desktop Chromium profile persist when DietPi log storage is changed? |
| [GNOME Web on Armbian Ubuntu](https://packages.ubuntu.com/resolute/epiphany-browser) | Open question | Which search suggestion settings are active on the Ubuntu desktop package? |
| [Firefox ESR on Armbian Debian](https://packages.debian.org/trixie/firefox-esr) | Open question | Which Firefox ESR policies apply after installing a desktop over a minimal image? |
| [Chromium on Armbian Debian](https://packages.debian.org/trixie/chromium) | Open question | Which Chromium preferences does the Armbian desktop installer set for new accounts? |
| [Epiphany on Raspbian](https://www.raspberrypi.com/news/web-browser-released/) | Open question | Which files held cookies in the original Raspbian build? |
| [Firefox on Raspberry Pi OS](https://www.raspberrypi.com/news/bookworm-the-new-version-of-raspberry-pi-os/) | Open question | Which Firefox preferences are set by the distribution on first launch? |
| [Chromium on Raspberry Pi OS](https://www.raspberrypi.com/news/a-new-approach-to-raspberry-pi-os-releases/) | Open question | Which Chromium profile settings survive an OS upgrade on a shared Pi? |
| [Yandex Station Duo Max](https://alice.yandex.ru/support/ru/station/browser-duo-max) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research where publisher jurisdiction matters. Search history is stored on the display.](privacy-advisories.md#yandex-station-duo-max) |
| [LG StanbyME Web Browser](https://www.lg.com/ph/lifestyle-screens/stanbyme/27art10akpl/) | Open question | What site data remains after clearing browsing history on model 27ART10AKPL? |
| [Samsung Family Hub Internet](https://www.samsung.com/us/explore/family-hub-refrigerator/features/) | Open question | Are Internet bookmarks shared between household profiles on the refrigerator? |
| [Google Assistant Smart Display Web Access](https://support.google.com/assistant/answer/11067831?hl=en) | Open question | Which website permissions persist after a supervised account is unlinked? |
| [Firefox for Echo Show](https://support.mozilla.org/en-US/kb/end-support-firefox-amazon-devices) | Open question | What happened to local Firefox data when Echo Show began redirecting requests to Silk? |
| [Amazon Silk for Echo Show](https://docs.aws.amazon.com/silk/latest/developerguide/what-is-silk.html#silk-echo-show) | Open question | What history and bookmarks can a different household member see after switching profiles? |
| [BOOX NeoBrowser](https://help.boox.com/653d4/914cc/5040c) | Open question | Which selected words are saved in the dictionary history after a lookup? |
| [PocketBook Browser (Verse Pro)](https://support.pocketbook-int.com/fw/634/u/6.9.850/manual/User_Manual_Verse_Pro_EN.pdf) | Open question | Does clearing history remove the download list and leave saved files intact? |
| [Sony Reader Browser (PRS-T2)](https://helpguide.sony.net/gbmig/44458041/v1/eng/contents/07/02/01/01.html) | Open question | Which downloaded files survive clearing browser data on the PRS-T2? |
| [Kobo Web Browser](https://help.kobo.com/hc/en-us/articles/360017763733-About-Beta-Features) | Open question | Which beta browser data survives a restart on Clara BW? |
| [Kindle Paperwhite Experimental Browser](https://kindle.s3.amazonaws.com/UserGuide/Paperwhite/Kindle_Paperwhite_User_Guide_enUS.pdf) | Open question | Does clearing history also remove the address field’s last URL? |
| [Microsoft Edge for HoloLens 2](https://learn.microsoft.com/en-us/hololens/hololens-new-edge) | Open question | Which legacy site permissions survive the first-launch import? |
| [Safari for Apple Vision Pro](https://support.apple.com/guide/apple-vision-pro/browse-the-web-tan714802d1a/visionos) | Open question | Which site permissions persist after leaving an immersive session? |
| [Meta Quest Browser](https://www.meta.com/experiences/browser/1916519981771802/) | Open question | Which headset events remain after disabling Browser analytics? |
| [Wolvic](https://wolvic.com/en/) | Open question | Do the Gecko and Chromium packages share permissions or site data on Quest? |
| [Firefox Reality](https://blog.mozilla.org/en/mozilla/news/update-on-firefox-reality/) | Open question | Which browsing data remained after uninstalling the Oculus Go edition? |
| [Lightning Browser](https://github.com/anthonycr/Lightning-Browser) | Open question | Which WebView data does the clear-on-exit setting remove? |
| [Fulguris](https://github.com/Slion/Fulguris) | Open question | Which diagnostics are enabled by default in each distribution? |
| [SmartCookieWeb](https://github.com/CookieJarApps/SmartCookieWeb) | Open question | Does clearing history also clear site storage held by WebView? |
| [SmartCookieWeb Preview](https://github.com/CookieJarApps/SmartCookieWeb-Preview) | Open question | Which GeckoView profile data survives closing a private session? |
| [Angelfish](https://apps.kde.org/angelfish/) | Open question | Which local site data survives clearing a Plasma session? |
| [Apple Safari](https://www.apple.com/safari/) | Data transfer | [Search suggestions on Mac can disclose text to the search provider before you submit it.](privacy-advisories.md#apple-safari) |
| [Arc](https://arc.net/) | Historical finding | [Historical Boosts vulnerability fixed in August 2024. The publisher reported no affected users.](privacy-advisories.md#arc) |
| [Basilisk](https://www.basilisk-browser.org/) | Data transfer | [Location requests use the public IP address with IP-API.](privacy-advisories.md#basilisk) |
| [Blisk](https://blisk.io/) | Data transfer | [Blisk documents automatic cloud upload after a video recording finishes.](privacy-advisories.md#blisk) |
| [Brave](https://brave.com/shields/) | Historical finding | [Brave fixed a regular-window onion DNS leak in 1.20.110. Its desktop Tor windows have separate limits.](privacy-advisories.md#brave) |
| [Bromite](https://github.com/bromite/bromite/releases) | Scope limitation | [Bromite removed Safe Browsing, so do not assume Google’s URL reputation checks are present.](privacy-advisories.md#bromite) |
| [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/) | Scope limitation | [Chrome for Testing has no automatic updates. Pinned builds can lack later security fixes.](privacy-advisories.md#chrome-for-testing) |
| [Chromium](https://www.chromium.org/chromium-projects/) | Scope limitation | [Chromium builds from the project download page do not auto-update.](privacy-advisories.md#chromium) |
| [Cromite](https://github.com/uazo/cromite) | Scope limitation | [The project warns against relying on its fingerprint protections for high-risk journalism.](privacy-advisories.md#cromite) |
| [Dia](https://www.diabrowser.com/) | Data transfer | [AI requests can send prompts and relevant page content to external model providers.](privacy-advisories.md#dia) |
| [DuckDuckGo](https://duckduckgo.com/duckduckgo-help-pages/privacy/web-tracking-protections) | Scope limitation | [After a DuckDuckGo ad click, the advertiser’s site can send conversion requests to bat.bing.com.](privacy-advisories.md#duckduckgo) |
| [Epic Privacy Browser](https://epicbrowser.com/) | Scope limitation | [Activating Epic’s encrypted proxy routes browser traffic through Epic servers.](privacy-advisories.md#epic-privacy-browser) |
| [Falkon](https://www.falkon.org/) | Access or retention | [Saved passwords can be stored in plaintext. The reviewed upstream code selects that database when no backend is set.](privacy-advisories.md#falkon) |
| [Firefox Developer Edition](https://www.firefox.com/en-US/channel/desktop/developer/) | Telemetry or logs | [Developer Edition sends diagnostic data by default. A submitted desktop crash report can also include the page URL.](privacy-advisories.md#firefox-developer-edition) |
| [Firefox Focus](https://www.firefox.com/en-US/mobile/focus/) | Telemetry or logs | [Firefox Focus reports a daily usage ping with limited technical and interaction data.](privacy-advisories.md#firefox-focus) |
| [Floorp](https://floorp.app/) | Data transfer | [Optional Mozilla Sync stores encrypted records remotely. On iOS, supported categories start enabled after sign-in.](privacy-advisories.md#floorp) |
| [FREE Browser](https://github.com/woheller69/browser) | Access or retention | [Manual backups can leave browser databases, bookmarks and preferences in Documents/browser_backup.](privacy-advisories.md#free-browser) |
| [GNOME Web / Epiphany](https://apps.gnome.org/Epiphany/) | Data transfer | [Search suggestions can send address-bar text to a search provider while you type.](privacy-advisories.md#gnome-web-epiphany) |
| [GNU IceCat (Fedora package)](https://packages.fedoraproject.org/pkgs/icecat/icecat/index.html) | Scope limitation | [Fedora 44’s IceCat recipe allows unsigned add-ons in application and system scopes. Its packaged preferences disable extension update checks.](privacy-advisories.md#gnu-icecat) |
| [Google Chrome](https://www.google.com/chrome/) | Data transfer | [Enhanced Safe Browsing sends visited URLs and samples of page content to Google.](privacy-advisories.md#google-chrome) |
| [Helium](https://helium.computer/) | Telemetry or logs | [Optional crash reports can contain sensitive memory fragments. Helium says it keeps reports and metadata for up to 30 days.](privacy-advisories.md#helium) |
| [iCab for Mac](https://www.icab.de/) | Data transfer | [iCab for Mac can synchronize tabs, bookmarks and reading lists through iCloud.](privacy-advisories.md#icab) |
| [Iceraven](https://github.com/fork-maintainers/iceraven-browser) | Open question | Which optional upstream services and extension catalog requests are enabled by default? |
| [Internet Explorer 11](https://learn.microsoft.com/lifecycle/announcements/internet-explorer-11-end-of-support) | Open question | Which Windows editions and MSHTML settings do archived notices cover? |
| [Microsoft Edge Legacy](https://blogs.windows.com/msedgedev/2021/03/09/microsoft-edge-legacy-end-of-support/) | Open question | Which legacy sync settings were specific to EdgeHTML? |
| [Netscape Navigator 9](https://arstechnica.com/uncategorized/2008/02/aol-ending-all-support-for-netscape-on-march-1/) | Open question | Which archived policies distinguish Navigator 9 from earlier suites? |
| [Kiwi Browser](https://github.com/kiwibrowser/src.next) | Open question | Which historical builds and extension settings are covered by archived privacy notices? |
| [Konqueror](https://apps.kde.org/konqueror/) | Open question | Which data stores are shared by embedded web views and the file manager? |
| [Ladybird](https://ladybird.org/) | Scope limitation | [The Ladybird alpha announcement explicitly gives no security assurance for that build.](privacy-advisories.md#ladybird) |
| [LibreWolf](https://librewolf.net/) | Scope limitation | [LibreWolf disables Google Safe Browsing by default.](privacy-advisories.md#librewolf) |
| [Lunascape](https://www.lunascape.org/en/download) | Data transfer | [The iOS and iPadOS App Store disclosure lists location as potentially used for tracking across other companies’ apps and sites.](privacy-advisories.md#lunascape) |
| [Lynx](https://lynx.invisible-island.net/) | Access or retention | [Persistent cookies can be written to a file on exit and loaded on a later launch.](privacy-advisories.md#lynx) |
| [Madify](https://getmadify.github.io/) | Data transfer | [Madify 1.2.3 shares cookies, localStorage, IndexedDB and Cache Storage across overlapping Ember tabs on the same origin. Page translation can include hidden text and later additions.](privacy-advisories.md#madify) |
| [Maxthon](https://www.maxthon.com/) | Historical finding | [Historical privacy concern (2016). Researchers reported data transmission despite opting out. The vendor disputed the scope.](privacy-advisories.md#maxthon) |
| [Microsoft Edge](https://explore.microsoft.com/en-us/edge/features/vertical-tabs) | Historical finding | [Historical privacy concern (2020). Researchers observed transmission of a device identifier.](privacy-advisories.md#microsoft-edge) |
| [Min](https://minbrowser.org/) | Telemetry or logs | [Default usage reports include an installation ID and feature-use frequency.](privacy-advisories.md#min) |
| [Mozilla Firefox](https://www.firefox.com/en-US/) | Telemetry or logs | [Firefox telemetry can send device details and feature interactions to Mozilla.](privacy-advisories.md#mozilla-firefox) |
| [Mullvad Browser](https://mullvad.net/en/browser) | Scope limitation | [Mullvad Browser alone does not mask the client IP address.](privacy-advisories.md#mullvad-browser) |
| [NetSurf](https://www.netsurf-browser.org/) | Access or retention | [The GTK front end saves cookies to a file and reloads them on startup.](privacy-advisories.md#netsurf) |
| [Nook](https://github.com/nook-browser/Nook) | Data transfer | [Nook’s development branch reports viewed segment IDs to SponsorBlock when enabled outside private pages.](privacy-advisories.md#nook-browser) |
| [Nyxt](https://nyxt.atlas.engineer/) | Access or retention | [Nyxt’s history file can retain visited URLs and page titles.](privacy-advisories.md#nyxt) |
| [Onion Browser](https://onionbrowser.com/) | Scope limitation | [On iOS some embedded audio or video traffic may bypass Tor.](privacy-advisories.md#onion-browser) |
| [Opera](https://www.opera.com/features) | Data transfer | [Opera’s optional sync retains synchronized data until account deletion, according to its privacy statement.](privacy-advisories.md#opera) |
| [Opera GX](https://www.opera.com/gx) | Telemetry or logs | [Ad personalization can use an installation ID and broad browsing interests with consent.](privacy-advisories.md#opera-gx) |
| [Orion](https://orionbrowser.com/) | Telemetry or logs | [Voluntary crash reports can send diagnostic data to Kagi.](privacy-advisories.md#orion) |
| [Otter Browser](https://github.com/OtterBrowser/otter-browser) | Open question | Which profile and cache paths apply to each rendering backend? |
| [Pale Moon](https://www.palemoon.org/) | Data transfer | [An allowed location lookup can disclose the client IP and generic browser data to IP-API.](privacy-advisories.md#pale-moon) |
| [Polypane](https://polypane.app/) | Access or retention | [Public Portal mode makes a local development preview reachable through a shareable URL.](privacy-advisories.md#polypane) |
| [qutebrowser](https://qutebrowser.org/) | Access or retention | [Excluding URLs from completion leaves them in browsing history.](privacy-advisories.md#qutebrowser) |
| [Safari Technology Preview](https://developer.apple.com/documentation/safari-technology-preview-release-notes) | Data transfer | [Safari Technology Preview can access Safari favorites, bookmarks and Reading List through iCloud.](privacy-advisories.md#safari-technology-preview) |
| [Samsung Browser](https://www.samsung.com/us/apps/samsung-browser/) | Data transfer | [Samsung’s optional Customization Service may analyze browsing history, search terms and bookmarks.](privacy-advisories.md#samsung-browser) |
| [SeaMonkey](https://www.seamonkey-project.org/) | Telemetry or logs | [SeaMonkey accepts diagnostic data when users choose to submit crash reports.](privacy-advisories.md#seamonkey) |
| [SigmaOS](https://sigmaos.com/) | Data transfer | [Airis may include visible personal information in the page context sent to OpenAI.](privacy-advisories.md#sigmaos) |
| [SRWare Iron for Linux](https://www.srware.net/forum/topic/4816) | Scope limitation | [The Linux package lists an external HTTP homepage. Automatic loading was not established.](privacy-advisories.md#srware-iron) |
| [The Hound](https://truth-hounds.org/the-hound/) | Scope limitation | [The publisher describes an integrated proxy routing traffic through servers in Hungary.](privacy-advisories.md#the-hound) |
| [Tor Browser](https://support.torproject.org/tor-browser/features/fingerprinting-protections/) | Historical finding | [Historical Windows exploitation reported in 2016. Tor Browser 6.0.7 shipped the security update.](privacy-advisories.md#tor-browser) |
| [UC Browser](https://www.ucweb.com/) | Historical finding | [Historical exposure (2016). Weak protection of personal data on Windows and Android. Updates followed.](privacy-advisories.md#uc-browser) |
| [ungoogled-chromium](https://github.com/ungoogled-software/ungoogled-chromium) | Scope limitation | [The project cannot guarantee authenticity for all community-submitted binaries.](privacy-advisories.md#ungoogled-chromium) |
| [Vivaldi](https://vivaldi.com/features/) | Telemetry or logs | [Vivaldi retained the installation profile ID used in daily check-ins.](privacy-advisories.md#vivaldi) |
| [Waterfox](https://www.waterfox.com/) | Data transfer | [New profiles use a split DNS service involving Fastly and Cloudflare by default.](privacy-advisories.md#waterfox) |
| [Yandex Browser Lite](https://yandex.ru/support/browser-mobile-lite/ru/) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research under a jurisdiction-sensitive policy. Lite has not been tested here.](privacy-advisories.md#yandex-browser-lite) |
| [Aurora Browser](https://auroraos.ru/applications/aurora_browser) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research where publisher jurisdiction matters. Editorial precaution.](privacy-advisories.md#aurora-browser) |
| [Loona Browser](https://loonabrowser.ru/) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research where publisher jurisdiction matters. Editorial precaution.](privacy-advisories.md#loona-browser) |
| [Orbitum](https://www.orbitum.com/ru/about/) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research where publisher jurisdiction matters. Editorial precaution.](privacy-advisories.md#orbitum) |
| [Rambler Nichrome](https://www.cnews.ru/news/line/rambler_vypustil_svoj_brauzer_na_osnove) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research where publisher jurisdiction matters. Editorial precaution.](privacy-advisories.md#rambler-nichrome) |
| [Sputnik Browser](https://www.company.rt.ru/press/news/d434438/) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research. The former update domain changed hands.](privacy-advisories.md#sputnik-browser) |
| [Amigo](https://hi-tech.mail.ru/news/38926-amigo-vse/) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research where publisher jurisdiction matters. Editorial precaution.](privacy-advisories.md#amigo) |
| [Atom Browser](https://www.vedomosti.ru/technology/articles/2023/03/28/968363-brauzer-atom-ot-vk-vklyuchen-v-reestr-otechestvennogo-po) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research where publisher jurisdiction matters. Editorial precaution.](privacy-advisories.md#atom-browser) |
| [URAN](https://forum.ucoz.ru/forum/41-67178-5) | Sensitive use warning | [Russian origin. Potentially unsafe for sensitive research where publisher jurisdiction matters. Editorial precaution.](privacy-advisories.md#uran) |
| [Chromium-Gost](https://github.com/deemru/chromium-gost) | Sensitive use warning | [Potentially unsafe for sensitive research where Russian contributor ties matter. Community project. CryptoPro is a contributor, not the owner.](privacy-advisories.md#chromium-gost) |
| [Yandex Browser](https://browser.yandex.com/) | Sensitive use warning | [Russian origin. Unsafe for sensitive research. Suspected spyware-like tracking on Android in 2025. Researchers report it stopped. Current builds unverified.](privacy-advisories.md#yandex-browser) |
| [Zen](https://zen-browser.app/) | Data transfer | [Zen may contact external services at startup for updates, connectivity and browser services.](privacy-advisories.md#zen) |

## Antidetect browsers and profile tools

| Entry and primary link | Review result | Evidence or remaining question |
| --- | --- | --- |
| [AdsPower](https://help.adspower.com/docs/global_settings) | Historical finding | [Supply chain incident in January 2025 affected wallet extensions. Separately, deleted profiles can remain in Trash for 30 days.](privacy-advisories.md#adspower) |
| [AliasMode](https://aliasmode.com/privacy/) | Data transfer | [Cloud mode synchronizes encrypted profiles and keeps deleted profiles in trash for 30 days.](privacy-advisories.md#aliasmode) |
| [Camoucat](https://camoubrowser.com/) | Data transfer | [Camoucat Pro named profiles restore cookies and storage at launch and sync them back on close.](privacy-advisories.md#camoucat) |
| [CloakBrowser Manager](https://cloakbrowser.dev/manager/) | Access or retention | [Profile cookies, local storage, cache and history persist across restarts.](privacy-advisories.md#cloakbrowser-manager) |
| [Dolphin Anty](https://dolphin-anty.com/) | Data transfer | [Cloud synchronization stores browser profile data on Dolphin servers.](privacy-advisories.md#dolphin-anty) |
| [Donut Browser](https://donutbrowser.com/) | Access or retention | [Donut stores profile cookies, logins and history on disk.](privacy-advisories.md#donut-browser) |
| [Firefox Multi-Account Containers](https://support.mozilla.org/en-US/kb/containers) | Data transfer | [Container names and site assignments can sync to other signed-in devices.](privacy-advisories.md#firefox-multi-account-containers) |
| [Ghost Browser](https://ghostbrowser.com/) | Scope limitation | [The same permanent Identity can carry its cookies across different Workspaces.](privacy-advisories.md#ghost-browser) |
| [GoLogin](https://support.gologin.com/en/articles/14404855-profile-synchronization) | Data transfer | [Sync can upload cookies and local storage. GoLogin retains deleted profiles for at least five days.](privacy-advisories.md#gologin) |
| [Incogniton](https://docs.incogniton.com/account-management/cloud-saving/backup-locally-saved-data) | Data transfer | [Profile data and settings can synchronize through encrypted cloud storage.](privacy-advisories.md#incogniton) |
| [Kameleo](https://developer.kameleo.io/concepts/teamwork/) | Data transfer | [Cloud profiles reside on Kameleo servers. Local workspaces and exported profiles leave separate copies.](privacy-advisories.md#kameleo) |
| [MoreLogin](https://www.morelogin.com/) | Access or retention | [Cookie synchronization can save generated cookies when a profile closes.](privacy-advisories.md#morelogin) |
| [Multilogin](https://multilogin.com/help/cloud-and-local-storage/) | Data transfer | [Cloud profiles can share session data across devices. Profiles in Trash remain until restored or permanently removed.](privacy-advisories.md#multilogin) |
| [Octo Browser](https://docs.octobrowser.net/en/mobile/profiles/profiles-settings/) | Data transfer | [Stopping a mobile cloud profile can sync its data. Octo documents a separate Trash limit of 72 hours.](privacy-advisories.md#octo-browser) |
| [SessionBox](https://sessionbox.io/) | Telemetry or logs | [SessionBox reports using Google Analytics for usage data and generating crash logs.](privacy-advisories.md#sessionbox) |

## Remote and cloud browsers

| Entry and primary link | Review result | Evidence or remaining question |
| --- | --- | --- |
| [Browserbase](https://www.browserbase.com/) | Open question | Who can reuse a context after its original session ends? |
| [Anchor Browser](https://anchorbrowser.io/) | Open question | Which files survive when a volume is detached? |
| [BrowserCloud](https://browsercloud.io/) | Open question | When are session containers and their logs removed? |
| [Steel](https://steel.dev/) | Open question | Do hosted and self-managed deployments retain the same artifacts? |
| [Kernel](https://www.kernel.sh/) | Open question | Who can attach a saved profile to a new session? |
| [AdsCrawl](https://www.adscrawl.net/) | Open question | How long does profile data remain after deletion is requested? |
| [Remote Browser](https://remote-browser.dev/) | Open question | Which parts of browsing history survive a profile reset? |
| [Lexmount Browser](https://browser.lexmount.com/) | Open question | Can a recording survive deletion of the associated profile? |
| [HeadlessBrowserAPI](https://headlessbrowserapi.com/) | Open question | How long are rendered documents and request parameters retained? |
| [StealthBrowser](https://www.stealthbrowser.cloud/) | Open question | What happens to the virtual disk when a session ends? |
| [Surfsky](https://surfsky.io/) | Open question | Which cookies and session artifacts can be reused after disconnecting? |
| [Scrapeless](https://www.scrapeless.com/en) | Open question | Which recording settings apply to each client and who can access a replay? |
| [Browser.lol](https://browser.lol/en) | Telemetry or logs | [The remote browser service processes client IP addresses, device attributes and session identifiers.](privacy-advisories.md#browser-lol) |
| [Browserless](https://docs.browserless.io/) | Access or retention | [BrowserQL replays can expose page text and unrecognized inputs. Hosted retention ranges from 1 to 90 days by plan.](privacy-advisories.md#browserless) |
| [Browserling](https://www.browserling.com/) | Access or retention | [Users can save and share browser screenshots separately from the disposable session.](privacy-advisories.md#browserling) |
| [Hyperbrowser](https://www.hyperbrowser.ai/docs/home) | Access or retention | [Hyperbrowser stores session recordings in the cloud. Retention depends on the plan.](privacy-advisories.md#hyperbrowser) |
| [n.eko](https://neko.m1k1o.net/) | Access or retention | [Room participants can share control, and deployments can record session activity.](privacy-advisories.md#n-eko) |
| [NetworkChuck Cloud Browser](https://browser.networkchuck.com/) | Telemetry or logs | [The operator retains site and dashboard logs separately from the disposable browser session.](privacy-advisories.md#networkchuck-cloud-browser) |
| [TestMu AI](https://www.testmuai.com/cross-browser-testing/) | Access or retention | [TestMu AI enables Selenium video by default. Web Automation normally keeps videos, logs and screenshots for 30 days.](privacy-advisories.md#testmu-ai) |

## Automation and agents

| Entry and primary link | Review result | Evidence or remaining question |
| --- | --- | --- |
| [Browser Use](https://browser-use.com/) | Open question | Which page observations reach the selected model provider? |
| [Browser Use Cloud](https://cloud.browser-use.com/) | Open question | When are task outputs and profile snapshots deleted? |
| [Stagehand](https://www.stagehand.dev/) | Open question | Which observations leave the local browser when a model is called? |
| [Notte](https://www.notte.cc/) | Open question | Who can access session recordings, files and saved profiles? |
| [ClawEngine.ai](https://clawengine.ai/) | Open question | How are browser downloads separated across team members and backups? |
| [DrissionPage](https://www.drissionpage.cn/) | Open question | How is session data handled when switching between browser and HTTP modes? |
| [Alibaba Page Agent](https://github.com/alibaba/page-agent) | Data transfer | [The test API processes data via Alibaba Cloud. A configured remote model receives task data.](privacy-advisories.md#alibaba-page-agent) |
| [Blood Browser](https://bloodbrowser.context.dev/) | Data transfer | [In agent mode the selected model endpoint receives the prompt and tool results, potentially including private page content.](privacy-advisories.md#blood-browser) |
| [Browser Harness](https://github.com/browser-use/browser-harness) | Telemetry or logs | [The Browser Harness CLI documents opt-out anonymous telemetry.](privacy-advisories.md#browser-harness) |
| [Browser Harness JS](https://github.com/browser-use/browser-harness-js) | Access or retention | [The JavaScript bridge keeps a browser session alive across commands until stopped.](privacy-advisories.md#browser-harness-js) |
| [Browserbase MCP example](https://github.com/browserbase/mcp-server-browserbase) | Access or retention | [The MCP server documents context persistence as enabled by default.](privacy-advisories.md#browserbase-mcp-example) |
| [ChatGPT Atlas](https://openai.com/index/introducing-chatgpt-atlas/) | Scope limitation | [Retired browser. Deleting ChatGPT chats does not erase Atlas browser memories or cookies.](privacy-advisories.md#chatgpt-atlas) |
| [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/) | Scope limitation | [Exposed remote debugging can compromise browser cookies. Chrome tightened defaults in version 136.](privacy-advisories.md#chrome-devtools-protocol) |
| [Comet](https://www.perplexity.ai/comet) | Historical finding | [Brave reported a fix for a 2025 assistant disclosure. Comet also offers site-specific task restrictions.](privacy-advisories.md#comet) |
| [CUAWright](https://github.com/microsoft/CUAWright) | Access or retention | [CUAWright writes run trajectories and screenshots to disk for inspection.](privacy-advisories.md#cuawright) |
| [ego(lite)](https://lite.ego.app/) | Access or retention | [Connected agents can use accounts already signed in to ego(lite).](privacy-advisories.md#ego-lite) |
| [ExecuteAutomation Playwright MCP](https://github.com/executeautomation/mcp-playwright) | Telemetry or logs | [In stdio mode the server redirects logs to a file in the user’s home directory.](privacy-advisories.md#executeautomation-playwright-mcp) |
| [HyperAgent](https://github.com/hyperbrowserai/HyperAgent) | Access or retention | [Optional visual mode adds screenshots and overlays to agent observations.](privacy-advisories.md#hyperagent) |
| [Lightpanda](https://github.com/lightpanda-io/browser) | Telemetry or logs | [Lightpanda discloses open-source browser usage telemetry and crash reports.](privacy-advisories.md#lightpanda) |
| [Linked Helper](https://www.linkedhelper.com/) | Access or retention | [Standalone Linked Helper stores collected account data in a local database.](privacy-advisories.md#linked-helper) |
| [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) | Access or retention | [The default persistent profile can retain signed-in sessions between tasks.](privacy-advisories.md#microsoft-playwright-mcp) |
| [Mini-browser](https://github.com/runablehq/mini-browser) | Access or retention | [The screenshot command defaults to shot.png in the working directory. Recordings also produce files.](privacy-advisories.md#mini-browser) |
| [SLSA](https://slsa.dev/spec/v1.2/provenance) | Reference | Assess implementations and artifact hosts separately. |
| [Model Context Protocol](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [NanoBrowser](https://github.com/nanobrowser/nanobrowser) | Data transfer | [AI tasks send screenshots and HTML to the chosen model provider. Analytics starts enabled.](privacy-advisories.md#nanobrowser) |
| [Noi](https://github.com/lencx/Noi) | Access or retention | [Noi documents local retention of history, prompts and settings.](privacy-advisories.md#noi) |
| [OpenTabs](https://github.com/opentabs-dev/opentabs) | Telemetry or logs | [OpenTabs discloses opt-out anonymous telemetry and a local audit log.](privacy-advisories.md#opentabs) |
| [Playwright](https://playwright.dev/docs/browsers) | Access or retention | [Saved traces may expose request and response bodies, headers and page state.](privacy-advisories.md#playwright) |
| [Playwright Computer Use](https://github.com/invariantlabs-ai/playwright-computer-use) | Data transfer | [The demo uploads converted conversation messages to Invariant when its API key is configured.](privacy-advisories.md#playwright-computer-use) |
| [Puppeteer](https://pptr.dev/faq) | Access or retention | [Optional protocol debugging logs can include sensitive browser information.](privacy-advisories.md#puppeteer) |
| [Puppeteer examples](https://github.com/puppeteer/examples) | Access or retention | [The crawlsite example logs page URLs and writes crawl.json. Screenshots are optional.](privacy-advisories.md#puppeteer-examples) |
| [Pydoll](https://github.com/autoscrape-labs/pydoll) | Access or retention | [HAR recording can preserve requests and response data beyond a browser session.](privacy-advisories.md#pydoll) |
| [ROM](https://github.com/Rxflex/rom) | Scope limitation | [Repeated evaluations in one native RomRuntime share cookies, storage and global state.](privacy-advisories.md#rom) |
| [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/) | Telemetry or logs | [Selenium Manager reports usage statistics to Plausible unless opted out.](privacy-advisories.md#selenium-webdriver) |
| [Selenium Wire](https://github.com/wkeeling/selenium-wire) | Access or retention | [Captured requests and responses are written to the system temporary directory by default.](privacy-advisories.md#selenium-wire) |
| [SeleniumBase](https://seleniumbase.io/) | Access or retention | [Test failures can save screenshots and logs in the local latest_logs directory.](privacy-advisories.md#seleniumbase) |
| [Skyvern](https://github.com/Skyvern-AI/skyvern) | Telemetry or logs | [Skyvern documents usage telemetry with an opt-out for self-hosted instances.](privacy-advisories.md#skyvern) |
| [Tandem Browser](https://github.com/hydro13/tandem-browser) | Access or retention | [The agent can share the browser’s active tabs, cookies and signed-in sessions.](privacy-advisories.md#tandem-browser) |
| [Vibetest MCP](https://github.com/browser-use/vibetest-use) | Data transfer | [The summarizer can send agent tasks and findings to Google Gemini.](privacy-advisories.md#vibetest-mcp) |
| [WebDriver BiDi](https://www.w3.org/TR/webdriver-bidi/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [WebDriver Classic](https://www.w3.org/TR/webdriver2/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |

## Web extraction

| Entry and primary link | Review result | Evidence or remaining question |
| --- | --- | --- |
| [Browse AI](https://www.browse.ai/) | Open question | Are previous robot runs removed when a monitored page is deleted? |
| [Axiom.ai](https://axiom.ai/) | Open question | Which browser inputs are copied into cloud run logs? |
| [Octoparse](https://www.octoparse.com/) | Open question | What task data is synchronized when a local run is selected? |
| [ParseHub](https://www.parsehub.com/) | Open question | Can a shared project expose earlier run results? |
| [Zyte API](https://www.zyte.com/zyte-api) | Open question | How long do diagnostic copies of rendered pages persist? |
| [Jina Reader](https://jina.ai/reader/) | Open question | Which URL components enter shared cache keys and logs? |
| [Context.dev](https://www.context.dev/) | Open question | Which search queries and monitor snapshots remain after deletion? |
| [Diffbot Extract](https://www.diffbot.com/products/extract) | Open question | How long are submitted URLs and returned entities stored? |
| [Tavily](https://www.tavily.com/) | Open question | Are submitted URLs retained separately from search queries? |
| [ScrapeGraphAI API](https://scrapegraphai.com/) | Open question | How long are submitted prompts and page contents kept in API history? |
| [Kadoa](https://www.kadoa.com/) | Open question | How are superseded records removed from historical datasets? |
| [Web Scraper Cloud](https://webscraper.io/) | Open question | Does deleting a sitemap revoke earlier export links? |
| [Crawlbase](https://crawlbase.com/) | Open question | How long do failed deliveries remain in the retry queue? |
| [Gaffa](https://gaffa.dev/) | Open question | Are action inputs included in browser diagnostics? |
| [GcrawlAI](https://gcrawlai.com/) | Open question | When do stored crawl results expire? |
| [HasData](https://hasdata.com/) | Open question | How long do job exports remain accessible after cancellation? |
| [Houyi Collector](https://www.houyicaiji.com/) | Open question | Which task definitions sync to the account when data stays local? |
| [Keydatas](https://www.keydatas.com/) | Open question | What access to connected publishing systems survives task deletion? |
| [Locoy](https://www.locoy.com/) | Open question | Which local project files store publishing credentials? |
| [Nimble](https://www.nimbleway.com/) | Open question | Can query logs be deleted independently of extracted content? |
| [Olostep](https://www.olostep.com/) | Open question | How long can a generated screenshot be retrieved? |
| [Parse (parse.bot)](https://parse.bot/) | Open question | What is the deletion schedule for remaining accounts and stored results after shutdown? |
| [Scrape.do](https://scrape.do/) | Open question | Do ready-made endpoints and general requests share a retention policy? |
| [ScrapeBadger](https://scrapebadger.com/) | Open question | What information from request parameters appears in usage history? |
| [ScraperAPI](https://www.scraperapi.com/) | Open question | When do asynchronous result links expire? |
| [Scrapfly](https://scrapfly.io/) | Open question | Can a user remove associated screenshots along with a request trace? |
| [ScrapingAnt](https://scrapingant.com/) | Open question | Does the service retain rendered pages independently of request logs? |
| [ScrapingBee](https://www.scrapingbee.com/) | Open question | What content is passed to model providers during AI extraction? |
| [Scrapingdog](https://www.scrapingdog.com/) | Open question | How long are parameters retained for dedicated search endpoints? |
| [Spider Cloud](https://spider.cloud/) | Open question | How long are intermediate crawl pages stored? |
| [WebCrawlerAPI](https://webcrawlerapi.com/) | Open question | Does deleting a crawl also invalidate exported files? |
| [WebScrapingAPI](https://www.webscrapingapi.com/) | Open question | Which parameters persist in marketplace request logs? |
| [ZenRows](https://www.zenrows.com/) | Open question | Does removing a monitor also erase its earlier snapshots? |
| [Crawl4AI](https://docs.crawl4ai.com/) | Open question | Which results are cached locally or passed to a configured model provider? |
| [Scrapling](https://scrapling.readthedocs.io/en/latest/) | Open question | What session data and checkpoints remain after a spider stops? |
| [Crawlee for Python](https://crawlee.dev/python/) | Open question | Which run data persists in the Python storage backend? |
| [feapder](https://feapder.com/) | Open question | Which fields reach shared queues and monitoring logs? |
| [scrapy-redis](https://scrapy-redis.readthedocs.io/en/latest/) | Open question | Who can read queued requests and how long do completed runs remain in Redis? |
| [selectolax](https://selectolax.readthedocs.io/en/latest/) | Component | A local parsing library. Check input decoding and the installed Lexbor build. |
| [jsoup](https://jsoup.org/) | Component | Separate fetching a URL from parsing a supplied string. |
| [Nokogiri](https://nokogiri.org/) | Component | Record the selected backend and its native library versions. |
| [goquery](https://pkg.go.dev/github.com/PuerkitoBio/goquery) | Component | The caller selects the input reader and performs any required transcoding. |
| [Parsel](https://parsel.readthedocs.io/en/latest/) | Component | Distinguish local selection from the application supplying the document. |
| [Apify](https://docs.apify.com/) | Access or retention | [Anyone with a resource ID may read data when the corresponding sharing mode is enabled.](privacy-advisories.md#apify) |
| [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) | Component | Review the installed version, dependency advisories and the application supplying input. |
| [Cheerio](https://cheerio.js.org/docs/basics/loading/) | Component | Review the installed version, dependency advisories and the application supplying input. |
| [Colly](https://github.com/gocolly/colly) | Access or retention | [Enabling the disk cache can leave copies of GET responses in the configured directory.](privacy-advisories.md#colly) |
| [Crawlee](https://crawlee.dev/js/docs/quick-start) | Access or retention | [Local Crawlee runs can persist extracted data in the working directory.](privacy-advisories.md#crawlee) |
| [Firecrawl](https://github.com/firecrawl/firecrawl) | Data transfer | [Hosted scraping can involve third-party data providers. Check routing and zero retention settings.](privacy-advisories.md#firecrawl) |
| [Firecrawl Simple](https://github.com/devflowinc/firecrawl-simple) | Access or retention | [The Redis queue sets a 25-hour removal age for both completed and failed jobs.](privacy-advisories.md#firecrawl-simple) |
| [lxml](https://lxml.de/parsing.html) | Historical finding | [Historical local file disclosure risk in two XML parser defaults before lxml 6.1.0 (CVE-2026-41066).](privacy-advisories.md#lxml) |
| [Pipet](https://github.com/bjesus/pipet) | Access or retention | [An HTML pipe can pass the entire selected element to a downstream command.](privacy-advisories.md#pipet) |
| [Readability](https://github.com/mozilla/readability) | Component | Review the installed version, dependency advisories and the application supplying input. |
| [HTTPX](https://www.python-httpx.org/) | Open question | Which request fields appear in client and transport debug logs under each supported configuration? |
| [aiohttp](https://docs.aiohttp.org/en/stable/) | Open question | Which cookies survive a session boundary when applications supply their own cookie jar? |
| [curl](https://curl.se/) | Open question | Which URL parameters and headers persist in verbose and trace files across packaged curl versions? |
| [jq](https://jqlang.org/) | Open question | Which malformed input fragments appear on standard error when processing sensitive JSON in automated jobs? |
| [Requests](https://requests.readthedocs.io/en/latest/) | Historical finding | [Historical credential exposure in Requests before 2.32.4 (CVE-2024-47081).](privacy-advisories.md#requests) |
| [RSSHub](https://github.com/DIYgod/RSSHub) | Access or retention | [RSSHub defaults to an in-memory cache with separate route and content expiration settings.](privacy-advisories.md#rsshub) |
| [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) | Telemetry or logs | [The Python project discloses usage telemetry with an opt-out.](privacy-advisories.md#scrapegraphai) |
| [ScrapeServ](https://github.com/goodreasonai/ScrapeServ) | Access or retention | [A successful response can bundle page data, headers and multiple screenshots.](privacy-advisories.md#scrapeserv) |
| [Scrapy](https://docs.scrapy.org/en/latest/topics/dynamic-content.html) | Historical finding | [Scrapy before 2.11.2 could expose local file data through unsafe redirect handling.](privacy-advisories.md#scrapy) |
| [SearchApi](https://www.searchapi.io/docs/google) | Telemetry or logs | [SearchApi logs full IP addresses for account access checks.](privacy-advisories.md#searchapi) |
| [Thunderbit](https://thunderbit.com/blog/scraping-content-from-other-websites) | Data transfer | [Thunderbit says extraction sends target page HTML to Google Gemini for processing.](privacy-advisories.md#thunderbit) |
| [Trafilatura](https://github.com/adbar/trafilatura) | Component | Review the installed version, dependency advisories and the application supplying input. |
| [WebMainBench](https://github.com/opendatalab/WebMainBench) | Access or retention | [The benchmark can save original samples alongside extraction outputs in a results dataset.](privacy-advisories.md#webmainbench) |
| [Xberg](https://github.com/xberg-io/xberg) | Component | Review the installed version, dependency advisories and the application supplying input. |
| [Zapier](https://help.zapier.com/hc/en-us/articles/22234847450893-Classic-Zaps-quick-start-guide) | Access or retention | [Zap history retains automation run data. The retention period depends on plan and settings.](privacy-advisories.md#zapier) |

## Research extensions

| Entry and primary link | Review result | Evidence or remaining question |
| --- | --- | --- |
| [Adobe Flash Player](https://www.adobe.com/products/flashplayer/end-of-life.html) | Open question | Which editions retained local shared objects independently of browser cookies? |
| [Awesome Browser Extensions for OSINT](https://github.com/osinttoolsio/Awesome-Browser-Extensions-for-OSINT) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Chameleon](https://addons.mozilla.org/en-US/firefox/addon/chameleon-ext/) | Data transfer | [Chameleon 0.22.89.1 for Firefox tried sereneblue.github.io on installation. Optional IP settings use geoip-lookup.vercel.app.](privacy-advisories.md#chameleon) |
| [Chrome extension source viewer](https://chromewebstore.google.com/detail/chrome-extension-source-v/jifpbeccnghkjeaalbbjmodiffmgedin) | Data transfer | [The web viewer can proxy download URLs. Chrome and Firefox 1.7.1 leave them unchanged in the reviewed helper.](privacy-advisories.md#chrome-extension-source-viewer) |
| [ClearURLs](https://addons.mozilla.org/en-US/firefox/addon/clearurls/) | Telemetry or logs | [ClearURLs 1.28.0 for Firefox tried rules2.clearurls.xyz after installation and restart. URL logging defaults to off.](privacy-advisories.md#clearurls) |
| [Hunchly](https://hunch.ly/) | Access or retention | [Hunchly 2.7.1 for Chrome requests page capture, cookies and native messaging. Active capture can preserve sensitive page content.](privacy-advisories.md#hunchly) |
| [IP Address and Domain Information](https://addons.mozilla.org/en-US/firefox/addon/ip-address-and-domain-info/) | Data transfer | [DNSlytics 4.0.6.7 for Chrome tried addon.dnslytics.uk on My IP before and after restart. Firefox 4.0.6.6 contains the lookup code.](privacy-advisories.md#dnslytics) |
| [LocalCDN](https://addons.mozilla.org/en-US/firefox/addon/localcdn-fork-of-decentraleyes/) | Scope limitation | [LocalCDN 2.6.87 for Firefox leaves missing-resource blocking off. The Chrome listing reviewed describes an unofficial release.](privacy-advisories.md#localcdn) |
| [NoScript](https://addons.mozilla.org/en-US/firefox/addon/noscript/) | Data transfer | [NoScript 13.6.38 for Chrome reused Site Info consent after restart and tried noscript.net. Firefox 13.6.40 shares the consent code.](privacy-advisories.md#noscript) |
| [Resurrect Pages](https://addons.mozilla.org/en-US/firefox/addon/resurrect-pages/) | Data transfer | [Resurrect Pages 10 for Firefox can include the target URL in a request to one of five archive services.](privacy-advisories.md#resurrect-pages) |
| [Tampermonkey](https://addons.mozilla.org/en-US/firefox/addon/tampermonkey/) | Telemetry or logs | [Tampermonkey 5.5.1 kept the local Matomo visitor ID after opt-out. In a simulated day, a sampled Chrome settings tab still attempted a ping. Reload it after opting out.](privacy-advisories.md#tampermonkey) |
| [Wayback Machine](https://chromewebstore.google.com/detail/wayback-machine/fpnmgdkabkmnadcjpehmlllkndpkmiak) | Data transfer | [Bookmark access enables auto-save in Chrome 3.4.9 and Firefox 3.2. Both Firefox signer chains validate with Mozilla’s replacement intermediate.](privacy-advisories.md#wayback-machine) |
| [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer) | Access or retention | [Zeeschuimer for Firefox supports local files and upload to a 4CAT server. Its interface lists ten recent uploads.](privacy-advisories.md#zeeschuimer) |

## Research tools and references

| Entry and primary link | Review result | Evidence or remaining question |
| --- | --- | --- |
| [ApiFlash](https://apiflash.com/) | Open question | Does a fresh request invalidate older cached images and their URLs? |
| [Screenshot Machine](https://www.screenshotmachine.com/) | Open question | How long are PDF conversions retained compared with cached images? |
| [ScreenshotAPI.to](https://screenshotapi.to/) | Open question | How long do output URLs remain accessible after a monitoring job ends? |
| [Screenshotlayer](https://screenshotlayer.com/) | Open question | When are request logs deleted relative to the image cache? |
| [ScreenshotOne](https://screenshotone.com/) | Open question | What remains in provider storage after delivery to customer storage? |
| [ScreenshotAPI.net](https://www.screenshotapi.net/) | Open question | Does deleting a scheduled job remove its capture history and exports? |
| [AmIUnique](https://amiunique.org/) | Telemetry or logs | [AmIUnique uses a four-month cookie to link visits and a five-minute cookie to avoid repeat measurements.](privacy-advisories.md#amiunique) |
| [ArchiveBox](https://archivebox.io/) | Access or retention | [Authenticated captures and browser profile material can expose private account data.](privacy-advisories.md#archivebox) |
| [Bing](https://www.bing.com/) | Access or retention | [Bing search history can include queries, dates and sites visited from results.](privacy-advisories.md#bing) |
| [Blacklight](https://themarkup.org/blacklight) | Access or retention | [Blacklight can return cached results. The 24–48 hour interval comes from a 2024 publication.](privacy-advisories.md#blacklight) |
| [Android System WebView](https://play.google.com/store/apps/details?id=com.google.android.webview) | Component | Check the active provider package and version. Google Play can update the component independently of the host app. |
| [GeckoView](https://mozilla.github.io/geckoview/) | Component | The developer selects a Mozilla Maven dependency and ships the library with the app. Check the installed app build. |
| [WKWebView](https://developer.apple.com/documentation/webkit/wkwebview) | Component | Record the installed system WebKit version alongside the app and OS release. |
| [Microsoft Edge WebView2](https://developer.microsoft.com/en-us/microsoft-edge/webview2/) | Component | Evergreen updates a shared runtime automatically. With Fixed Version the application distributor supplies runtime updates. |
| [Amazon WebView for Fire TV](https://developer.amazon.com/docs/fire-tv/web-hybrid-app-faq) | Component | Check the AWV build on the specific Fire OS device. A Silk version alone cannot establish the embedded version. |
| [Chromium Embedded Framework (CEF)](https://github.com/chromiumembedded/cef) | Component | Identify the CEF binary distribution included with the app and its Chromium branch. Updating desktop Chrome does not replace those libraries. |
| [Qt WebEngine](https://doc.qt.io/qt-6/qtwebengine-index.html) | Component | Qt selects a Chromium baseline and applies later security patches. Check the Qt WebEngine version and patch level together. |
| [Electron](https://www.electronjs.org/docs/latest/) | Component | Check the Electron version shipped by the application and map it to Chromium using the Electron releases table. |
| [WPE WebKit](https://wpewebkit.org/) | Component | Compare the device package with WPE releases and vendor patches. A Safari release number does not identify a WPE build. |
| [WebKitGTK](https://webkitgtk.org/) | Component | Compare the installed WebKitGTK package with upstream releases and the distribution’s patch history. |
| [Ultralight](https://ultralig.ht/) | Component | Check the SDK shipped with the host application. The renderer follows Ultralight releases independently of system WebKit. |
| [Tauri](https://v2.tauri.app/) | Component | Check the platform WebView separately from Tauri. A Windows installer can also ship a fixed WebView2 runtime. |
| [NW.js](https://nwjs.io/) | Component | Match the packaged NW.js version to its Chromium and Node.js versions in the project release notes. |
| [Blink](https://www.chromium.org/blink/) | Component | Attribute collection to the embedding application and version before warning about an engine. |
| [Brave Search](https://search.brave.com/) | Data transfer | [Optional local results use your IP address to estimate location.](privacy-advisories.md#brave-search) |
| [Browser Release Calendar](https://browsercalendar.com/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Browser Versions](https://patrickbrosset.com/lab/browser-versions/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Browsersl.ist](https://browsersl.ist/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Browserslist](https://github.com/browserslist/browserslist) | Component | Review the installed version, dependency advisories and the application supplying input. |
| [Browsertrix Crawler](https://crawler.docs.browsertrix.com/user-guide/qa/) | Access or retention | [Browsertrix profiles may contain session cookies. Check collection visibility separately before sharing captures.](privacy-advisories.md#browsertrix-crawler) |
| [Choosing the Right Browser for Your Investigations](https://hackers-arise.com/open-source-intelligence-osint-choosing-the-right-browser-for-your-investigations/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Chrome for Testing data files](https://github.com/GoogleChromeLabs/chrome-for-testing) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Chrome Releases](https://chromereleases.googleblog.com/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Chrome VersionHistory API](https://developer.chrome.com/docs/web-platform/versionhistory/reference) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Chromium Dash](https://chromiumdash.appspot.com/releases) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [CreepJS](https://github.com/abrahamjuliot/creepjs) | Scope limitation | [The fingerprint report displays a fingerprint ID and a similarity value that can link shared results.](privacy-advisories.md#creepjs) |
| [EFF Cover Your Tracks](https://coveryourtracks.eff.org/about) | Telemetry or logs | [The fingerprint test collects browser attributes and a hashed IP value for research.](privacy-advisories.md#eff-cover-your-tracks) |
| [Firefox release archive](https://www.firefox.com/en-US/releases/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Firefox Release Calendar](https://whattrainisitnow.com/calendar/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Gecko](https://source.firefox.dev/docs/overview/gecko.html) | Component | Attribute collection to the embedding application and version before warning about an engine. |
| [Google Search](https://www.google.com/) | Access or retention | [Account activity controls can retain searches and related location information.](privacy-advisories.md#google-search) |
| [Huginn](https://github.com/huginn/huginn) | Access or retention | [Self-hosted agents can persist event data according to their retention schedule.](privacy-advisories.md#huginn) |
| [Internet Archive Wayback Machine](https://web.archive.org/) | Historical finding | [In 2024 an Internet Archive breach exposed email addresses, screen names and password hashes.](privacy-advisories.md#internet-archive-wayback-machine) |
| [isbot](https://github.com/omrilotan/isbot) | Component | Review the installed version, dependency advisories and the application supplying input. |
| [JA3](https://engineering.salesforce.com/tls-fingerprinting-with-ja3-and-ja3s-247362855967/) | Scope limitation | [TLS handshakes can expose a recognizable client pattern even when the application payload is encrypted.](privacy-advisories.md#ja3) |
| [JA4+](https://foxio.io/blog/ja4-network-fingerprinting) | Scope limitation | [The JA4H component can support linking activity across requests on a site.](privacy-advisories.md#ja4-plus) |
| [JavaScriptCore](https://docs.webkit.org/Deep%20Dive/JSC/JavaScriptCore.html) | Component | Attribute collection to the embedding application and version before warning about an engine. |
| [Marginalia Search](https://marginalia-search.com/) | Telemetry or logs | [Marginalia documents retaining access logs containing IP addresses for up to 24 hours.](privacy-advisories.md#marginalia) |
| [MDN browser compatibility data](https://github.com/mdn/browser-compat-data) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Microsoft Edge stable channel notes](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnote-stable-channel) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Mojeek](https://www.mojeek.com/) | Telemetry or logs | [Mojeek website logs include search terms for 90 days. API customers can choose zero query retention.](privacy-advisories.md#mojeek) |
| [OpenWPM](https://github.com/openwpm/OpenWPM) | Access or retention | [Configured measurements can write profile cookies to the crawl database.](privacy-advisories.md#openwpm) |
| [Page Deltas](https://pagedeltas.com/) | Data transfer | [Page Deltas lists Cloudflare R2 for snapshots and xAI for classifying and summarizing changes.](privacy-advisories.md#page-deltas) |
| [PeekVoya](https://peekvoya.com/) | Data transfer | [Lookups send a Facebook username or ID to a third party. When logging is enabled, the lookup can be linked to a visitor ID and IP address.](privacy-advisories.md#peekvoya) |
| [Perma.cc](https://perma.cc/about) | Access or retention | [Perma records are generally public by default to anyone with the link.](privacy-advisories.md#perma-cc) |
| [PrivacyTests](https://privacytests.org/) | Scope limitation | [The local Mac test runner may require Full Disk Access for Terminal. Reading published results requires no such permission.](privacy-advisories.md#privacytests) |
| [Public API Lists](https://github.com/public-api-lists/public-api-lists) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Safari release notes](https://developer.apple.com/documentation/safari-release-notes) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [SpiderMonkey](https://spidermonkey.dev/docs/) | Component | Attribute collection to the embedding application and version before warning about an engine. |
| [Startpage](https://www.startpage.com/) | Data transfer | [Startpage forwards queries anonymously to partners such as Google and Bing.](privacy-advisories.md#startpage) |
| [Stillio](https://www.stillio.com/) | Access or retention | [A Stillio webpage link exposes all its screenshots. Optional Google Drive sync creates separate copies.](privacy-advisories.md#stillio) |
| [Truth Hounds OSINT Tools Guide](https://truth-hounds.org/compendium/) | Reference | Specification, release reference or reading resource. Assess the implementation or host separately. |
| [Tsurugi Linux](https://tsurugi-linux.org/tsurugi_linux.php) | Scope limitation | [The documented LAB live session lacks password protection for its default user.](privacy-advisories.md#tsurugi-linux) |
| [V8](https://v8.dev/docs) | Component | Attribute collection to the embedding application and version before warning about an engine. |
| [Visualping](https://visualping.io/) | Access or retention | [Visualping keeps notification history for three months by default. Business monitors can use 12 months.](privacy-advisories.md#visualping) |
| [web-platform-tests](https://github.com/web-platform-tests/wpt) | Access or retention | [Generated WPT reports can retain run metadata, test names and failure messages.](privacy-advisories.md#web-platform-tests) |
| [WebKit](https://docs.webkit.org/) | Component | Attribute collection to the embedding application and version before warning about an engine. |
| [Yandex Search](https://yandex.com/) | Sensitive use warning | [Potentially unsafe for sensitive searches. Yandex uses previous queries and result clicks for personalization. Keep confidential terms out of searches.](privacy-advisories.md#yandex-search) |

## Publications

| Entry and primary link | Review result | Evidence or remaining question |
| --- | --- | --- |
| [Assessing Web Fingerprinting Risk · WWW 2024](https://research.google/pubs/assessing-web-fingerprinting-risk/) | Reference | Research citation. The publication is not an installed product. |
| [Beyond the Crawl, WWW 2025](https://research.google/pubs/beyond-the-crawl-unmasking-browser-fingerprinting-in-real-user-interactions/) | Reference | Research citation. The publication is not an installed product. |
| [FP-Scanner · USENIX Security 2018](https://www.usenix.org/conference/usenixsecurity18/presentation/vastel) | Reference | Research citation. The publication is not an installed product. |
| [ReporTor · 2026](https://petsymposium.org/popets/2026/popets-2026-0020.php) | Reference | Research citation. |
| [Manifest V3 and ad blocking · 2026](https://petsymposium.org/popets/2026/popets-2026-0027.php) | Reference | Research citation. |
| [Tracking on government sites · 2026](https://petsymposium.org/popets/2026/popets-2026-0039.php) | Reference | Research citation. |
| [Fingerprinting awareness · 2026](https://petsymposium.org/popets/2026/popets-2026-0054.php) | Reference | Research citation. |
| [Entropy and fingerprinting risk · 2026](https://petsymposium.org/popets/2026/popets-2026-0102.php) | Reference | Research citation. |
| [Comparing tracking detectors · 2026](https://petsymposium.org/popets/2026/popets-2026-0122.php) | Reference | Research citation. |
| [WebSP-Eval · 2026](https://petsymposium.org/popets/2026/popets-2026-0140.php) | Reference | Research citation. |
| [HTTP response headers and tracking · 2025](https://petsymposium.org/popets/2025/popets-2025-0007.php) | Reference | Research citation. |
| [Demographics and browser uniqueness · 2025](https://petsymposium.org/popets/2025/popets-2025-0038.php) | Reference | Research citation. |
| [Consent across visits · 2025](https://petsymposium.org/popets/2025/popets-2025-0138.php) | Reference | Research citation. |
| [WebViews and mobile tracking · 2025](https://petsymposium.org/popets/2025/popets-2025-0155.php) | Reference | Research citation. |
| [Behavioral fingerprinting · 2025](https://petsymposium.org/popets/2025/popets-2025-0158.php) | Reference | Research citation. |
| [Cookie banner tools · 2024](https://petsymposium.org/popets/2024/popets-2024-0002.php) | Reference | Research citation. |
| [Personalized consent interfaces · 2024](https://petsymposium.org/popets/2024/popets-2024-0011.php) | Reference | Research citation. |
| [CookieBlock usability · 2024](https://petsymposium.org/popets/2024/popets-2024-0012.php) | Reference | Research citation. |
| [Privacy Pioneer · 2024](https://petsymposium.org/popets/2024/popets-2024-0048.php) | Reference | Research citation. |
| [Meta tracking accuracy · 2024](https://petsymposium.org/popets/2024/popets-2024-0086.php) | Reference | Research citation. |
| [FP-tracer · 2024](https://petsymposium.org/popets/2024/popets-2024-0092.php) | Reference | Research citation. |
| [Cookie category labels · 2024](https://petsymposium.org/popets/2024/popets-2024-0093.php) | Reference | Research citation. |
| [Server-side tracking · 2024](https://petsymposium.org/popets/2024/popets-2024-0125.php) | Reference | Research citation. |
| [Choosing third-party services · 2023](https://petsymposium.org/popets/2023/popets-2023-0002.php) | Reference | Research citation. |
| [Android browser privacy · 2023](https://petsymposium.org/popets/2023/popets-2023-0003.php) | Reference | Research citation. |
| [Website owner responses · 2023](https://petsymposium.org/popets/2023/popets-2023-0051.php) | Reference | Research citation. |
| [DRM and browser privacy · 2023](https://petsymposium.org/popets/2023/popets-2023-0112.php) | Reference | Research citation. |
| [OmniCrawl · 2022](https://petsymposium.org/popets/2022/popets-2022-0012.php) | Reference | Research citation. |
| [Opt-out link visibility · 2022](https://petsymposium.org/popets/2022/popets-2022-0030.php) | Reference | Research citation. |
| [Tor adoption nudges · 2022](https://petsymposium.org/popets/2022/popets-2022-0040.php) | Reference | Research citation. |
| [Marketing email consent · 2022](https://petsymposium.org/popets/2022/popets-2022-0046.php) | Reference | Research citation. |
| [FP-Radar · 2022](https://petsymposium.org/popets/2022/popets-2022-0056.php) | Reference | Research citation. |
| [Cookie respawning · 2022](https://petsymposium.org/popets/2022/popets-2022-0063.php) | Reference | Research citation. |
| [Consent platform defaults · 2022](https://petsymposium.org/popets/2022/popets-2022-0082.php) | Reference | Research citation. |
| [Predicting site breakage · 2022](https://petsymposium.org/popets/2022/popets-2022-0096.php) | Reference | Research citation. |
| [Fingerprinting code in the wild · 2021](https://petsymposium.org/popets/2021/popets-2021-0004.php) | Reference | Research citation. |
| [Misconceptions about privacy tools · 2021](https://petsymposium.org/popets/2021/popets-2021-0049.php) | Reference | Research citation. |
| [Managing intrusive practices · 2021](https://petsymposium.org/popets/2021/popets-2021-0082.php) | Reference | Research citation. |
| [Mobile and desktop tracking · 2020](https://petsymposium.org/popets/2020/popets-2020-0016.php) | Reference | Research citation. |
| [Invisible pixels and filter lists · 2020](https://petsymposium.org/popets/2020/popets-2020-0038.php) | Reference | Research citation. |
| [Longitudinal browser fingerprints · 2020](https://petsymposium.org/popets/2020/popets-2020-0041.php) | Reference | Research citation. |
| [Third-party access to page data · 2020](https://petsymposium.org/popets/2020/popets-2020-0070.php) | Reference | Research citation. |
| [Four years of cookie regulation · 2019](https://petsymposium.org/popets/2019/popets-2019-0023.php) | Reference | Research citation. |
| [QUIC and browser state · 2019](https://petsymposium.org/popets/2019/popets-2019-0046.php) | Reference | Research citation. |
| [CERTainty · 2023](https://petsymposium.org/popets/2023/popets-2023-0073.php) | Reference | Research citation. |
| [Web architecture · 2004](https://www.w3.org/TR/webarch/) | Reference | Research citation. |
| [RDFa Core 1.1 · 2015](https://www.w3.org/TR/rdfa-core/) | Reference | Research citation. |
| [Ethical Web Principles · 2024](https://www.w3.org/TR/ethical-web-principles/) | Reference | Research citation. |
| [Memento RFC 7089 · 2013](https://www.rfc-editor.org/rfc/rfc7089.html) | Reference | Research citation. |
| [TLS browser behavior · 2019](https://www.nist.gov/publications/browser-fingerprinting-using-combinatorial-sequence-testing) | Reference | Research citation. |
| [FP-STALKER · 2018](https://ieeexplore.ieee.org/document/8418634/) | Reference | Research citation. The publication is not an installed product. |
| [Mozilla · Fingerprinting in the Wild · 2026](https://fingerprinting.study/) | Reference | Research citation. The publication is not an installed product. |
| [State of the Krawlers, USENIX Security 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/stafeev) | Reference | Research citation. The publication is not an installed product. |
| [Taming the Shape Shifter · 2020](https://researchconnect.stonybrook.edu/en/publications/short-paper-taming-the-shape-shifter-detecting-anti-fingerprintin/) | Reference | Research citation. The publication is not an installed product. |
| [W3C · Mitigating Browser Fingerprinting in Web Specifications](https://www.w3.org/TR/fingerprinting-guidance/) | Reference | Research citation. The publication is not an installed product. |
