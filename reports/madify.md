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

The [update code](https://github.com/madriztra/Madify-Source/blob/d87baa44dd11a4bcaab95943d0bc99648ca4093e/src/app.rs#L1324-L1334) checks GitHub on startup when updates are enabled outside private mode, then checks again after six hours. The pattern is consistent with this code. We could not see the HTTPS path or content. The proxy is not a full packet capture. Short runs cannot rule out delayed or direct connections. No live translation or Google account flow was exercised.

The [workflow](../.github/workflows/madify.yml) runs on changes to the Windows probe or by manual dispatch. It checks the pinned digests and provenance before launching the portable binary. The [probe](madify_windows.py) uses an ephemeral Windows user proxy and restores its settings. It terminates the test processes, so these runs do not establish ordinary close-time cleanup.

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
