# Source recheck on 29 December 2026

This check covers the 45 flagged URLs from the [430-URL baseline](../0.12.0/broken-links.md). The other 385 URLs were outside this pass. The catalog at the time of review cites 1157 distinct URLs under the maintenance script’s rules.

Six endpoints returned HTTP 200. Twenty-nine redirected. Eight denied the request. One rate-limited the host and the final URL on that host was deferred. There were no 404 or 410 responses. No conclusion about availability or claim accuracy follows from a redirect, refusal or rate limit.

The check used the repository’s HEAD client without credentials, response bodies or redirect following. The last column indicates an exact URL match in the citation inventory. No editorial review dates changed.

| Original URL | Baseline | Current | Outcome | Still cited |
| --- | --- | --- | --- | --- |
| https://archivesupport.zendesk.com/hc/en-us/articles/360004795751-Save-Pages-in-the-Wayback-Machine | 403 | 403 | Access denied | Yes |
| https://blog.chromium.org/ | 301 | 301 | Inspect redirect | Yes |
| https://browser.lol/ | 302 | 302 | Inspect redirect | No |
| https://cloakbrowser.dev/manager | 301 | 301 | Inspect redirect | No |
| https://developer.chrome.com/blog/chrome-for-testing/ | 301 | 301 | Inspect redirect | Yes |
| https://doc.qt.io/qt-6/qtwebengine-index.html | 301 | 301 | Inspect redirect | No |
| https://docs.apify.com/platform | 301 | 301 | Inspect redirect | No |
| https://doi.org/10.1007/978-3-030-52683-2_8 | 302 | 302 | Inspect redirect | Yes |
| https://doi.org/10.1109/SP.2018.00008 | 302 | 302 | Inspect redirect | Yes |
| https://doi.org/10.1145/3589335.3648322 | 302 | 302 | Inspect redirect | Yes |
| https://doi.org/10.1145/3696410.3714871 | 302 | 302 | Inspect redirect | Yes |
| https://doi.org/10.1145/3830454.3846585 | 302 | 302 | Inspect redirect | Yes |
| https://dolphin-anty.com/en/ | 301 | 301 | Inspect redirect | No |
| https://firefox-source-docs.mozilla.org/ | 301 | 301 | Inspect redirect | No |
| https://firefox-source-docs.mozilla.org/devtools-user/ | 301 | 301 | Inspect redirect | No |
| https://firefox-source-docs.mozilla.org/dom/ipc/process_model.html | 301 | 301 | Inspect redirect | No |
| https://firefox-source-docs.mozilla.org/js/ | 301 | 301 | Inspect redirect | No |
| https://firefox-source-docs.mozilla.org/overview/gecko.html | 301 | 301 | Inspect redirect | No |
| https://help.zapier.com/hc/en-us/articles/46177795420045-The-new-builder | 301 | 301 | Inspect redirect | No |
| https://kagi.com/orion/ | 302 | 302 | Inspect redirect | No |
| https://modelcontextprotocol.io/docs/learn/architecture | 307 | 307 | Inspect redirect | No |
| https://multilogin.com/help/how-to-use-mimic-and-stealthfox/ | 301 | 301 | Inspect redirect | No |
| https://perma.cc/about | 403 | 403 | Access denied | Yes |
| https://researchconnect.stonybrook.edu/en/publications/short-paper-taming-the-shape-shifter-detecting-anti-fingerprintin/ | 403 | 403 | Access denied | Yes |
| https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect | 403 | 403 | Access denied | Yes |
| https://wpt.fyi/ | 307 | 307 | Inspect redirect | No |
| https://www.firefox.com/en-US/browsers/mobile/focus/ | 301 | 301 | Inspect redirect | No |
| https://www.firefox.com/en-US/firefox/android/notes/ | 302 | 302 | Inspect redirect | Yes |
| https://www.firefox.com/en-US/firefox/ios/notes/ | 302 | 302 | Inspect redirect | Yes |
| https://www.hyperbrowser.ai/docs | 308 | 308 | Inspect redirect | No |
| https://www.loc.gov/programs/web-archiving/for-researchers/ | 403 | 403 | Access denied | Yes |
| https://www.microsoft.com/en-us/edge/features/vertical-tabs | 301 | 301 | Inspect redirect | Yes |
| https://www.opera.com/features | 403 | 403 | Access denied | Yes |
| https://www.opera.com/gx | 403 | 403 | Access denied | Yes |
| https://www.perplexity.ai/comet | 403 | 200 | Responded | Yes |
| https://www.rfc-editor.org/rfc/rfc8828.html | 429 | 200 | Responded | Yes |
| https://www.rfc-editor.org/rfc/rfc9001.html | Host rate limited | 200 | Responded | Yes |
| https://www.rfc-editor.org/rfc/rfc9110.html | Host rate limited | 200 | Responded | Yes |
| https://www.rfc-editor.org/rfc/rfc9113.html | Host rate limited | 200 | Responded | Yes |
| https://www.rfc-editor.org/rfc/rfc9114.html | Host rate limited | 200 | Responded | Yes |
| https://www.rfc-editor.org/rfc/rfc9309.html | Host rate limited | 429 | Rate limited | Yes |
| https://www.rfc-editor.org/rfc/rfc9849.html | Host rate limited | Host rate limited | Deferred | Yes |
| https://www.samsung.com/us/apps/samsung-internet/ | 301 | 301 | Inspect redirect | No |
| https://www.sec.gov/Archives/edgar/data/1650372/000165037226000036/team-20260630.htm | 403 | 403 | Access denied | Yes |
| https://www.testmu.ai/cross-browser-testing/ | 301 | 301 | Inspect redirect | No |
