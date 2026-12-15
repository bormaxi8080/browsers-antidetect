# Which WebKit environment?

[WebKit](https://webkit.org/project/) spans several ports. [WebCore](https://github.com/WebKit/WebKit/tree/main/Source/WebCore) and [JavaScriptCore](https://docs.webkit.org/Deep%20Dive/JSC/JavaScriptCore.html) are shared components. The operating system and host application supply additional behavior.

| Observation | Minimum useful report |
| --- | --- |
| Safari or Safari Technology Preview | Product, OS build, release or preview number and settings |
| [WKWebView](https://developer.apple.com/documentation/webkit/wkwebview) | Host app version, OS and how the app configured its data store |
| [WebKitGTK](https://webkitgtk.org/reference/webkit2gtk/stable/) | Distribution, installed library version and API series |
| [Playwright WebKit](../automation/webkit-and-safari.md) | Playwright revision, bundled build and host OS |

A screenshot made by an embedded view can reproduce a CSS issue while omitting the browser controls that triggered a user report. When testing a download prompt, include the host application's response. A layout screenshot alone leaves that question open.

[Safari releases](releases.md) · [Embedded views](embedded.md)
