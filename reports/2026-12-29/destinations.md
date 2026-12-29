# Source destinations on 29 December 2026

A second HEAD pass on the [same 45 endpoints](source-recheck.md) recorded Location headers without following them. Requests stopped on HTTP 429 per host. Responses can vary with time and network. A redirect identifies a candidate destination only. A 404 on HEAD alone does not establish permanent removal.

The Chromium Blog and Microsoft Edge destinations identify the expected pages. The guide now links directly to the Internet Archive capture form. No product review date changed.

| Source | Response | Location | Decision |
| --- | --- | --- | --- |
| https://archivesupport.zendesk.com/hc/en-us/articles/360004795751-Save-Pages-in-the-Wayback-Machine | 404 | — | Replaced with Save Page Now |
| https://blog.chromium.org/ | 301 | https://blog.google/chromium/ | Use verified destination |
| https://browser.lol/ | 302 | https://browser.lol/en | Confirm equivalent scope before substitution |
| https://cloakbrowser.dev/manager | 301 | https://cloakbrowser.dev/manager/ | Confirm equivalent scope before substitution |
| https://developer.chrome.com/blog/chrome-for-testing/ | 301 | https://developer.chrome.com/docs/automation-and-testing/chrome-for-testing | Confirm equivalent scope before substitution |
| https://doc.qt.io/qt-6/qtwebengine-index.html | 301 | https://doc.qt.io/qtwebengine/qtwebengine-index.html | Confirm equivalent scope before substitution |
| https://docs.apify.com/platform | 301 | https://docs.apify.com/ | Confirm equivalent scope before substitution |
| https://doi.org/10.1007/978-3-030-52683-2_8 | 302 | http://link.springer.com/10.1007/978-3-030-52683-2_8 | Keep DOI |
| https://doi.org/10.1109/SP.2018.00008 | 302 | https://ieeexplore.ieee.org/document/8418634/ | Keep DOI |
| https://doi.org/10.1145/3589335.3648322 | 302 | https://dl.acm.org/doi/10.1145/3589335.3648322 | Keep DOI |
| https://doi.org/10.1145/3696410.3714871 | 302 | https://dl.acm.org/doi/10.1145/3696410.3714871 | Keep DOI |
| https://doi.org/10.1145/3830454.3846585 | 302 | https://dl.acm.org/doi/10.1145/3830454.3846585 | Keep DOI |
| https://dolphin-anty.com/en/ | 301 | https://dolphin-anty.com/ | Confirm equivalent scope before substitution |
| https://firefox-source-docs.mozilla.org/ | 301 | https://source.firefox.dev/docs/ | Confirm equivalent scope before substitution |
| https://firefox-source-docs.mozilla.org/devtools-user/ | 301 | https://source.firefox.dev/docs/devtools-user/ | Confirm equivalent scope before substitution |
| https://firefox-source-docs.mozilla.org/dom/ipc/process_model.html | 301 | https://source.firefox.dev/docs/dom/ipc/process_model.html | Confirm equivalent scope before substitution |
| https://firefox-source-docs.mozilla.org/js/ | 301 | https://source.firefox.dev/docs/js/ | Confirm equivalent scope before substitution |
| https://firefox-source-docs.mozilla.org/overview/gecko.html | 301 | https://source.firefox.dev/docs/overview/gecko.html | Confirm equivalent scope before substitution |
| https://help.zapier.com/hc/en-us/articles/46177795420045-The-new-builder | 404 | — | No current guide citation. Retain historical URL |
| https://kagi.com/orion/ | 302 | https://orionbrowser.com:443/ | Confirm equivalent scope before substitution |
| https://modelcontextprotocol.io/docs/learn/architecture | 307 | https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture | Preserve moving reference |
| https://multilogin.com/help/how-to-use-mimic-and-stealthfox/ | 301 | https://multilogin.com/help/how-to-understand-browser-profiles/ | Confirm equivalent scope before substitution |
| https://perma.cc/about | 403 | — | Unconfirmed. Revisit separately |
| https://researchconnect.stonybrook.edu/en/publications/short-paper-taming-the-shape-shifter-detecting-anti-fingerprintin/ | 403 | — | Unconfirmed. Revisit separately |
| https://resources.arc.net/hc/en-us/articles/44412972248471-Arc-Sunset-Key-Dates-and-What-to-Expect | 200 | — | Responded |
| https://wpt.fyi/ | 307 | https://wpt.fyi/results/ | Confirm equivalent scope before substitution |
| https://www.firefox.com/en-US/browsers/mobile/focus/ | 301 | https://www.firefox.com/en-US/mobile/focus/ | Confirm equivalent scope before substitution |
| https://www.firefox.com/en-US/firefox/android/notes/ | 302 | https://www.firefox.com/en-US/firefox/android/162.0.2/releasenotes/ | Preserve moving reference |
| https://www.firefox.com/en-US/firefox/ios/notes/ | 302 | https://www.firefox.com/en-US/firefox/ios/162.0/releasenotes/ | Preserve moving reference |
| https://www.hyperbrowser.ai/docs | 308 | https://www.hyperbrowser.ai/docs/home | Confirm equivalent scope before substitution |
| https://www.loc.gov/programs/web-archiving/for-researchers/ | 403 | — | Unconfirmed. Revisit separately |
| https://www.microsoft.com/en-us/edge/features/vertical-tabs | 301 | https://explore.microsoft.com/en-us/edge/features/vertical-tabs | Use verified destination |
| https://www.opera.com/features | 403 | — | Unconfirmed. Revisit separately |
| https://www.opera.com/gx | 403 | — | Unconfirmed. Revisit separately |
| https://www.perplexity.ai/comet | 403 | — | Unconfirmed. Revisit separately |
| https://www.rfc-editor.org/rfc/rfc8828.html | 200 | — | Responded |
| https://www.rfc-editor.org/rfc/rfc9001.html | 200 | — | Responded |
| https://www.rfc-editor.org/rfc/rfc9110.html | 200 | — | Responded |
| https://www.rfc-editor.org/rfc/rfc9113.html | 200 | — | Responded |
| https://www.rfc-editor.org/rfc/rfc9114.html | 200 | — | Responded |
| https://www.rfc-editor.org/rfc/rfc9309.html | 429 | — | Unconfirmed. Revisit separately |
| https://www.rfc-editor.org/rfc/rfc9849.html | Deferred | — | Unconfirmed. Revisit separately |
| https://www.samsung.com/us/apps/samsung-internet/ | 301 | https://www.samsung.com/us/apps/samsung-browser/ | Confirm equivalent scope before substitution |
| https://www.sec.gov/Archives/edgar/data/1650372/000165037226000036/team-20260630.htm | 403 | — | Unconfirmed. Revisit separately |
| https://www.testmu.ai/cross-browser-testing/ | 301 | https://www.testmuai.com/cross-browser-testing/ | Confirm equivalent scope before substitution |
