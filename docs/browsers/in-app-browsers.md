# In-App Browsers

[Open this category](https://browsers.osintech.dev/#catalog?group=in-app-browsers) to compare how applications handle links. Each icon identifies the host app. A host update can change the implementation without changing the icon.

## How to interpret a record

A host can embed a WebView, present a system browser surface such as a Custom Tab or Safari view controller, or hand a link to another application. A mini app can have a separate runtime. See [embedded browsers](embedded.md). The UI alone cannot establish the engine, cookie sharing or tracking.

Check the OS, app version, link entry point, settings and evidence date. A store listing establishes identity only. Missing details remain open. A script observation cannot establish what a server retained. No apps were installed or instrumented for this review.

## Facebook In-App Browser

Opens links from Facebook. Meta documented its Android WebView rollout in September 2022. Meta described a bundled Chromium-based WebView on Android. Separate iOS observations date to August 2022.

[Primary evidence](https://engineering.fb.com/2022/09/30/android/launching-a-new-chromium-based-webview-for-android/) · [Supporting evidence 1](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Host app](https://apps.apple.com/us/app/id284882215)

## Instagram In-App Browser

Instagram opens links inside the app on Android and iPhone. Optional link history excludes chat links. An app-controlled browser was observed on iOS in 2022. The current engine remains unverified.

[Instagram Help Center](https://help.instagram.com/1076828371437103/) · [History settings](https://help.instagram.com/1335687273948910/) · [Historical iOS observation](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Host app](https://apps.apple.com/us/app/id389801252)

## X In-App Browser

X tested an iOS link view with post controls in October 2025. Availability can vary by build. Twitter used SFSafariViewController in an August 2022 iOS study. The 2025 X interface test does not establish its engine.

[Primary evidence](https://www.fastcompany.com/91425207/xs-ux-update-wants-to-save-your-links-from-social-medias-black-hole) · [Supporting evidence 1](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Supporting evidence 2](https://technastic.com/disable-in-app-browsers-android/) · [Host app](https://apps.apple.com/us/app/id333903271)

## TikTok In-App Browser

TikTok lets users clear website cookies and cached data through the browser menu or app settings. The March 2026 help page describes the in-app browser without specifying the engine.

[Primary evidence](https://ads.tiktok.com/resources/help/article/about-clear-cookies-and-cache-in-tiktoks-in-app-browser?lang=en) · [Supporting evidence 1](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Supporting evidence 2](https://play.google.com/store/apps/details?id=com.zhiliaoapp.musically) · [Supporting evidence 3](https://pure.rug.nl/ws/portalfiles/portal/630834016/proceedings.pdf#page=25) · [Host app](https://apps.apple.com/us/app/id835599320)

## Telegram Browser

Telegram supports multiple tabs and TON sites. It lets users switch between chats, websites and mini apps. The linked Android and iOS source revisions use Android WebView and WKWebView respectively. No release binary was tested.

[Primary evidence](https://telegram.org/blog/w3-browser-mini-app-store) · [Supporting evidence 1](https://telegram.org/blog/watch-apps-and-more) · [Supporting evidence 2](https://github.com/TelegramMessenger/Telegram-Android/blob/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7/TMessagesProj/src/main/java/org/telegram/ui/ArticleViewer.java#L15112) · [Supporting evidence 3](https://github.com/TelegramMessenger/Telegram-Android/blob/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7/TMessagesProj/src/main/java/org/telegram/ui/web/BotWebViewContainer.java#L4235-L4244) · [Supporting evidence 4](https://github.com/TelegramMessenger/Telegram-Android/blob/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7/TMessagesProj/src/main/java/org/telegram/ui/web/BrowserHistory.java#L118-L162) · [Supporting evidence 5](https://github.com/TelegramMessenger/Telegram-iOS/blob/4334a025cfdfcbf10ed5d98d5f07914797e7c19f/submodules/BrowserUI/Sources/BrowserWebContent.swift#L243-L309) · [Supporting evidence 6](https://core.telegram.org/bots/webapps) · [Host app](https://apps.apple.com/us/app/id686449807)

### History evidence

Telegram’s [browser settings announcement](https://telegram.org/blog/watch-apps-and-more) describes external browser selection and says history is not stored. The pinned Android [non-bot navigation callback](https://github.com/TelegramMessenger/Telegram-Android/blob/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7/TMessagesProj/src/main/java/org/telegram/ui/web/BotWebViewContainer.java#L4235-L4244) passes an entry to a [writer](https://github.com/TelegramMessenger/Telegram-Android/blob/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7/TMessagesProj/src/main/java/org/telegram/ui/web/BrowserHistory.java#L118-L162) that can serialize it to [webhistory.dat](https://github.com/TelegramMessenger/Telegram-Android/blob/4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7/TMessagesProj/src/main/java/org/telegram/ui/web/BrowserHistory.java#L50-L52). Code presence alone cannot confirm persistence in a released build. The [iOS client](https://github.com/TelegramMessenger/Telegram-iOS/blob/4334a025cfdfcbf10ed5d98d5f07914797e7c19f/submodules/BrowserUI/Sources/BrowserWebContent.swift#L243-L309) has a separate configuration. Check platform, version, entry point and settings before drawing a conclusion.

## WeChat In-App Browser

WeChat can open merchant pages inside the app and initiate payment through the JSAPI flow. WeChat Pay documents the internal browser separately from external mobile checkout.

[Primary evidence](https://pay.wechatpay.cn/doc/v3/merchant/4012791869) · [Supporting evidence 1](https://pay.wechatpay.cn/doc/v3/partner/4013334850) · [Supporting evidence 2](https://pay.wechatpay.cn/doc/v3/partner/4012079332) · [Supporting evidence 3](https://play.google.com/store/apps/details?id=com.tencent.mm) · [Supporting evidence 4](https://gist.github.com/ShinChven/8aa1953e4a559230bab874dd4ebe3ee7) · [Host app](https://apps.apple.com/us/app/id414478124)

## VK In-App Browser

VK can display external links inside the Android app. The store listing identifies the host application. Secondary sources describe in-app link handling. The engine and exact current settings remain unverified.

[Primary evidence](https://www.rustore.ru/catalog/app/com.vkontakte.android) · [Supporting evidence 1](https://ivankornev.com/ru/articles/technology-and-computing/computing/kak-otkryt-sayt-ili-vneshnyuyu-ssylku-vnutri-prilozheniya-vkontakte/) · [Supporting evidence 2](https://qna.habr.com/q/513868) · [Supporting evidence 3](https://github.com/VKCOM/vk-bridge/blob/master/packages/core/README.md) · [Host app](https://www.rustore.ru/catalog/app/com.vkontakte.android)

## Messenger In-App Browser

Opens links from Messenger conversations. The host and its settings differ from the Facebook app. On 16 January 2024 Open Web Advocacy recorded a bundled engine on Android and a WebView on iOS. Current engine versions remain unverified.

[Primary evidence](https://open-web-advocacy.org/files/OWA%20-%20DMA%20Interventions%20-%20In-App%20Browsers%20v1.2.pdf#page=46) · [Supporting evidence 1](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Supporting evidence 2](https://www.guidingtech.com/fix-messenger-links-not-opening-working-android-iphone/) · [Host app](https://apps.apple.com/us/app/id454638411)

## LinkedIn In-App Browser

LinkedIn can display an article while keeping reactions and other post controls accessible. On 16 January 2024 Open Web Advocacy observed Android Custom Tabs and an iOS WebView. A Custom Tab can use the selected browser provider.

[Primary evidence](https://open-web-advocacy.org/files/OWA%20-%20DMA%20Interventions%20-%20In-App%20Browsers%20v1.2.pdf#page=42) · [Supporting evidence 1](https://open-web-advocacy.org/files/OWA%20-%20DMA%20Interventions%20-%20In-App%20Browsers%20v1.2.pdf#page=46) · [Supporting evidence 2](https://dbgao.github.io/raid-21.pdf#page=7) · [Host app](https://apps.apple.com/us/app/id288429040)

## Reddit In-App Browser

Reddit has offered both app-controlled and system-provided ways to open links. The 2021 RAID study recorded multiple browsing modes. In August 2022 a separate iOS review observed SFSafariViewController. Neither establishes a current default.

[Primary evidence](https://dbgao.github.io/raid-21.pdf#page=7) · [Supporting evidence 1](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Supporting evidence 2](https://pure.rug.nl/ws/portalfiles/portal/630834016/proceedings.pdf#page=25) · [Host app](https://apps.apple.com/us/app/id1064216828)

## Snapchat In-App Browser

Snap documents web page attachments for ads, including control over preloading. An August 2022 iOS review observed an in-app browser. Snap’s WEB_VIEW ad attachment describes a placement, not an engine.

[Primary evidence](https://developers.snap.com/marketing-api/Ads-API/creatives) · [Supporting evidence 1](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Supporting evidence 2](https://www.snapchat.com/) · [Host app](https://apps.apple.com/us/app/id447188370)

## Choosing between the two LINE profiles

[Compare LINE and LIFF](https://browsers.osintech.dev/#compare?ids=line-in-app-browser,liff-in-app-browser) or [filter by LINE](https://browsers.osintech.dev/#catalog?group=in-app-browsers&hostApp=LINE). Both use the LINE icon because they run inside the same host.

| Entry point | Expected context | Evidence to record |
| --- | --- | --- |
| Website endpoint tapped in a chat | Ordinary in-app browser | URL type and external handoff |
| LIFF URL tapped in a chat | LIFF browser | SDK context, OS and LINE version |
| LIFF URL opened outside LINE | Depends on app linking and settings | Actual destination after handoff |

See [LINE’s routing examples](https://developers.line.biz/en/docs/liff/differences-between-liff-browser-and-line-in-app-browser/). Avoid inferring a shared cookie store from a shared app icon.

## LINE In-App Browser

LINE opens ordinary web links inside the messaging app. A direct endpoint URL can open here even for a site that also offers a LIFF app. LINE distinguishes its general web browser from the dedicated LIFF browser. The engine for ordinary links remains unverified. For ordinary links, openExternalBrowser=1 requests an external browser. On Android, openInAppBrowser=0 requests a Chrome Custom Tab. Neither parameter applies to LIFF apps. [LINE URL scheme](https://developers.line.biz/en/docs/line-login/using-line-url-scheme/)

[Primary evidence](https://developers.line.biz/en/docs/liff/differences-between-liff-browser-and-line-in-app-browser/) · [Supporting evidence 1](https://developers.line.biz/en/reference/liff/#is-in-client) · [Supporting evidence 2](https://developers.line.biz/en/docs/liff/overview/) · [Host app](https://apps.apple.com/us/app/id443904275)

## LIFF Browser

The LINE Front-end Framework opens web apps inside LINE. A LIFF URL and a direct website link can enter different browser contexts. LINE documents Android WebView on Android and WKWebView on iOS for the LIFF browser.

[Primary evidence](https://developers.line.biz/en/docs/liff/overview/) · [Supporting evidence 1](https://developers.line.biz/en/docs/liff/differences-between-liff-browser-and-line-in-app-browser/) · [Supporting evidence 2](https://developers.line.biz/en/reference/liff/#open-window) · [Host app](https://apps.apple.com/us/app/id443904275)

## KakaoTalk In-App Browser

Kakao Login can return eligible users to a signed-in service page inside KakaoTalk. Kakao documents an embedded browser on Android and iOS. Automatic login depends on the service integration and account state.

[Primary evidence](https://developers.kakao.com/docs/en/kakaologin/utilize) · [Supporting evidence 1](https://developers.kakao.com/docs/en/kakaosync/how-to-use) · [Host app](https://apps.apple.com/us/app/id362057947)

## Viber In-App Browser

Rakuten Viber documents an Open links internally preference for web links. The settings guide covers Android and iOS. The availability of individual controls may vary by platform and release.

[Primary evidence](https://help.viber.com/hc/en-us/articles/9732679198493-Rakuten-Viber-settings) · [Supporting evidence 1](https://developers.viber.com/docs/tools/keyboards/) · [Host app](https://apps.apple.com/us/app/id382617920)

## Google app In-App Browser

Search results can open within the Google app on Android and iOS. Google documents in-app pages on both platforms. The help pages describe controls without specifying a rendering engine.

[Primary evidence](https://support.google.com/websearch/answer/7013866?co=GENIE.Platform%3DAndroid&hl=en) · [Supporting evidence 1](https://support.google.com/websearch/answer/7013866?co=GENIE.Platform%3DiOS&hl=en) · [Supporting evidence 2](https://play.google.com/store/apps/details?id=com.google.android.googlequicksearchbox) · [Host app](https://apps.apple.com/us/app/id284815942)

## Gmail In-App Browser

Gmail for Android offers a preference for opening web links from email inside the app. The Android general settings cover message links. This preference alone does not identify the browser provider or cookie store.

[Primary evidence](https://support.google.com/mail/answer/6562?co=GENIE.Platform%3DAndroid&hl=en) · [Supporting evidence 1](https://play.google.com/store/apps/details?id=com.google.android.gm) · [Host app](https://apps.apple.com/us/app/id422689480)

## Slack In-App Browser

Slack for iOS documented an optional in-app browser for links from file previews. Slack 22.05.20 described a file preview fix in May 2022. A separate iOS observation on 16 August 2022 used the default browser. Neither establishes the current default.

[Primary evidence](https://slack.com/release-notes/ios) · [Supporting evidence 1](https://slack.com/help/articles/360037780633-Require-a-mandatory-mobile-browser) · [Supporting evidence 2](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Host app](https://apps.apple.com/us/app/id618783545)

## Discord In-App Browser

Discord documents a browser preference for opening links inside its Android app. On 6 April 2026 Discord reported a fix for Android links that ignored the In-App Browser setting. The release notes do not identify the engine.

[Primary evidence](https://discord.com/blog/discord-patch-notes-april-6-2026) · [Supporting evidence 1](https://play.google.com/store/apps/details?id=com.discord) · [Host app](https://apps.apple.com/us/app/id985746746)

## Bluesky In-App Browser

Bluesky offers a choice between in-app viewing and the default browser. Revision f48f479 calls Expo openBrowserAsync for internal viewing. Expo documents Custom Tabs on Android and SFSafariViewController on iOS. A signed release has yet to be matched to this code.

[Primary evidence](https://github.com/bluesky-social/social-app/blob/f48f479098a5b3d0c9d038343a30c838c7feedcd/src/lib/hooks/useOpenLink.ts) · [Supporting evidence 1](https://github.com/bluesky-social/social-app/blob/f48f479098a5b3d0c9d038343a30c838c7feedcd/src/components/dialogs/InAppBrowserConsent.tsx) · [Supporting evidence 2](https://github.com/bluesky-social/social-app/blob/f48f479098a5b3d0c9d038343a30c838c7feedcd/package.json) · [Supporting evidence 3](https://docs.expo.dev/versions/latest/sdk/webbrowser/) · [Host app](https://apps.apple.com/us/app/id6444370199)

## Alipay In-App Browser

Alipay documents merchant checkout pages opened in its in-app browser. The integration article covers mobile checkout and recommends checking iOS and Android separately. A kernel rollout does not identify the provider for every merchant URL.

[Source 1](https://aipay.alipay.com/article/97406) · [Source 2](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/uc-key-stop-service-and-mpaas-kernel-replacement-announcement) · [Source 3](https://apps.apple.com/cn/app/id333206289)

## Taobao In-App Browser

Mobile Taobao documented embedded shopping pages in its 2015 HTML5 architecture. The 2015 presentation covers Android and iOS integration with WindVane. Current releases and handling of arbitrary outbound links remain unverified.

[Source 1](https://pic.huodongjia.com/ganhuodocs/2017-07-01/1498898953.05.pdf) · [Source 2](https://pic.huodongjia.com/ganhuodocs/2017-07-01/1498898953.05.pdf#page=31) · [Source 3](https://apps.apple.com/cn/app/id387682726)
