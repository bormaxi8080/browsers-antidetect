# Who updates an embedded browser?

The host application, its integration library and the rendering runtime can have separate release histories. Find the runtime the user actually loaded.

| Component | What the host provides | What to check |
| --- | --- | --- |
| [Electron](https://www.electronjs.org/docs/latest/tutorial/process-model) | Desktop application and window lifecycle | App release, packaged Electron version and corresponding Chromium revision |
| [Chromium Embedded Framework](https://github.com/chromiumembedded/cef) | Native host integrating Chromium | Host package and CEF build or branch |
| [WebView2](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/evergreen-vs-fixed-version) | Windows app using a runtime | Evergreen or Fixed Version distribution, loaded runtime and SDK |
| [WKWebView](https://developer.apple.com/documentation/webkit/wkwebview) | Apple platform app embedding a web view | Host version, OS build, data store and navigation policy |
| [GeckoView](https://mozilla.github.io/geckoview/) | Android app embedding Gecko | Library revision and integration settings |
| [Android WebView](https://developer.android.com/develop/ui/views/layout/webapps/webview) | An Android view inside an application | Active provider, host app, OS and per-view settings |

## Same application, two reports

Two Windows devices run the same app. One uses a Fixed Version WebView2 runtime and the other uses Evergreen. A bug follows one runtime. Gather the loaded versions before comparing application builds. Updating the SDK alone would leave the runtime question unresolved.

[Engine manuals](engine-documentation.md) · [Mobile tests](mobile.md) · [Update evidence](update-maintenance.md)

## Chinese web runtimes

[Compare the Android components](https://browsers.osintech.dev/#compare?ids=tencent-x5,uc-kernel,mpaas-kernel). An SDK can ship with an app without handling every page. Check the entry point, runtime selection and fallback before attributing an engine to a host.

## ArkWeb

HarmonyOS applications can embed web pages through ArkWeb. Huawei maps Chromium revisions to system versions. The version 5 guide cites M114.

[Source 1](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/web-component-overview) · [Source 2](https://developer.huawei.com/consumer/cn/doc/HarmonyOS-Guides/web-component-overview/) · [Source 3](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides-v5/web-component-overview-V5/)

## Tencent X5

Tencent Browsing Service exposes a WebView API for Android integrations. Confirm the selected runtime for each host and build.

[Source 1](https://x5.tencent.com/) · [Source 2](https://x5.tencent.com/docs/tbsapi/reference/com/tencent/smtt/sdk/WebSettings.html) · [Source 3](https://developer.cloud.tencent.com/article/1395230)

## UC Kernel for mPaaS

The mPaaS 10.1.68 SDK baseline for Android documents optional UCCORE 3.0 for HTML5 containers and mini programs. The migration notice names the mPaaS replacement.

[Source 1](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/mpaas-10-1-68-upgrade-guide) · [Source 2](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/uc-key-stop-service-and-mpaas-kernel-replacement-announcement)

## mPaaS Browser Kernel

The mPaaS Android runtime bundles a Chromium WebView. Alibaba Cloud describes a phased Alipay rollout beginning in 2023. Check the component version independently of the host.

[Source 1](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/mpaas-kernel-introduction) · [Source 2](https://www.alibabacloud.com/help/en/mobile-platform-as-a-service/latest/uc-key-stop-service-and-mpaas-kernel-replacement-announcement) · [Source 3](https://www.aliyun.com/product/mpaas)

## Alipay Mini-Program Engine

AMPE embeds Alipay mini programs on compatible Android hardware. Its documentation covers a mini-program environment, separate from opening merchant web pages.

[Source 1](https://open.alipay.com/channel/ampe.htm) · [Source 2](https://aipay.alipay.com/article/97406)

## Taobao WindVane

The 2015 Mobile Taobao presentation describes WindVane as an HTML5 container with URL handling and resource preloading. It does not establish a current rendering engine.

[Source 1](https://pic.huodongjia.com/ganhuodocs/2017-07-01/1498898953.05.pdf#page=1) · [Source 2](https://pic.huodongjia.com/ganhuodocs/2017-07-01/1498898953.05.pdf#page=31)
