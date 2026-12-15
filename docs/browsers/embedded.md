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
