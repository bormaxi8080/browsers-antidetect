# Choosing a browser extension for research

Start with the artifact you need. Finding an old copy of a page, preserving a page you visited and examining an extension package are different tasks. Each requires a different review of permissions.

## Five examples from the source inventory

| Tool | Purpose | What to verify before use |
| --- | --- | --- |
| [Chrome extension source viewer](https://chromewebstore.google.com/detail/chrome-extension-source-v/jifpbeccnghkjeaalbbjmodiffmgedin) · [project](https://github.com/Rob--W/crxviewer) | Inspect a published extension package and its declared permissions. | Match the package ID and version to the store listing. Source inspection alone cannot establish runtime behavior. |
| [Hunchly](https://hunch.ly/) | Organize and preserve web research as you browse. | Which pages and account-specific details can be captured, where they are stored and how exports are reviewed. |
| [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer) | Record items encountered during a supported browsing session for research. | Define the sample and obtain appropriate authorization. Exclude unnecessary personal data. |
| [Wayback Machine](https://chromewebstore.google.com/detail/wayback-machine/fpnmgdkabkmnadcjpehmlllkndpkmiak) | Find historical captures or request a save through the Internet Archive. | Looking up a record and submitting a new URL have different privacy consequences. |
| [Resurrect Pages](https://addons.mozilla.org/en-US/firefox/addon/resurrect-pages/) | Discover alternate copies of unavailable pages. | Confirm the current add-on version, the specific archive used, original URL and capture date. |

The names “Internet Archive” and “Wayback Machine” appear as separate entries in the draft. A shared brand does not establish identical software. Check publisher, identifier and platform before merging their records.

## A review before installation

1. **Identity.** Record the store URL, publisher, ID, version, update date and any official source link.
2. **Access.** Separate site access from API permissions and optional permissions. Compare [Chrome’s permission model](https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions) with [Firefox’s permission messages](https://support.mozilla.org/en-US/kb/permission-request-messages-firefox-extensions).
3. **Data handling.** Find out what is sent to an external service, whether a URL is published, who sees the output and how it can be deleted.
4. **Scope.** Prefer a dedicated test profile and the smallest necessary access. Keep ordinary accounts and confidential pages out of a capture trial.
5. **Export.** Inspect the saved artifact separately. Check whether it contains more data than the visible tab.

## A low-risk acceptance test

For a local capture tool that supports the example, use only the [synthetic article](../examples/article.html). Compare its visible date with the machine-readable value in the saved source. Then use the [two-list exercise](../research/dashboard-coverage.md) to distinguish a screenshot, a list of destinations and a complete export of occurrences.

For a lookup-only tool, document how it identifies an existing archive entry. Avoid submitting private URLs, internal addresses or session-bearing links. If an extension cannot handle a local fixture, record that limitation.

*Listings reviewed 15 December 2026. No extensions were installed or audited.* [Verify a capture](../preservation/verify-a-capture.md) · [Collection tools](../extraction/ecosystem.md)

[Match an extension to a historical listing](extension-review.md)

## Read the host icons

[Chrome](https://browsers.osintech.dev/#catalog?host=Chrome) and [Firefox](https://browsers.osintech.dev/#catalog?host=Firefox) icons identify extension hosts documented in a store, package review or upstream instructions. Check the linked store for current availability. A shared engine does not establish support for another browser. [Hunchly installers](https://support.hunch.ly/article/131-alternate-links-to-hunchly-installers) describe a desktop companion. Its extension has separate browser requirements.

## Extension directory by task

The catalog records the editions reviewed on 30 December 2026. A missing store means the package was not verified here. Store availability, pricing and permissions can change. Review the exact package before using it on a sensitive page.

| Task | Extension and listings | Use |
| --- | --- | --- |
| Archiving | [SingleFile](https://addons.mozilla.org/en-US/firefox/addon/single-file/) · [Chrome](https://chromewebstore.google.com/detail/mpiodijhokgodhhofbcjdecpffjipkle) · [GitHub](https://github.com/gildas-lormeau/SingleFile) | Saves a page, its images and styles in one HTML file. |
| Archiving | [Save Page WE](https://addons.mozilla.org/en-US/firefox/addon/save-page-we/) · [Chrome](https://chromewebstore.google.com/detail/dhhpefjklgkmgeafimnjhojgjamoafof) | Packages the displayed page as an HTML document for offline review. |
| Archiving | [WebScrapBook](https://addons.mozilla.org/en-US/firefox/addon/webscrapbook/) · [GitHub](https://github.com/danny0838/webscrapbook) | Captures pages to local storage or a configured archive server. |
| Evidence capture | [Copyfish](https://addons.mozilla.org/en-US/firefox/addon/copyfish-ocr-software/) | Recognizes text inside a selected image or PDF region. |
| Evidence capture | [FireShot](https://addons.mozilla.org/en-US/firefox/addon/fireshot/) · [Chrome](https://chromewebstore.google.com/detail/mcbpblocgmgfnpjjppndjkmgjaogfceg) | Captures a scrolling page as an image or PDF. |
| Metadata | [Exif Viewer](https://addons.mozilla.org/en-US/firefox/addon/exif-viewer/) | Displays EXIF and IPTC fields in local or remote JPEG files. |
| Metadata | [Flagfox](https://addons.mozilla.org/en-US/firefox/addon/flagfox/) | Shows a flag based on server location. A CDN can obscure the origin server. |
| Privacy | [Privacy Badger](https://addons.mozilla.org/en-US/firefox/addon/privacy-badger17/) · [Chrome](https://chromewebstore.google.com/detail/pkehgijcmpdhfbdbbnkijodmdjhbjlgp) · [GitHub](https://github.com/EFForg/privacybadger) | Blocks third-party tracking and provides controls for individual domains. |
| Privacy | [Decentraleyes](https://addons.mozilla.org/en-US/firefox/addon/decentraleyes/) · [Chrome](https://chromewebstore.google.com/detail/ldpochfccmkkmhdbclfhpagapcfdljkj) | Serves bundled copies of selected libraries in place of network requests. |
| Privacy | [uBlock Origin](https://addons.mozilla.org/en-US/firefox/addon/ublock-origin/) · [GitHub](https://github.com/gorhill/uBlock) | Filters requests using rules and lists. This entry covers the full Firefox extension. |
| Privacy | [Firefox Multi-Account Containers](https://addons.mozilla.org/en-US/firefox/addon/multi-account-containers/) · [GitHub](https://github.com/mozilla/multi-account-containers) | Separates site sessions into named Firefox containers. |
| Privacy | [Facebook Container](https://addons.mozilla.org/en-US/firefox/addon/facebook-container/) · [GitHub](https://github.com/mozilla/contain-facebook) | Opens Facebook in a dedicated Firefox container. |
| Accessibility | [Dark Reader](https://addons.mozilla.org/en-US/firefox/addon/darkreader/) · [Chrome](https://chromewebstore.google.com/detail/eimadpbcbfnmbkopoojfekhnkhdbieeh) · [GitHub](https://github.com/darkreader/darkreader) | Adjusts colors and contrast to produce darker page themes. |
| Accessibility | [WAVE Evaluation Tool](https://addons.mozilla.org/en-US/firefox/addon/wave-accessibility-tool/) · [Chrome](https://chromewebstore.google.com/detail/jbbplnpkjmmeebjpijfedlgcdilocofh) | Annotates page elements to support manual accessibility checks. |
| Accessibility | [Read Aloud](https://addons.mozilla.org/en-US/firefox/addon/read-aloud/) · [Chrome](https://chromewebstore.google.com/detail/hdhinadidafjejdhmfkjgnolgimiaplp) · [GitHub](https://github.com/Read-Aloud/read-aloud) | Reads page text using a selected speech voice. |
| Developer tools | [Web Developer](https://addons.mozilla.org/en-US/firefox/addon/web-developer/) · [Chrome](https://chromewebstore.google.com/detail/bfbameneiokkgbdmiekhjnmfkcnldhhm) · [GitHub](https://github.com/chrispederick/web-developer) | Adds controls for inspecting styles, forms and other page features. |
| Developer tools | [React Developer Tools](https://addons.mozilla.org/en-US/firefox/addon/react-devtools/) · [Chrome](https://chromewebstore.google.com/detail/fmkadmapgofadopljbjfkapdkoienihi) · [GitHub](https://github.com/facebook/react) | Inspects React components and profiles updates in developer tools. |
| Developer tools | [Vue.js devtools](https://addons.mozilla.org/en-US/firefox/addon/vue-js-devtools/) · [Chrome](https://chromewebstore.google.com/detail/nhdogjmejiglipccpnnnanhbledajbpd) · [GitHub](https://github.com/vuejs/devtools) | Explores Vue application state and components in the browser. |
| Developer tools | [Redux DevTools](https://addons.mozilla.org/en-US/firefox/addon/reduxdevtools/) · [Chrome](https://chromewebstore.google.com/detail/lmhkpmbekcpmknklioeibfkpmmfibljd) · [GitHub](https://github.com/reduxjs/redux-devtools) | Records Redux actions for state inspection and replay. |
| Developer tools | [Stylus](https://addons.mozilla.org/en-US/firefox/addon/styl-us/) · [Chrome](https://chromewebstore.google.com/detail/clngdbkpkpeebahjckkjfobafhncgmne) · [GitHub](https://github.com/openstyles/stylus) | Applies user styles to selected sites. |
| Translation | [Simple Translate](https://addons.mozilla.org/en-US/firefox/addon/simple-translate/) · [Chrome](https://chromewebstore.google.com/detail/ibplnjkanclpjokhdolnendpplpjiace) · [GitHub](https://github.com/sienori/simple-translate) | Translates selected or typed text in a browser popup. |
| Translation | [To Google Translate](https://addons.mozilla.org/en-US/firefox/addon/to-google-translate/) · [GitHub](https://github.com/itsecurityco/to-google-translate) | Sends a selection to Google Translate from the context menu. |
| Tab management | [Tab Session Manager](https://addons.mozilla.org/en-US/firefox/addon/tab-session-manager/) · [Chrome](https://chromewebstore.google.com/detail/iaiomicjabeggjcfkbimgmglanimpnae) · [GitHub](https://github.com/sienori/Tab-Session-Manager) | Saves sets of windows and tabs for later restoration. |
| Tab management | [OneTab](https://addons.mozilla.org/en-US/firefox/addon/onetab/) · [Chrome](https://chromewebstore.google.com/detail/chphlpgkkbolifaimnlloiipkdnihall) | Converts open tabs into a list that can be restored later. |
| Tab management | [Tree Style Tab](https://addons.mozilla.org/en-US/firefox/addon/tree-style-tab/) · [GitHub](https://github.com/piroor/treestyletab) | Organizes related tabs as a tree in the Firefox sidebar. |
| Tab management | [Sidebery](https://addons.mozilla.org/en-US/firefox/addon/sidebery/) · [GitHub](https://github.com/mbnuqw/sidebery) | Combines vertical tab trees, panels and bookmarks in the sidebar. |
| Research | [Link Gopher](https://addons.mozilla.org/en-US/firefox/addon/link-gopher/) · [GitHub](https://github.com/az0/linkgopher) | Collects and deduplicates links from the current page. |
| Research | [Search by Image](https://addons.mozilla.org/en-US/firefox/addon/search_by_image/) · [Chrome](https://chromewebstore.google.com/detail/cnojnbdhbhnkbcieeekonklommdnndci) · [GitHub](https://github.com/dessant/search-by-image) | Routes a selected image to reverse image search providers. |
| Monitoring | [Update Scanner](https://addons.mozilla.org/en-US/firefox/addon/update-scanner/) · [GitHub](https://github.com/sneakypete81/updatescanner) | Checks selected pages for changes and highlights updates. |
| Monitoring | [PageProbe](https://addons.mozilla.org/en-US/firefox/addon/pageprobe/) | Watches selected page content for changes and sends notifications. |

## Reading package evidence

The [package snapshot](https://github.com/bormaxi8080/browsers-antidetect/blob/main/data/extension-packages.json) covers 23 Chrome and 40 Firefox packages. The publisher in the main profile identifies the project or listing author. The comparison shows store-specific names when available. Developer contacts alone do not establish legal ownership.

1. Check the listing title, ID and project links. For Firefox use the [Mozilla Add-ons API](https://addons.mozilla.org/api/v5/addons/addon/single-file/) to match the slug to the GUID and verify the published file hash. Zeeschuimer uses a project release on GitHub.
2. Read only the package manifest without installing the extension. Chrome packages were requested for browser version 145.0.0.0. Record the returned version and SHA-256. The store may serve different builds by client or date. A digest identifies the reviewed bytes and does not verify a signature.
3. Separate API names from match patterns in required and optional arrays. Merge host patterns with the corresponding host permission arrays. See [Chrome permissions](https://developer.chrome.com/docs/extensions/develop/concepts/declare-permissions) and [Firefox permissions](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/permissions).
4. Check content scripts, browser grants and actual traffic separately. A policy link records a disclosure. Missing evidence for another edition or policy remains open. Earlier network observations apply only to the versions named in those reports.
