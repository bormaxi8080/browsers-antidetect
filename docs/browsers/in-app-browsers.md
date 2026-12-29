# In-App Browsers

[Open this category](https://browsers.osintech.dev/#catalog?group=in-app-browsers) to compare how applications handle links. Each icon identifies the host app. A host update can change the implementation without changing the icon.

## How to interpret a record

A host can embed a WebView, present a system browser surface such as a Custom Tab or Safari view controller, or hand a link to another application. A mini app can have a separate runtime. See [embedded browsers](embedded.md). The UI alone cannot establish the engine, cookie sharing or tracking.

Check the OS, app version, link entry point, settings and evidence date. A store listing establishes identity only. Missing details remain open. A script observation cannot establish what a server retained. No apps were installed or instrumented for this review.

## Facebook In-App Browser

Opens links from Facebook. Meta documented its Android WebView rollout in September 2022. Meta described a bundled Chromium-based WebView on Android. Separate iOS observations date to August 2022.

[Primary evidence](https://engineering.fb.com/2022/09/30/android/launching-a-new-chromium-based-webview-for-android/) · [Supporting evidence 1](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Host app](https://apps.apple.com/us/app/id284882215)

## Instagram In-App Browser

Opens websites from Instagram. A published iOS study documented the embedded view in August 2022. An app-controlled browser was observed on iOS in 2022. Current implementation unverified.

[Primary evidence](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Host app](https://apps.apple.com/us/app/id389801252)

## X In-App Browser

X tested an iOS link view with post controls in October 2025. Availability can vary by build. Twitter used SFSafariViewController in an August 2022 iOS study. The 2025 X interface test does not establish its engine.

[Primary evidence](https://www.fastcompany.com/91425207/xs-ux-update-wants-to-save-your-links-from-social-medias-black-hole) · [Supporting evidence 1](https://krausefx.com/blog/announcing-inappbrowsercom-see-what-javascript-commands-get-executed-in-an-in-app-browser) · [Supporting evidence 2](https://technastic.com/disable-in-app-browsers-android/) · [Host app](https://apps.apple.com/us/app/id333903271)
