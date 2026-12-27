# Madify 1.2.3 for Windows

Reviewed 27 December 2026. This review covers the [GitHub release](https://github.com/madriztra/Madify/releases/tag/v1.2.3). It does not cover Microsoft Store packaging or later versions.

## Release files

| Artifact | SHA-256 |
| --- | --- |
| Madify-Setup.exe | `280b14387c9566b81b6a938b583ca5c6b5afd462b01bb5bece475a720e9e710f` |
| Madify-Portable.zip | `d22552e14e2802d9577ce20091eab0fa5fed7a0d9152602d177fe258f54081b0` |
| Madify.exe inside the ZIP | `df89cf895165c1a5ff26e9e4e966e3086a39cb1e41f9ce67df6f726848642a77` |

The two downloads matched the digests on GitHub. Both executable files had an empty PE certificate table. We inspected the installer without executing it. All 29 Rust files in the portable archive matched [the source revision we reviewed](https://github.com/madriztra/Madify-Source/tree/6a484e8d38da0df375dd1c452b95c91a427cd510) after normalizing line endings.

On [Windows Server 2025](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52137148396/job/161217318209), [Get-AuthenticodeSignature](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-authenticodesignature) returned `NotSigned` and signature type `None` for both the installer and the extracted browser. Windows could not identify a publisher from an Authenticode signature on those files.

For all three files, `gh attestation verify --repo madriztra/Madify-Source` verified GitHub build provenance for [commit d87baa4](https://github.com/madriztra/Madify-Source/commit/d87baa44dd11a4bcaab95943d0bc99648ca4093e). Only two README files differ between that revision and our earlier source snapshot. The [build workflow](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/.github/workflows/build.yml) generates attestations. These tie the files to a build in the source repository. They do not establish Windows publisher identity or certify safety.

## Windows network observations

We launched the portable binary on disposable GitHub-hosted Windows runners, without accounts or extensions. In the first two runs, each session used a fresh data directory and lasted 16 seconds. A local proxy rejected CONNECT requests before TLS. The normal and private page tests served a fixed HTML fixture on loopback. We used the command-line private window switch, not a self-closing tab. The [first run](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52137148396/job/161217318209) counted one api.github.com attempt on fresh launch and one in the normal page test. It recorded none at baseline, with updates off, or in either private window.

The [second run](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52137532642/job/161218550251) matched the client side of each loopback connection to its Windows process ID. It distinguished the portable executable from its WebView2 descendants. The table gives counts from that run. Other destinations were grouped during capture. Each page test also produced one successful GET for the local fixture from WebView2.

| Session | Madify to api.github.com | Madify to mail.google.com | Madify to www.google.com | Other Madify CONNECTs | Other WebView2 CONNECTs |
| --- | ---: | ---: | ---: | ---: | ---: |
| No browser | 0 | 0 | 0 | 0 | 0 |
| Fresh profile | 1 | 1 | 0 | 3 | 0 |
| Updates off | 0 | 2 | 2 | 2 | 0 |
| Private window | 0 | 0 | 0 | 0 | 0 |
| Normal window with local page | 1 | 2 | 2 | 2 | 2 |
| Private window with local page | 0 | 0 | 0 | 0 | 2 |

The private window also coincided with three CONNECTs from unrelated processes, excluded above. A zero means no matching attempt reached this proxy in that window. Repeated attempts can reflect retries or fallback requests.

The [initial bookmark list](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L748-L752) includes Google, YouTube and Gmail. In normal windows [Madify checks bookmark icons](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L1659-L1689) even without navigation. [Icon retrieval](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/icon.rs#L17-L60) starts at the origin's favicon and can request the home page if needed. Cached images and failed lookups have different retry intervals. This is a possible disclosure of a connection to a bookmarked site without a deliberate visit. It is not evidence that Madify transmitted a bookmark list to Google.

### Bookmark control

In a [third run](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52137853678/job/161219602508), we used 12-second windows. With updates disabled and the three default bookmarks present, Madify attempted two connections each to www.google.com, mail.google.com and www.youtube.com. We then held updates off and varied the bookmark file. The synthetic HTTP site was a local server. The browser was never instructed to navigate to the bookmark.

| Bookmark set | Window | Requests recorded from Madify |
| --- | --- | --- |
| Empty | Normal | None |
| One local URL containing a test path and query | Normal | One GET for /favicon.ico and one GET for / after the icon returned 404 |
| Same local URL | Private | None |

Neither request included the synthetic bookmark path or query marker. This controlled test shows that a saved site can receive requests during launch before a visit. It does not show that every bookmark is contacted on every launch or that private windows make no network requests. The local page control confirmed WebView2 activity in both window modes.

### Limits

The [update code](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L1324-L1334) checks GitHub on startup when updates are enabled outside private mode, then checks again after six hours. The pattern is consistent with this code. We could not see the HTTPS path or content. The proxy is not a full packet capture. Short runs cannot rule out delayed or direct connections. These initial runs did not exercise translation or Google sign-in.

The [workflow](../.github/workflows/madify.yml) runs on changes to the Windows probe or by manual dispatch. It checks the pinned digests and provenance before launching the portable binary. The [probe](madify_windows.py) uses an ephemeral Windows user proxy and restores its settings. The short startup tests terminate the process. The later storage and duration tests close the window normally.

## What sync copies and what survives opt-out

Sync defaults to off. The [login code](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/google.rs#L225-L265) requests offline access to Google's `appDataFolder` [storage area](https://developers.google.com/workspace/drive/api/guides/appdata) when Drive sync is selected. In the default configuration the sign-in helper handles code exchange and token refresh. Drive file contents travel to Google's API separately. The [published helper's tests](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/server/test.mjs) passed with mocked Google responses. They do not verify the running service or its logs.

We ran the [offline replay](madify_sync.py) on the Rust functions from the pinned ZIP. It uses a synthetic existing Drive file and replaces HTTP, credentials, file lookup, download and time with local fixtures. The actual upload code built a JSON PATCH body for `madify-sync.json`. No Google account, real token or personal browsing data was used.

| Saved data | Observed in the synthetic request body |
| --- | --- |
| Bookmarks | URL, title and folder |
| History | Full URL including the query string, page title and timestamp |
| Settings | Download directory, custom DNS URL, notification origins and sync choice |
| Separate account, token, session and sync marker files | Absent |

The [upload code](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/sync.rs#L216-L254) includes the three complete JSON files. The [receiving device](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/sync.rs#L154-L183) keeps its own download directory and sync choice. This does not prevent those values from entering the upload. A directory can reveal a local username. The download list is separate from this setting.

[Disabling sync](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/ui.rs#L2125-L2136) and [signing out](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/intro.rs#L94-L102) invoke [local cleanup](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/sync.rs#L85-L95). The replay removed the dummy token and sync marker and left local history intact. The function issues no Drive deletion or OAuth revocation request. Disconnecting the local client does not by itself erase previously uploaded history. Treat removal of the remote copy and revocation of account access as separate tasks. We did not verify live retention, in-flight uploads or cross-device deletion.

To repeat the offline test, use Python 3 and Rust with serde_json 1.0.157 and its dependencies cached in Cargo. Run `python reports/madify_sync.py /path/to/Madify-Portable.zip` from the project root. The script checks the ZIP digest before compiling only the selected functions in a temporary directory.

## Translation request contents

The [publisher](https://getmadify.github.io/privacy.html) says translation sends text to Google. The scope of page translation matters because the visible viewport is smaller than the document. We replayed the [page script](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/translate.rs#L535-L681) from the pinned ZIP in Chromium with a local WebView message substitute. Its messages went to the release's [Rust request handler](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/translate.rs#L251-L301). We replaced HTTP with an in-memory capture and supplied an English locale. The assertions inspect decoded form fields. No translation traffic left the test.

| Synthetic action | Request built by the replay |
| --- | --- |
| Select a word with quick translation enabled | No translation request before pressing the button |
| Press the quick translation button | One POST to translate.googleapis.com/translate_a/single with just the selected word in the text field |
| Translate the entire page | One POST to translate.googleapis.com/translate_a/t containing the title, both visible strings, text below the viewport and two hidden strings |
| Append a paragraph while translation is active | A new batch for the added paragraph |
| Restore the original page, then append another paragraph | No new batch in the following second |

Both a hidden element and a block styled with `display:none` contributed text. The sample input value, textarea, editable region, code, `translate="no"` and `.notranslate` examples did not. These exclusions are specific to the tested markup. A site can repeat information in ordinary text elsewhere. The test does not establish that every hidden string is included or that Google received or retained any content.

To reproduce [the offline replay](madify_translate.cjs), install the project's Playwright dependencies and Chromium. Cache serde 1.0.230 with derive and serde_json 1.0.157 for offline Cargo use. Run `node reports/madify_translate.cjs /path/to/Madify-Portable.zip` with Python 3 and Rust available. The script checks the original ZIP digest before extracting the translation code. The WebView substitute acknowledges page batches using the input text to exercise later page changes. It does not model Google's responses.

## Ten-minute network tests

The [normal window](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52138853035/job/161222773456) and [private window](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52138853035/job/161222773134) ran for 600.5 real seconds each. The local page selected text at four seconds and continued sending heartbeats in every interval. We invoked Translate at eight minutes. Both windows attempted to contact Google Translate in the next 30-second interval. Neither attempted it in the preceding eight minutes or final 90 seconds.

| Host and client | Normal | Private | Standalone WebView2 |
| --- | ---: | ---: | ---: |
| api.github.com from Madify | 1 | 0 | N/A |
| translate.googleapis.com from Madify | 1 | 1 | N/A |
| edge.microsoft.com from WebView2 | 1 | 1 | 0 |
| Other CONNECTs from WebView2 | 2 | 2 | 0 |

The [standalone control](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52138966576/job/161223143328) used WebView2 CONTROL_VERSION and had no translation command. Its proxy saw no external CONNECTs. The control ran on a different machine without Madify's runtime settings. This difference cannot isolate the cause of the WebView2 traffic. Table counts exclude loopback requests, restarts and unrelated processes. The browser update check and translation attempts came from Madify itself. The Microsoft host was observed in WebView2 processes. Hostnames alone do not show a request's purpose or payload.

Private mode did not prevent an explicit translation attempt. The proxy stopped it before TLS. This is evidence of attempted contact, not confirmation that a translation was delivered. Ten minutes does not cover the six-hour update interval. See the [session measurements](madify-sessions.json) and [test setup](#reproducing-the-windows-tests).

## Translation on Windows

In the [dynamic page test](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52139363278/job/161224422306), we enabled quick translation and selected synthetic French text. The original executable used an English target. No translation connection appeared before we invoked the page command.

| Window since startup | Action | Madify CONNECT attempts to translate.googleapis.com |
| --- | --- | ---: |
| 0–14 s | Load and select text | 0 |
| 14–24.5 s | Start page translation | 1 |
| 24.5–41.5 s | Append the first paragraph | 1 |
| 41.5–52 s | Toggle translation off | 0 |
| 52–70 s | Append the second paragraph | 0 |

The app tried again when new content arrived even though the proxy had denied the first connection. This matters for pages where sensitive material appears later. Restore the original before loading confidential content. The Windows observations cover connection attempts. The [offline replay](#translation-request-contents) separately identifies the form fields, including the quick-button case. No real translation response was obtained.

## Ember tabs and private windows

**Overlapping Ember tabs shared same-origin cookies and localStorage.** We set each timer to one minute and left a normal start tab open. The [two-tab run](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52139363278/job/161224422627) used one synthetic HTTP origin throughout. Only the first Ember page wrote the three markers.

| Checkpoint | Persistent cookie | localStorage | sessionStorage |
| --- | --- | --- | --- |
| First tab after writing | Present | Present | Present |
| Second tab while both were open | Present | Present | Absent |
| Second tab after first timer elapsed | Present | Present | Absent |
| Third Ember tab after both timers elapsed | Absent | Absent | Absent |
| New Ember tab after normal application restart | Absent | Absent | Absent |

The first page stopped sending its heartbeat while the second continued. The second page reported the cookie and localStorage marker again at about 80 seconds from launch. A separate [single-tab run](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52138853035/job/161222773536) also found all three markers absent after expiry. The [creation code](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/engine.rs#L173-L185) sets WebView2 InPrivate mode. The [timer](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L3034-L3043) can defer closing a tab during a download. We did not start any downloads.

Treat simultaneous Ember tabs as a shared session for the same site. Do not rely on the first timer to separate two accounts. These tests did not establish cross-origin access, sharing across profiles, or recovery of data from disk.

### Persistence after closing

In [three more sessions](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52139451662), the same page successfully wrote five markers in each mode. We then reopened the same origin using the same data directory. These are checks of what the page could read.

| Mode and checkpoint | Cookie | localStorage | sessionStorage | IndexedDB | Cache Storage |
| --- | --- | --- | --- | --- | --- |
| Normal window after restart | Present | Present | Absent | Present | Present |
| Private window after restart | Absent | Absent | Absent | Absent | Absent |
| Ember after the only Ember tab expired | Absent | Absent | Absent | Absent | Absent |
| Ember after application restart | Absent | Absent | Absent | Absent | Absent |

All six application closes in these three sessions returned exit code 0. After the initial normal window closed, the test URL marker appeared in both Madify history and session JSON. Neither file was present in the private profile. The Ember session file omitted the test URL and no history file was present. This matches the [session writer](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L1625-L1656) and [history filter](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L1708-L1714). Cache Storage is the web API, not the entire browser HTTP cache.

## Reproducing the Windows tests

See the [session data](madify-sessions.json) for time windows and links to each Windows job. Each job starts from a clean hosted Windows Server 2025 image. The [Madify workflow](../.github/workflows/madify.yml) verifies the release digest and GitHub provenance before launch. Dispatch it manually to include the ten-minute tests. The [control workflow](../.github/workflows/webview-control.yml) runs a separate WinForms WebView2 application. No Google account, personal profile, real bookmarks or sensitive page was used.

- [Madify probe](madify_windows.py) runs the original 1.2.3 portable EXE. It sets a fresh data folder with no bookmarks or session restore, an English translation target and quick translation enabled. It uses Madify's supported shortcut preferences for Translate and Ember. It closes the app with WM_CLOSE, checks the exit code, then restarts in the same data folder on the same local origin.
- [Control host](webview_control.py) loads the same local page in a standalone WebView2 instance with a fresh profile. It has no Madify update or translation logic. The control and Madify run on separate hosts. The comparison does not establish identical runtime versions or explain every background connection.
- Each `windows` item records counts since the preceding snapshot. Seconds are cumulative within each launch. The control clock starts at process launch. Madify's clock starts when the window is detected. App and WebView2 labels come from matching loopback sockets to processes. The proxy denies CONNECT before TLS, retains selected destination names and groups other hosts. Requests from unrelated processes are excluded from the interpretation. Direct traffic outside the proxy is unmeasured.
- The local fixture reports marker presence as bits. The three bits after seed, check or later represent the cookie, localStorage and sessionStorage. The durable pair represents IndexedDB and Cache Storage. A 1 means readable, 0 means absent and X means the API check failed. Pulse counts are five-second page heartbeats, not external telemetry. Shutdown records list whether the synthetic seed URL marker appeared in each available Madify history or session file.
- A missing marker indicates that the test page could not read it in that session. This is not a forensic disk wipe test. The loopback origin, blocked external requests, platform and short number of repetitions limit generalization.

## Crash recovery and profile residue

We used the [Windows probe](madify_residue.py) on disposable Windows Server 2025 runners with the pinned portable release. Each case used a new data directory, synthetic content on loopback, an empty bookmarks file, no sync and no accounts. We left updates off. We used the same origin and directory when restarting a case. The [measurements](madify-residue.json) contain event counts and file scan summaries with marker labels. Variable IndexedDB and Cache Storage paths are grouped by directory.

### What we tested

- **Close** sends WM_CLOSE. For Ember we first let its one-minute timer expire and kept a regular start tab open.
- **Host** terminates the Madify process while the test page is active. WebView2 is not explicitly stopped in this case.
- **Tree** force-stops the test process and its descendants with Windows taskkill while the page is active. Neither forced stop reproduces power loss or a specific application fault.
- **Restore** repeats the tree stop with session restore enabled, the [1.2.3 default](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/store.rs#L108-L125). The second launch is an ordinary window with no URL argument. We count requests for the original URL independently of storage. An automatic reload can write new markers, so we do not use that page to test persistence.

The first three cases disable automatic restoration. A second page on the same origin reads five storage entries without writing their marker values. The code after `/bits/` records the cookie, localStorage, sessionStorage, IndexedDB and Cache Storage in that order. A 1 means the expected value was written on the seed page or an entry was readable on the check page. The check page does not contain the original values.

### Disk check

We searched regular files under the disposable Madify data directory, including its [WebView2 user data folder](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/user-data-folder), seven seconds after each exit. Each run used different random markers for the URL path, title, five storage values and a cacheable resource body. The main HTML response used no-store. The scanner searched for contiguous UTF-8 and UTF-16LE bytes and reported relative paths, file counts, unreadable files and byte totals.

A match establishes readable bytes in a file. It does not establish that a page can recover them. The test page itself included the five storage values, so a byte match alone cannot identify the writer. A missing match does not prove secure erasure. We did not decode compressed or encrypted data, inspect deleted space, process memory, the pagefile, Windows logs, crash dumps or other directories.

### Results on Windows Server 2025

[Five Windows jobs](https://github.com/bormaxi8080/browsers-antidetect/actions/runs/52141111075) ran one trial per condition. Every writer verified all five values before shutdown. The table shows what a new page could read on restart with restore off.

| Window or tab | Close | Host | Tree | Readable markers on disk after first exit |
| --- | --- | --- | --- | --- |
| Regular | 11011 | 11011 | 01011 | 7 of 8 in each case |
| Private | 00000 | 00000 | 00000 | 0 of 8 in each case |
| Ember | 00000 | 00000 | 00000 | 0 of 8 in each case |

In all three regular profiles, the original URL and title appeared in `riwayat.json`, `sesi.json` and WebView2's `Default/History`. Turning off restore still left a session file. See the [session writer](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L1625-L1656) and [startup logic](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L888-L911).

The sessionStorage marker appeared in a Session Storage log after each regular exit, even though the new page could not read it. The localStorage, IndexedDB, Cache Storage and HTTP resource markers also appeared in their corresponding WebView2 directories. The cookie illustrates the opposite limitation. Its value never matched the byte scan, yet the page could read a cookie after Close and Host. The single Tree result is insufficient to predict cookie persistence. Private and Ember directories still contained files. No file read errors were reported.

With restore enabled after a tree stop, Madify requested the original regular URL once within 12 seconds of startup. We saw no such request after the private or Ember trials in that period. Reopening Madify may contact a previously visited site without a new navigation by the user.

## Storage isolation across tabs

One Ember tab wrote the five entries. The following checks ran on the same loopback origin in the same window.

| Reader | Result |
| --- | --- |
| Regular tab while the first Ember tab was active | 00000 |
| Second Ember tab during overlap | 11011 |
| Same second tab, 41 seconds later, past the first timer | 11011 |
| New Ember tab after both timers elapsed | 00000 |
| New Ember tab after restart | 00000 |

The second Ember tab could read a cookie, localStorage, IndexedDB and Cache Storage. The sessionStorage entry stayed separate. The later check tested presence, including whether any cookie was visible. Timer boundaries follow the configured lifetime and request timing. Counts aggregate each interval and do not pinpoint the instant a tab closed. For separate accounts on one site, avoid overlapping Ember tabs. This test does not establish cross-origin sharing or isolation between separate profiles.
