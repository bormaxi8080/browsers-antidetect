# Official browser engine documentation

Use an engine manual to understand how a feature works. Use the runtime documentation for JavaScript and WebAssembly. To find out whether a particular browser shipped that behavior, check the [release history](releases.md) and a test for that product.

The sources below come from engine projects, application vendors and standards bodies. Reviewed 15 December 2026.

## Which manual should I open?

| Question | Start here | Check next |
| --- | --- | --- |
| Why did an element move? | [CSS specifications](https://www.w3.org/Style/CSS/current-work) and the [CSSOM View draft](https://drafts.csswg.org/cssom-view/) | Layout implementation, viewport and zoom |
| Why is text missing from saved HTML? | [HTML parsing and scripting](https://html.spec.whatwg.org/) and the [DOM Standard](https://dom.spec.whatwg.org/) | [Source versus rendered DOM](../extraction/html-or-browser.md) |
| Why does a date look different? | [ECMAScript](https://tc39.es/ecma262/) and [ECMA-402 internationalization](https://tc39.es/ecma402/) | JavaScript implementation, available locale data and app settings |
| Why does a page differ inside an app? | The embedding manuals below | Host permissions, storage and installed runtime |
| Why do network and page records differ? | [Fetch Standard](https://fetch.spec.whatwg.org/) and [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | [Network observation points](../fingerprinting/ja3-ja4.md) |

## Chromium, Blink and V8

| Official documentation | Scope |
| --- | --- |
| [Chromium documentation](https://chromium.googlesource.com/chromium/src/+/main/docs/README.md) · [Multi-process architecture](https://www.chromium.org/developers/design-documents/multi-process-architecture/) | Browser processes, renderer processes and the responsibilities of each. |
| [Blink overview](https://www.chromium.org/blink/) · [Renderer core guide](https://chromium.googlesource.com/chromium/src/+/main/third_party/blink/renderer/core/README.md) | DOM, layout and rendering inside Chromium. |
| [V8 documentation](https://v8.dev/docs) | JavaScript and WebAssembly execution, internals and embedding. A V8 version alone cannot identify the surrounding application. |
| [Chrome DevTools](https://developer.chrome.com/docs/devtools/) · [Performance panel](https://developer.chrome.com/docs/devtools/performance/overview) · [DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/) | Inspection, performance reports and the protocol used by supporting clients. Match the reference to the browser version. |

The [Chromium source mirror](https://github.com/chromium/chromium) is useful for navigating code. Cite a specific revision when explaining a regression. The default branch changes over time.

## Firefox, Gecko and SpiderMonkey

| Official documentation | Scope |
| --- | --- |
| [Firefox source documentation](https://firefox-source-docs.mozilla.org/) · [Gecko overview](https://firefox-source-docs.mozilla.org/overview/gecko.html) | Parsing, rendering, networking and integration with the operating system. |
| [Firefox process model](https://firefox-source-docs.mozilla.org/dom/ipc/process_model.html) | Parent, content and other specialized processes. |
| [SpiderMonkey in Firefox](https://firefox-source-docs.mozilla.org/js/) · [SpiderMonkey manuals](https://spidermonkey.dev/docs/) | Mozilla’s JavaScript and WebAssembly implementation and links to design documentation. |
| [Firefox DevTools](https://firefox-source-docs.mozilla.org/devtools-user/) | Inspector, debugger, network and performance tools. |

Use [mozilla-firefox/firefox](https://github.com/mozilla-firefox/firefox) for the current GitHub source tree. The former [mozilla/gecko-dev mirror](https://github.com/mozilla/gecko-dev) is archived. Old references remain useful when tied to their original release.

## WebKit, WebCore and JavaScriptCore

| Official documentation | Scope |
| --- | --- |
| [WebKit project](https://webkit.org/project/) · [WebKit documentation](https://docs.webkit.org/) | Engine design, ports, process boundaries and implementation guides. |
| [WebCore source](https://github.com/WebKit/WebKit/tree/main/Source/WebCore) | Core web content implementation, including DOM and rendering code. |
| [JavaScriptCore internals](https://docs.webkit.org/Deep%20Dive/JSC/JavaScriptCore.html) · [Apple framework API](https://developer.apple.com/documentation/javascriptcore) | The engine implementation and the separate interface an application uses to evaluate JavaScript. |
| [Web Inspector reference](https://webkit.org/web-inspector/) · [WebKit blog](https://webkit.org/blog/) | Inspection tools, feature announcements and Technology Preview notes. |

A WebKit revision can appear in several products with different integration choices. See [what a WebKit test says about Safari](../automation/webkit-and-safari.md).

## Embedded web content

A host app may supply navigation, permissions and storage itself. Record the app version alongside the rendering component.

| Host component | Official guide | Version to capture |
| --- | --- | --- |
| Android WebView | [Android developer guide](https://developer.android.com/develop/ui/views/layout/webapps/webview) | Device OS and active WebView provider |
| GeckoView | [Mozilla’s embedding guide](https://mozilla.github.io/geckoview/) | GeckoView dependency bundled with the app |
| WKWebView | [Apple WebKit framework](https://developer.apple.com/documentation/webkit/wkwebview) | Host app and Apple OS build |
| Microsoft Edge WebView2 | [Introduction and runtime model](https://learn.microsoft.com/en-us/microsoft-edge/webview2/) | Runtime and SDK separately |
| WebKitGTK | [GTK port API](https://webkitgtk.org/reference/webkit2gtk/stable/) | Installed WebKitGTK library and API series |
| Qt WebEngine | [Qt documentation](https://doc.qt.io/qt-6/qtwebengine-index.html) | Qt WebEngine version used by the application |

## Independent implementations and shared tests

[The Servo Book](https://book.servo.org/) documents a Rust-based rendering engine with embedding use cases. [Ladybird’s project](https://ladybird.org/) and [source tree](https://github.com/LadybirdBrowser/ladybird) let readers follow a browser with its own engine under development.

For cross-engine questions, find the assertion in [web-platform-tests](https://github.com/web-platform-tests/wpt), then compare results on [wpt.fyi](https://wpt.fyi/). A failing assertion narrows the question. It cannot reproduce a whole application or identify the cause by itself.

[Browser directory](directory.md) · [Release sources](releases.md) · [Browser-visible signals](../fingerprinting/browser-signals.md)
