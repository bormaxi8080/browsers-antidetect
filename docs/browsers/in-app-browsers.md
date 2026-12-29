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
