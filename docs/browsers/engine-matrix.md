# Browser engine matrix

Choose a test target by product **and platform**. This selection maps documented families to representative environments. The [engine manuals](engine-documentation.md) explain the rendering and scripting components. A question mark means the evidence here leaves the field open.

| Product or host | Environment | Renderer or component | JavaScript | Record with the result |
| --- | --- | --- | --- | --- |
| [Chromium](https://www.chromium.org/blink/) | Desktop | Blink | V8 | Revision and distributor |
| [Chrome for Testing](https://developer.chrome.com/docs/automation-and-testing/chrome-for-testing) | Desktop | Blink | V8 | Exact build and platform |
| [Edge](https://blogs.windows.com/windowsexperience/2020/01/15/new-year-new-browser-the-new-microsoft-edge-is-out-of-preview-and-now-available-for-download/) | Chromium-based desktop | Blink | V8 | Channel and Edge build |
| [Firefox](https://source.firefox.dev/docs/overview/gecko.html) | Desktop | Gecko | SpiderMonkey | Release or ESR branch |
| [IceCat](https://packages.fedoraproject.org/pkgs/icecat/icecat/index.html) | Fedora package | Gecko | SpiderMonkey | Package revision and ESR base |
| [Safari](https://webkit.org/project/) | Apple OS | WebKit | JavaScriptCore | OS and Safari versions |
| [Orion](https://orionbrowser.com/) | Mac | WebKit | JavaScriptCore | App and OS versions |
| [DuckDuckGo](https://duckduckgo.com/duckduckgo-help-pages/privacy/web-tracking-protections) | Mac | WebKit | JavaScriptCore | App, OS and protection settings |
| [DuckDuckGo](https://duckduckgo.com/duckduckgo-help-pages/privacy/web-tracking-protections) | Android | Android WebView | Check provider | Provider package and version |
| [Electron](https://www.electronjs.org/docs/latest/tutorial/process-model) | Desktop host | Chromium | V8 | App, Electron and Chromium versions |
| [Pale Moon](https://www.palemoon.org/) | Desktop | Goanna | ? | Exact distribution and release |

## When the product name is insufficient

The two DuckDuckGo rows explain why an app version alone cannot identify every engine. Compare the same local document on both platforms. Record whether a difference is in page rendering, host controls or content blocked by a setting. Keep the result tied to both versions.

[Mobile comparison](mobile.md) · [Chromium](chromium.md) · [Firefox](firefox.md) · [WebKit](webkit.md) · [Embedded views](embedded.md)
