# Privacy and supply chain advisories

Reviewed 27 December 2026. These are editorial recommendations based on published evidence. We inspected package files without running the applications. A missing notice means no finding is recorded here. It conveys no assurance of safety.

[Review all catalog entries and remaining questions](privacy-review.md) · [Extension revocation checks](#extension-revocation-checks)

## How to read a notice

A vendor disclosure documents a feature or data flow. A measured finding concerns a particular build. A historical incident may already be fixed. Only the explicitly labeled editorial recommendation expresses a suitability judgment. No notice alone is a malware verdict. Follow the source for scope before changing protections.

## Russian project scope

Reviewed 29 December 2026. For sensitive investigations that require independence from Russian publishers, contributors or distribution infrastructure, the catalog recommends reviewing these dependencies before using a listed build. This is an editorial precaution. A country label alone establishes neither surveillance nor malicious behavior. Separate the publisher, package, update channel and deployment context. No new network or binary tests were performed for these notices.

## Yandex Browser

**Unsafe for sensitive research.** Our precaution reflects concerns about spyware-like tracking. We have no evidence here establishing that current releases are spyware.

- In [2020 desktop measurements](https://www.scss.tcd.ie/Doug.Leith/pubs/browser_privacy.pdf), Douglas Leith reported that Yandex Browser sent a hashed hardware identifier to backend servers.
- In 2025, the [Local Mess researchers](https://localmess.github.io/) identified the native Android app `com.yandex.browser` version **25.4.1.100** among apps involved in connecting web activity to app identifiers through Yandex Metrica. The researchers subsequently reported that **Yandex stopped the practice**. This finding concerns an installed Android app. It does not establish the same behavior in every desktop release or in Yandex Search.

For confidential sources, choose an independently reviewed environment until the relevant edition has a current assessment. The risk judgment is ours. The cited researchers reported observations about specific versions.

## Microsoft Edge

[Leith’s 2020 measurements](https://www.scss.tcd.ie/Doug.Leith/pubs/browser_privacy.pdf) found that the tested Edge installation transmitted a hardware UUID to Microsoft. A device identifier can persist beyond a browser reinstall. The same study discusses long-lived identifiers in Chrome and Firefox. Their presence alone cannot establish covert cross-app surveillance. Reassess the current platform, policy and diagnostic settings before generalizing.

## UC Browser

[Citizen Lab in 2016](https://citizenlab.ca/research/a-tough-nut-to-crack-look-privacy-and-security-issues-with-uc-browser/) documented weak protection of identifying data in Windows and Android versions. Alibaba reported fixes. Follow-up testing showed substantial improvements and some remaining concerns in the Android builds examined. This was a data protection issue. Intent cannot be inferred from weak transport protection.

## Madify

**Madify 1.2.3 shares cookies, localStorage, IndexedDB and Cache Storage across overlapping Ember tabs on the same origin. Page translation can include hidden text and later additions.** The [privacy policy](https://getmadify.github.io/privacy.html) and [translation code](https://github.com/madriztra/Madify-Source/blob/6a484e8d38da0df375dd1c452b95c91a427cd510/src/translate.rs) describe sending the selected text or page content to Google Translate. Avoid translating confidential material. Leave Google Drive sync off if browsing history must stay local. The [sync file list](https://github.com/madriztra/Madify-Source/blob/6a484e8d38da0df375dd1c452b95c91a427cd510/src/sync.rs) excludes the download list, session state and extensions.

**Recovery and local traces.** In the [Windows restart tests](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#crash-recovery-and-profile-residue), the regular profile retained the page URL and title on disk even with session restore off. With restore on, Madify requested the regular page again after a forced stop. Private and Ember restarts showed no readable test entries or matching file contents in the profile scan. This does not establish secure erasure.

**Self-closing tabs.** In the [Ember test](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#ember-tabs-and-private-windows), the second tab could still read the first tab's cookie and localStorage after the first timer elapsed. The [five-storage test](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#storage-isolation-across-tabs) also found IndexedDB and Cache Storage entries in the second Ember tab. Its sessionStorage stayed separate. A regular tab in the same window saw none of the five entries, and neither did a fresh Ember tab after both timers elapsed. Avoid overlapping Ember tabs for separate accounts on one site.

**Changing pages.** In the ten-minute tests, both the normal and private windows tried to reach Google Translate when we invoked page translation. In the [Windows test](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#translation-on-windows), Madify attempted a second connection to Google Translate when a paragraph appeared after translation started. We observed no new attempt for the next paragraph after restoring the original. Turn off page translation before loading sensitive material.

**Translation scope.** In an [offline replay of the 1.2.3 code](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#translation-request-contents), full-page translation included the title, hidden text and text below the viewport. It also picked up a paragraph added later. Selecting a word alone did not trigger a translation request. Clicking the quick translation button included just that word. If only a short excerpt is suitable for Google, prefer selection translation and avoid translating the whole page.

**Sync and deletion.** The [offline sync test](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#what-sync-copies-and-what-survives-opt-out) found full history URLs including query strings, timestamps and titles in the upload body. Settings included a synthetic download folder path and notification permissions. When you disable sync or sign out, Madify tries to delete the local token and leaves the Drive file in place. If you want to remove existing data, review the [Drive app data folder](https://developers.google.com/workspace/drive/api/guides/appdata) and [Google account connections](https://support.google.com/accounts/answer/13533235?hl=en) separately.

**Windows release.** [Signature and provenance checks](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#release-files) found no Authenticode signature on the GitHub installer or portable EXE. GitHub verified the build attestations for both files and the ZIP. These results do not cover Microsoft Store packages.

**Network observations.** In [Windows startup tests](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#windows-network-observations), the Madify process tried api.github.com on ordinary launch. With updates off and default bookmarks present it still tried Google, Gmail and YouTube. Madify checks icons for saved sites. A synthetic bookmark triggered requests for the favicon and site root without a visit. An empty bookmark list produced no such requests. Review saved sites before launching a sensitive session. No Google account was used. The proxy blocked those connections before TLS, so they do not establish transfer of browsing history. See the [ten-minute observations](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/madify.md#ten-minute-network-tests) for separate Madify and WebView2 counts. WebView2 tried edge.microsoft.com in both window modes. We did not see this in the standalone control.

**Google sign-in.** In the default configuration, the [desktop client](https://github.com/madriztra/Madify-Source/blob/6a484e8d38da0df375dd1c452b95c91a427cd510/src/google.rs) uses a [Madify helper on Cloudflare](https://github.com/madriztra/Madify-Source/blob/6a484e8d38da0df375dd1c452b95c91a427cd510/server/src/index.js) for authorization code exchange and token refresh. The publisher says the helper does not log or store tokens. We could not verify the deployed service. The client uses [Windows data protection](https://github.com/madriztra/Madify-Source/blob/6a484e8d38da0df375dd1c452b95c91a427cd510/src/store.rs) for its saved refresh token.

**Update checks.** The [GitHub updater](https://github.com/madriztra/Madify-Source/blob/6a484e8d38da0df375dd1c452b95c91a427cd510/src/update.rs) checks the installer against the SHA-256 digest in GitHub release metadata. This checks consistency with that metadata. Record the Microsoft WebView2 runtime separately because it renders pages. This review covers the [1.2.3 release notes](https://github.com/madriztra/Madify/releases/tag/v1.2.3) and [published source](https://github.com/madriztra/Madify-Source/blob/6a484e8d38da0df375dd1c452b95c91a427cd510/Cargo.toml). The tests do not establish covert tracking.

## Maxthon

[Exatel in 2016](https://exatel.pl/app/uploads/2016/07/exatel-report-maxthon-EN.pdf) reported that diagnostic uploads continued after opting out of the user experience program. [Maxthon disputed the scope](https://news.softpedia.com/news/maxthon-browser-collects-sensitive-data-even-if-users-opt-out-506327.shtml) of the information sent after opting out. The report warrants checking consent and telemetry on the exact release in use.

## AdsPower

**Supply chain incident in January 2025 affected wallet extensions. Separately, deleted profiles can remain in Trash for 30 days.** [MetaMask’s January 2025 security report](https://metamask.com/en-GB/news/metamask-security-report-january-2025) describes malicious substitutions of wallet extensions in the AdsPower distribution channel. This was a third-party supply chain compromise. It provides no basis for labeling the profile manager itself spyware.

The [Trash guide](https://help.adspower.com/docs/trash) says that restoring a profile preserves login and proxy settings. Access requires a paid plan and permission. Emptying Trash removes the recovery option. The guide gives no backup erasure deadline.

## Apple Safari

**Search suggestions on Mac can disclose text to the search provider before you submit it.** Check the search engine suggestions setting before typing case names. This path is separate from Apple’s own Safari Suggestions. [Source and scope](https://support.apple.com/guide/safari/customize-searching-ibrwe75c2a3c/mac).

## Google Chrome

**Enhanced Safe Browsing sends visited URLs and samples of page content to Google.** This additional inspection is a protection feature. Check the protection level and organizational requirements before opening sensitive URLs. Standard protection has different reporting rules. [Source and scope](https://support.google.com/chrome/answer/13844634?hl=en).

## Mozilla Firefox

**Firefox telemetry can send device details and feature interactions to Mozilla.** Review technical and interaction data controls under Privacy & Security. Examples include load times and tab feature use. This evidence does not establish transmission of a full browsing history. [Source and scope](https://support.mozilla.org/en-US/kb/technical-and-interaction-data).

## Brave

**Brave fixed a regular-window onion DNS leak in 1.20.110. Its desktop Tor windows have separate limits.** The 2021 release notes tie the fix to a specific window type. DNS requests can disclose the requested hostname. This finding does not concern the standalone Tor Browser. [Source and scope](https://community.brave.app/t/release-channel-1-20-110/209974). The [desktop guide](https://support.brave.app/hc/en-us/articles/360018121491-What-is-a-Private-Window-with-Tor-Connectivity) describes a private window that routes traffic through Tor. It lacks many Tor Browser protections. Brave recommends Tor Browser when safety depends on anonymity.

## DuckDuckGo

**After a DuckDuckGo ad click, the advertiser’s site can send conversion requests to bat.bing.com.** The [tracking protection guide](https://duckduckgo.com/duckduckgo-help-pages/privacy/web-tracking-protections) says the browser blocks these requests elsewhere. Its first-party cookie protection expires cookies set by those requests after seven days. That limit applies to browser cookies and says nothing about retention on Microsoft servers. [Broader blocking in 2022](https://usc.spreadprivacy.com/more-privacy-and-transparency/) did not eliminate this specific exception.

## Vivaldi

**Vivaldi retained the installation profile ID used in daily check-ins.** The [updated counting explanation](https://help.vivaldi.com/desktop/privacy/how-we-count-our-users/) says that alternative methods gave inconsistent counts. The proposed phase-out stalled. The publisher lists browser version, CPU architecture and screen resolution for user counting. A persistent installation ID can link check-ins. The policy alone does not show the content of current network traffic. [Source and scope](https://vivaldi.com/privacy/browser/).

## Opera GX

**Ad personalization can use an installation ID and broad browsing interests with consent.** Opera describes a randomized identifier separate from account identity. Review advertising consent in GX. The cited disclosure is specific to this product. [Source and scope](https://blogs.opera.com/news/2026/07/data-privacy-opera-gx/).

## Samsung Browser

**Samsung’s optional Customization Service may analyze browsing history, search terms and bookmarks.** Check whether the Samsung account service is enabled for this device and region. The US notice describes possible processing for personalization. It does not establish collection by every installation. [Source and scope](https://www.samsung.com/us/account/customization-service/).

## Onion Browser

**On iOS some embedded audio or video traffic may bypass Tor.** The project attributes this limitation to OS-controlled networking. A direct connection could reveal a network address. Do not assume that every embedded resource shares the page’s network route. [Source and scope](https://onionbrowser.com/about).

## Dia

**AI requests can send prompts and relevant page content to external model providers.** The publisher names Anthropic, Google and OpenAI as examples. Review the selected context before asking about confidential pages. Ordinary page views are outside this claim. [Source and scope](https://trust.diabrowser.com/faq).

## Arc

**Historical Boosts vulnerability fixed in August 2024. The publisher reported no affected users.** The Browser Company also disabled automatic activation of JavaScript Boosts on synced devices in 1.61.2. Check synced customizations. No actual surveillance was demonstrated in this disclosure. [Source and scope](https://arc.net/blog/investing-in-security).

## Tor Browser

**Historical Windows exploitation reported in 2016. Tor Browser 6.0.7 shipped the security update.** The project reported active exploitation on Windows and an underlying Firefox issue affecting other platforms. A browser compromise can undermine privacy. This is separate from telemetry and from the Tor network itself. [Source and scope](https://blog.torproject.org/tor-browser-607-released/).

## ChatGPT Atlas

**Retired browser. Deleting ChatGPT chats does not erase Atlas browser memories or cookies.** OpenAI says Atlas no longer receives updates. Follow the retirement guidance for browser-specific data requests. Protect any exported password file until import and remove it afterward. [Source and scope](https://help.openai.com/en/articles/20001371-chatgpt-atlas-retirement).

## Comet

**Brave reported a fix for a 2025 assistant disclosure. Comet also offers site-specific task restrictions.** Brave, a browser competitor, demonstrated that untrusted page content could influence the assistant across sites. Its follow-up concerns that specific demonstration. No evidence of widespread collection follows from the test. [Source and scope](https://brave.com/blog/comet-prompt-injection/). On 13 August 2025 Brave described an apparent fix. [Perplexity’s controls](https://www.perplexity.ai/en-GB/hub/blog/introducing-privacy-snapshot) let users block tasks on selected sites or disable assistant interactions and history access. The controls alone cannot establish that later builds resist every cross-site disclosure.

## NanoBrowser

**AI tasks send screenshots and HTML to the chosen model provider. Analytics starts enabled.** The extension policy lists a random identifier for analytics and a settings opt-out. Turning off analytics does not change the model provider’s role in processing tasks. [Source and scope](https://github.com/nanobrowser/nanobrowser/blob/master/PRIVACY.md).

## Alibaba Page Agent

**The test API processes data via Alibaba Cloud. A configured remote model receives task data.** The project warns against sensitive inputs. Verify the model endpoint and processor before use. A local model and the hosted testing API have different boundaries. [Source and scope](https://github.com/alibaba/page-agent/blob/main/docs/terms-and-privacy.md).

## Skyvern

**Skyvern documents usage telemetry with an opt-out for self-hosted instances.** The project documents SKYVERN_TELEMETRY=false. Check the deployed version. Analytics controls do not govern the separate model service. [Source and scope](https://github.com/skyvern-ai/skyvern).

## Selenium WebDriver

**Selenium Manager reports usage statistics to Plausible unless opted out.** This applies to the driver management component when invoked. The documentation explains its avoid-stats setting. This disclosure does not establish collection of visited pages. [Source and scope](https://www.selenium.dev/documentation/selenium_manager/).

## Playwright

**Saved traces may expose request and response bodies, headers and page state.** Inspect and restrict trace archives before uploading CI artifacts. Trace Viewer can load archives in the browser. Recording and sharing are distinct decisions. [Source and scope](https://playwright.dev/docs/trace-viewer).

## Microsoft Playwright MCP

**The default persistent profile can retain signed-in sessions between tasks.** Choose an isolated context for unrelated tasks and review the profile directory’s access controls. Attaching the agent to an existing browser changes which data is in scope. [Source and scope](https://github.com/microsoft/playwright-mcp).

## Selenium Wire

**Captured requests and responses are written to the system temporary directory by default.** A capture can contain session cookies and private responses. Limit access to the storage location and retire old captures. This is local recording. [Source and scope](https://github.com/wkeeling/selenium-wire).

## Linked Helper

**Standalone Linked Helper stores collected account data in a local database.** Include copies in backup and deletion policies. This statement covers local storage in the standalone edition. It does not assess integrations or network traffic. [Source and scope](https://support.linkedhelper.com/hc/en-us/articles/360015376519-Is-Linked-Helper-a-cloud-solution-Can-it-process-my-leads-while-PC-is-off).

## Requests

**Historical credential exposure in Requests before 2.32.4 (CVE-2024-47081).** The GitHub advisory concerns .netrc authentication and URL handling. Verify the installed dependency including transitive copies and update to a supported patched release. [Source and scope](https://github.com/advisories/GHSA-9hjg-9r4m-mvj7).

## Scrapy

**Scrapy before 2.11.2 could expose local file data through unsafe redirect handling.** The May 2024 advisory requires particular control over crawl inputs and access to results. Check the deployed package and restrict access to stored output. [Source and scope](https://github.com/scrapy/scrapy/security/advisories/GHSA-23j4-mw76-5v7h).

## Apify

**Anyone with a resource ID may read data when the corresponding sharing mode is enabled.** Apify documents access without an account in that mode. Check dataset access before distributing run links and use restricted access for private records. [Source and scope](https://docs.apify.com/account/collaboration/general-resource-access).

## Crawlee

**Local Crawlee runs can persist extracted data in the working directory.** The JavaScript guide describes the default storage directory. Keep captured data out of source control and remove it when the retention period ends. [Source and scope](https://crawlee.dev/js/docs/introduction/saving-data).

## Firecrawl

**Hosted scraping can involve third-party data providers. Check routing and zero retention settings.** The documentation distinguishes provider-routed results from ordinary scrapes. Verify the team policy and provider metadata before processing sensitive URLs. [Source and scope](https://docs.firecrawl.dev/features/scrape).

## Thunderbit

**Thunderbit says extraction sends target page HTML to Google Gemini for processing.** Selected output columns may cover less information than the source HTML. Check the whole page for personal information before starting an extraction. [Source and scope](https://thunderbit.com/privacy-policy).

## Zapier

**Zap history retains automation run data. The retention period depends on plan and settings.** Check who can inspect past runs. Zapier documents custom retention for Enterprise administrators. Review downstream copies separately. [Source and scope](https://help.zapier.com/hc/en-us/articles/8496327478413-Customize-data-retention-in-Zapier).

## Browserless

**BrowserQL replays can expose page text and unrecognized inputs. Hosted retention ranges from 1 to 90 days by plan.** This concerns sessions where replay is enabled. Verify masking and recording access before testing forms containing personal information. [Source and scope](https://docs.browserless.io/browserql/session-management/session-replay).

Browserless masks recognized fields such as passwords, but echoed values on confirmation pages remain visible. The plan at registration sets each replay’s lifetime. Free keeps one day, Prototyping seven, Starter 30, Scale 90 and other plans 30. Changing plans does not reset existing recordings. Hourly cleanup can be delayed by retries. These timings cover hosted replay only.

## Hyperbrowser

**Hyperbrowser stores session recordings in the cloud. Retention depends on the plan.** The two recording formats expose different information. Review both before sharing bug reports and verify deletion for hosted copies. [Source and scope](https://www.hyperbrowser.ai/docs/sessions/recordings). The [plan table](https://www.hyperbrowser.ai/pricing) lists seven days for Free, 30 for Startup and Scale, and at least 180 for Enterprise. Check contract terms before recording. These are service retention periods, not verified backup deletion times.

## TestMu AI

**TestMu AI enables Selenium video by default. Web Automation normally keeps videos, logs and screenshots for 30 days.** This scope is limited to the documented Selenium capabilities. Review recording controls and access to artifacts before testing personal accounts. [Source and scope](https://www.testmuai.com/support/docs/selenium-automation-capabilities/). The [retention policy](https://www.testmuai.com/support/docs/data-retention-policy/) measures from creation and includes network and console logs. Enterprise customers can request extensions. Check the contract before relying on expiry.

## GoLogin

**Sync can upload cookies and local storage. GoLogin retains deleted profiles for at least five days.** Review devices, account access and sharing before opening sensitive sites. A synced profile can include active account state. [Source and scope](https://support.gologin.com/en/articles/14404855-profile-synchronization). The [recovery guide](https://support.gologin.com/en/articles/14405342-restore-deleted-profiles) offers restoration on paid plans. Its 120 hours are a minimum retention period. No upper bound for backups follows from this guarantee.

## Multilogin

**Cloud profiles can share session data across devices. Profiles in Trash remain until restored or permanently removed.** The vendor distinguishes local and cloud storage. Check the selected profile mode and who can open shared profiles. [Source and scope](https://multilogin.com/academy/multilogin-cloud-and-local-storage/). The [trash documentation](https://multilogin.com/help/how-to-use-trash-bin/) also covers templates and extensions. Review Trash separately from account access. It gives no deadline for erasure of backup copies.

## Kameleo

**Cloud profiles reside on Kameleo servers. Local workspaces and exported profiles leave separate copies.** Check the storage mode for each profile. Include exports in retention and device disposal procedures. [Source and scope](https://help.kameleo.io/article/77-what-traces-does-kameleo-leave-is-the-data-online-or-offline).

## Dolphin Anty

**Cloud synchronization stores browser profile data on Dolphin servers.** The vendor documents a dependency between sharing and sync settings. Review team access before changing synchronization. [Source and scope](https://docs.dolphin-anty.com/en/working-with-profiles/profile-cloud-sync).

## Incogniton

**Profile data and settings can synchronize through encrypted cloud storage.** The vendor describes encryption and multi-device access. Verify which team members and devices may open a profile. Encryption does not limit authorized sharing. [Source and scope](https://docs.incogniton.com/welcome/introduction-to-incogniton).

## Octo Browser

**Stopping a mobile cloud profile can sync its data. Octo documents a separate Trash limit of 72 hours.** The mobile settings guide distinguishes storage modes. Closing a session can trigger synchronization. Check storage selection before use. [Source and scope](https://docs.octobrowser.net/en/mobile/profiles/profiles-settings/). The [profile Trash guide](https://docs.octobrowser.net/en/profiles/trash-bin/) describes a maximum recovery window. Do not assume that mobile storage, exports or service backups follow the same schedule.

## MoreLogin

**Cookie synchronization can save generated cookies when a profile closes.** Check the synchronization settings before using shared profiles. Retained cookies may outlive the task that created them. [Source and scope](https://support.morelogin.com/en/articles/10198603-setting-center).

## AliasMode

**Cloud mode synchronizes encrypted profiles and keeps deleted profiles in trash for 30 days.** The policy describes a local working cache and workspace membership. Local mode is distinct. Check device access and the trash retention window when removing a profile. [Source and scope](https://aliasmode.com/privacy/).

## OpenTabs

**OpenTabs discloses opt-out anonymous telemetry and a local audit log.** Local execution and usage reporting are separate. Check telemetry preferences and restrict access to logs. The project describes telemetry as anonymous. [Source and scope](https://github.com/opentabs-dev/opentabs).

## The Hound

**The publisher describes an integrated proxy routing traffic through servers in Hungary.** The proxy is an additional trust boundary. Confirm the operator, visible metadata, logging period and configuration before sensitive work. Location alone provides no evidence of misconduct. [Source and scope](https://truth-hounds.org/the-hound/).

## DNSlytics

**DNSlytics 4.0.6.7 for Chrome tried addon.dnslytics.uk on My IP before and after restart. Firefox 4.0.6.6 contains the lookup code.** Both declare `activeTab` and HTTPS access to DNSlytics subdomains. The popup extracts a host from the tab URL and filters some private addresses. That filter cannot identify every confidential domain. The [Firefox notice](https://addons.mozilla.org/en-US/firefox/addon/ip-address-and-domain-info/privacy/) says new hosts may enter the database. The code comparison does not verify server retention. [Chrome listing](https://chromewebstore.google.com/detail/ip-address-and-domain-inf/lhgkegeccnckoiliokondpaaalbhafoa) · [Firefox listing](https://addons.mozilla.org/en-US/firefox/addon/ip-address-and-domain-info/) · [Package evidence](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-comparison.json). In [two Chrome profiles](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md), opening the popup as a tab without a target showed no request before selecting My IP. The proxy blocked the subsequent connection. This action is separate from looking up the current hostname. A [restart test](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#restart-tests) reproduced the same destination in both sessions. Visiting the local fixture alone produced no observed lookup during the six-second window.

[Chrome Safety Check observation](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/chrome-safety-check.json) · 27 December 2026. Chrome showed this store build as enabled without a visible review warning. The profile summary contained no per-extension verdict.

## Tampermonkey

**Tampermonkey 5.5.1 kept the local Matomo visitor ID after opt-out. In a simulated day, a sampled Chrome settings tab still attempted a ping. Reload it after opting out.** **What to check.** Open Dashboard → Settings → Anonymous statistics. In the [Chrome Web Store build](https://chromewebstore.google.com/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo) the box was checked on first inspection. After we cleared it and reloaded settings it stayed unchecked. In the [Firefox build](https://addons.mozilla.org/en-US/firefox/addon/tampermonkey/) the popup offered a choice. After declining, we reopened the popup without seeing the prompt again.

**Chrome timer.** After opting out, close or reload any open Tampermonkey settings tabs. In [two controlled tests](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#chrome-options-timer), an already open tab tried a Matomo ping with the same ID after we cleared the checkbox and advanced its clock by a day. After reload and restart we saw no further ping while opted out. We selected the sample explicitly and blocked delivery. These results concern the options page only. Both browsers also tried www.tampermonkey.net on installation.

**Chrome withdrawal.** In [Chrome for Testing](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#chrome-consent-withdrawal), the checkbox stayed off after restart. In a profile with sampling explicitly enabled for this experiment, the options page retained the same local visitor ID across withdrawal, restart and a new grant. This was an unpacked build with the store ID. The test does not measure how many installations create an ID.

**Daily statistics.** In an [offline replay of the Firefox tracker](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#firefox-daily-timer), a sampled profile with statistics on generated a ping at 24 hours and again at 48 hours. Turning statistics off cancelled the next ping. The test kept the background page active. Firefox can unload it, so actual daily transmission remains unverified.

**Withdrawing consent.** In [one sampled Firefox profile](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#firefox-consent-withdrawal), the setting stayed off after restart. The same local visitor ID remained when we enabled statistics again. The proxy saw an analytics connection attempt on the enabled startup and another after re-enabling. We saw none while statistics were off. This test cannot establish server retention or which fields reached the publisher.

**Firefox consent.** In [two fresh profiles](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#firefox-consent-and-restart), Anonymous statistics stayed checked after Enable and unchecked after No, including after restart. The consenting profile tried the analytics host in both sessions. The declining profile still tried the blocklist host after restart. The proxy blocked connections before TLS. [Matomo event selection](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#how-tampermonkey-selects-matomo-events) also depends on the event and a random sampling decision, so these two profiles cannot establish a general rate or rule out other traffic.

**Chrome network evidence.** In [paired Chrome tests](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#tampermonkey-statistics), both settings produced attempts to reach the publisher website and a blocklist host. Neither run reproduced the single earlier attempt to reach a.tampermonkey.net. The packages include a Matomo endpoint and code for a visitor identifier. We did not observe a delivered analytics payload. The [publisher policy](https://www.tampermonkey.net/privacy.php) describes statistics and automatic error reports. Review blocklist and update settings separately. See the [Firefox notice](https://addons.mozilla.org/en-US/firefox/addon/tampermonkey/privacy/).

**Permissions.** Downloads are optional in Chrome and required in Firefox. Firefox lists proxy access as optional. Chrome declares userScripts. Review each installed script independently. [Package evidence](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-comparison.json) · [First-run observations](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md) · [Restart tests](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#restart-tests).

[Chrome Safety Check observation](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/chrome-safety-check.json) · 27 December 2026. Chrome showed this store build as enabled without a visible review warning. The profile summary contained no per-extension verdict.

## Chameleon

**Chameleon 0.22.89.1 for Firefox tried sereneblue.github.io on installation. Optional IP settings use geoip-lookup.vercel.app.** The [Firefox package](https://addons.mozilla.org/api/v5/addons/addon/chameleon-ext/versions/6635921/) calls `/api/geoip` in `background.js` when IP-based time zone or enabled IP-based language selection is configured. The destination can see the requesting network address. The [extension notice](https://addons.mozilla.org/en-US/firefox/addon/chameleon-ext/privacy/) is not evidence of endpoint retention. No lookup was made. [Package evidence](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-comparison.json). [Two fresh profiles](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md) attempted the first host. A tab opened there on the repeat test. No connection to the geolocation endpoint appeared during these short startup checks. The [restart check](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#restart-tests) showed the first host during installation only. Neither observation window showed an attempt to the geolocation host. IP-based settings were left unchanged.

## NoScript

**NoScript 13.6.38 for Chrome reused Site Info consent after restart and tried noscript.net. Firefox 13.6.40 shares the consent code.** Both `ui/siteInfo.js` files check `siteInfoConsent` in sync storage and prompt if approval is absent. After approval the destination URL includes the domain. The [Firefox notice](https://addons.mozilla.org/en-US/firefox/addon/noscript/privacy/) says the query is not retained. No server retention test was performed. Both request broad site access. Only the reviewed Chrome manifest lists `debugger`. That permission alone does not indicate active debugging. [Publisher downloads](https://noscript.net/getit/). [Chrome listing](https://chromewebstore.google.com/detail/noscript/doojmbjmlfjjnbmnoijecmcbfeoakpjm) · [Firefox listing](https://addons.mozilla.org/en-US/firefox/addon/noscript/) · [Package evidence](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-comparison.json). In [two Chrome tests](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md), the first approved lookup and the next lookup in the same profile each attempted a connection. Dismissing the prompt in a separate profile produced no observed connection. The proxy rejected every observed connection. Firefox WebDriver did not allow navigation to this internal page. In a [separate restart test](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#restart-tests), opening Site Info again for the same synthetic domain triggered a connection attempt without a second prompt. This involved one local Chrome profile. Cross-device sync remains unverified.

[Chrome Safety Check observation](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/chrome-safety-check.json) · 27 December 2026. Chrome showed this store build as enabled without a visible review warning. The profile summary contained no per-extension verdict.

## Hunchly

**Hunchly 2.7.1 for Chrome requests page capture, cookies and native messaging. Active capture can preserve sensitive page content.** The [Chrome package](https://chromewebstore.google.com/detail/hunchly-20/amfnegileeghgikpggcebehdepknalbf) declares broad host access and its background script connects to a native application. This does not establish that cookies are exported. The [support guide](https://support.hunch.ly/article/39-7-does-hunchly-work-on-chromium) lists Chromium browsers and excludes Firefox. Review capture state and stored screenshots before sharing evidence. [Publisher](https://hunch.ly/) · [Package evidence](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-comparison.json).

[Chrome Safety Check observation](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/chrome-safety-check.json) · 27 December 2026. Chrome listed this copy as disabled and added by external software. Its enabled behavior was not tested. The profile summary contained no per-extension verdict.

## Zeeschuimer

**Zeeschuimer for Firefox supports local files and upload to a 4CAT server. Its interface lists ten recent uploads.** The [project instructions](https://github.com/digitalmethodsinitiative/zeeschuimer/blob/master/README.md) distinguish NDJSON or CSV exports from creating a dataset at the chosen 4CAT instance. Review access to both copies. Ten recent links are a display limit, not a deletion schedule. [Installation and exports](https://raw.githubusercontent.com/digitalmethodsinitiative/zeeschuimer/master/README.md).

## Wayback Machine

**Bookmark access enables auto-save in Chrome 3.4.9 and Firefox 3.2. Both Firefox signer chains validate with Mozilla’s replacement intermediate.** Both packages declare bookmarks as optional. In `scripts/background.js`, the permission-added handler enables `auto_bookmark_setting`. Check that switch after granting access. Automatic page saving has a separate default of false in `scripts/utils.js`. Existing settings can differ. A submitted URL may identify a private resource even when archiving fails. [Project source](https://github.com/internetarchive/wayback-machine-webextension). [Chrome listing](https://chromewebstore.google.com/detail/wayback-machine/fpnmgdkabkmnadcjpehmlllkndpkmiak) · [Firefox listing](https://addons.mozilla.org/en-US/firefox/addon/wayback-machine_new/) · [Package evidence](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-comparison.json).

[Chrome Safety Check observation](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/chrome-safety-check.json) · 27 December 2026. Chrome showed this store build as enabled without a visible review warning. The profile summary contained no per-extension verdict.

The [signature audit](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-signatures.json) verified Chrome’s store and extension proofs. The Firefox 3.2 intermediate expired on 4 April 2025. Both CMS and COSE chains passed with the validation clock set to 1 June 2024. [Firefox provides replacement intermediates](https://github.com/mozilla-firefox/firefox/blob/main/security/manager/ssl/AppTrustDomain.cpp#L93-L100) for path building. Both signing certificates validated on 27 December 2026 with Mozilla’s replacement. Firefox 162.0.2 also accepted this signed XPI twice through WebDriver without temporary installation. We did not trace the browser’s internal path selection.

## Internet Archive Wayback Machine

**In 2024 an Internet Archive breach exposed email addresses, screen names and password hashes.** This affected Internet Archive account records. It does not demonstrate disclosure of every archived page or every lookup. Review reused credentials separately. [Source and scope](https://haveibeenpwned.com/breach/internetarchive).

## ArchiveBox

**Authenticated captures and browser profile material can expose private account data.** ArchiveBox warns against sharing an archive directory containing private links or authenticated content. Keep the whole archive private until reviewed, including supporting files. [Source and scope](https://docs.archivebox.io/dev/Security-Overview.html).

## Perma cc

**Perma records are generally public by default to anyone with the link.** Check the record’s visibility and applicable organizational defaults. A link that is hard to guess does not enforce confidentiality. [Source and scope](https://perma.cc/docs/perma-link-creation).

## OpenWPM

**Configured measurements can write profile cookies to the crawl database.** The documented example explicitly collects cookie state. Review the enabled instruments and remove identifiers before distributing research datasets. [Source and scope](https://openwpm.readthedocs.io/en/latest/Configuration.html).

## AmIUnique

**AmIUnique uses a four-month cookie to link visits and a five-minute cookie to avoid repeat measurements.** The project describes anonymization and a research purpose. If cookies are accepted, visits can be associated over time to study changes in browser attributes. [Source and scope](https://amiunique.org/privacy-policy). Cookie expiry does not establish deletion of earlier research measurements.

## EFF Cover Your Tracks

**The fingerprint test collects browser attributes and a hashed IP value for research.** EFF describes anonymization and a commitment against re-identification. Running the test contributes measurements to a research service. [Source and scope](https://coveryourtracks.eff.org/privacy).

## Blacklight

**Blacklight can return cached results. The 24–48 hour interval comes from a 2024 publication.** A later query for the same site can receive prior results. Submit only public targets. A fresh scan option is separate from deletion. [Source and scope](https://themarkup.org/blacklight/2024/03/13/blacklight-updated-with-new-tracking-info-and-caching-options). The [current form](https://themarkup.org/blacklight) offers a forced scan but does not specify a current expiry time.

## Visualping

**Visualping keeps notification history for three months by default. Business monitors can use 12 months.** Review [retention per monitor](https://help.visualping.io/en/articles/4439297) before capturing confidential pages. [Pausing](https://help.visualping.io/en/articles/4441857) retains the monitor. Deleting it removes dashboard access and prevents recovery. Neither action establishes deletion of backups or alerts delivered to recipients. See the [plan overview](https://help.visualping.io/en/articles/14476033).

## Stillio

**A Stillio webpage link exposes all its screenshots. Optional Google Drive sync creates separate copies.** The vendor says the link cannot limit access to one screenshot. Review historical captures as well as the selected image before sharing. [Source and scope](https://support.stillio.com/article/30-share-urls-screenshots). [Account deletion](https://support.stillio.com/article/23-delete-your-account) covers Stillio URLs, screenshots and history. Review the [Google Drive folder](https://support.stillio.com/article/31-sync-to-google-drive) separately. The account procedure gives no assurance that downstream files are erased.

## SearchApi

**SearchApi logs full IP addresses for account access checks.** The privacy policy describes security logging. An account access log is distinct from a stored query. Verify request retention separately. [Source and scope](https://www.searchapi.io/legal/privacy).

## Google Search

**Account activity controls can retain searches and related location information.** Google describes Search Services History and Web & App Activity during a settings transition. Check the active account and its history controls separately from local browser history. [Source and scope](https://support.google.com/accounts/answer/6139018?hl=en).

## Bing

**Bing search history can include queries, dates and sites visited from results.** Check the service’s search history setting and previously saved entries. Clearing the browser alone does not establish that service-side history was removed. [Source and scope](https://support.microsoft.com/en-us/bing/turn-search-history-off-or-on).

## Brave Search

**Optional local results use your IP address to estimate location.** Brave states that it does not store or share the address or derived location for this feature. This is distinct from persistent location tracking. [Source and scope](https://search.brave.com/help/anonymous-local-results).

## Startpage

**Startpage forwards queries anonymously to partners such as Google and Bing.** The provider describes removing identifying context. A query can still contain names or private identifiers supplied by the user. Minimize sensitive terms. [Source and scope](https://support.startpage.com/hc/en-us/articles/4522435533844-What-is-the-relationship-between-Startpage-and-your-search-partners-like-Google-and-Microsoft-Bing).

## Opera

**Opera’s optional sync retains synchronized data until account deletion, according to its privacy statement.** Examples include bookmarks and Speed Dial entries. The policy separates these records from the installation ID. Review account deletion and the seven-day reversal window separately from clearing local history. [Source and scope](https://www.opera.com/legal/privacy).

## Firefox Focus

**Firefox Focus reports a daily usage ping with limited technical and interaction data.** Mozilla describes this as a daily user count. Review data collection settings on Android or iOS. The related Klar edition has different defaults. [Source and scope](https://www.mozilla.org/en-US/privacy/firefox-focus/).

## SessionBox

**SessionBox reports using Google Analytics for usage data and generating crash logs.** The publisher describes usage information as anonymous and says crash logs are filtered on-device. This is separate from encrypted profile synchronization. Check the client version before relying on the policy. [Source and scope](https://sessionbox.io/security).

## Browser lol

**The remote browser service processes client IP addresses, device attributes and session identifiers.** Browser.lol describes security and abuse prevention checks. A remote session changes what a destination sees. It does not hide the client connection from the hosting service. [Source and scope](https://browser.lol/en/legal/privacy?lang=en).

## Browsertrix Crawler

**Browsertrix profiles may contain session cookies. Check collection visibility separately before sharing captures.** The crawler guide distinguishes session state from login credentials. Restrict access to the stored profile and check personalized captures before publishing. [Source and scope](https://crawler.docs.browsertrix.com/user-guide/browser-profiles/). The [Browsertrix platform](https://docs.browsertrix.com/user-guide/presentation-sharing/) defaults collections to private. An unlisted link or public gallery can expand access. Review download controls separately. Sharing a collection does not imply sharing the crawler profile itself.

## lxml

**Historical local file disclosure risk in two XML parser defaults before lxml 6.1.0 (CVE-2026-41066).** The advisory covers iterparse and ETCompatXMLParser processing untrusted input. Update to a supported patched version and check any explicit parser settings. The scope does not extend to every HTML parse. [Source and scope](https://github.com/advisories/GHSA-vfmq-68hx-4jfw).

## Chrome DevTools Protocol

**Exposed remote debugging can compromise browser cookies. Chrome tightened defaults in version 136.** Google reports observed abuse. Limit debugging access to trusted operators and keep personal profiles separate from automation. The finding concerns Chrome’s debugging interface and does not imply that the protocol itself collects data. [Source and scope](https://developer.chrome.com/blog/remote-debugging-port).

## Mojeek

**Mojeek website logs include search terms for 90 days. API customers can choose zero query retention.** The [policy](https://www.mojeek.com/about/privacy/) lists request time, requested page and possible referrer. Browser details are logged separately. Aggregate statistics may retain terms searched at least 20 times. The API uses a different policy. Queries may be kept for fault diagnosis for up to 90 days unless the customer selects zero retention. Check the calling service’s own logs separately.

## Marginalia

**Marginalia documents retaining access logs containing IP addresses for up to 24 hours.** The project describes rate limiting and diagnostics. It may retain anonymized logs longer for debugging. This is a policy statement, not an independent test of deletion. [Source and scope](https://about.marginalia-search.com/article/privacy/).

## Huginn

**Self-hosted agents can persist event data according to their retention schedule.** Check the event retention setting for each agent and the instance backup policy. The linked model implements event expiry. This is a storage concern on the operator’s own installation. [Source and scope](https://github.com/huginn/huginn/blob/master/app/models/agent.rb).

## Ego Lite

**Connected agents can use accounts already signed in to ego(lite).** The vendor describes access to mail and internal dashboards through existing sessions. Review all active accounts before delegating. This capability does not demonstrate automatic bulk transfer. [Source and scope](https://lite.ego.app/).

## Tandem Browser

**The agent can share the browser’s active tabs, cookies and signed-in sessions.** The developer describes local execution and access to page contents. Use a dedicated work context and review model provider settings separately. [Source and scope](https://github.com/hydro13/tandem-browser).

## Page Deltas

**Page Deltas lists Cloudflare R2 for snapshots and xAI for classifying and summarizing changes.** The privacy notice covers monitored URLs, fetched content and changes. History retention depends on plan. Check the recipients of alerts and the content of changes before monitoring a page. [Source and scope](https://pagedeltas.com/privacy).

## N Eko

**Room participants can share control, and deployments can record session activity.** The project describes both shared and persistent use cases. Check the room membership and operator’s recording settings before opening personal accounts. [Source and scope](https://neko.m1k1o.net/).

## CloakBrowser Manager

**Profile cookies, local storage, cache and history persist across restarts.** The manager advertises optional authentication when hosted on a network. Restrict access to stored profiles and the management interface. No conclusion about engine telemetry follows. [Source and scope](https://cloakbrowser.dev/manager/).

## Donut Browser

**Donut stores profile cookies, logins and history on disk.** The vendor says app telemetry is absent. Local retention still matters on shared devices and in backups. Confirm the selected storage mode before handing over a machine. [Source and scope](https://donutbrowser.com/).

## JA4 Plus

**The JA4H component can support linking activity across requests on a site.** FoxIO describes this use specifically for HTTP fingerprints. Treat linkable measurements as sensitive. A fingerprint alone does not identify a particular person or establish that all JA4 implementations track users. [Source and scope](https://foxio.io/blog/ja4-network-fingerprinting).

## Lightpanda

**Lightpanda discloses open-source browser usage telemetry and crash reports.** The publisher excludes URLs, page contents, cookies and headers. It documents LIGHTPANDA_DISABLE_TELEMETRY=true to disable usage and crash reporting. [Source and scope](https://lightpanda.io/privacy-policy).

## ScrapeGraphAI

**The Python project discloses usage telemetry with an opt-out.** The maintainers document SCRAPEGRAPHAI_TELEMETRY_ENABLED=false. Assess model API inputs separately from usage metrics. This notice concerns the Python library. [Source and scope](https://github.com/scrapegraphai/scrapegraph-ai).

## Browser Harness

**The Browser Harness CLI documents opt-out anonymous telemetry.** The installation guide describes a telemetry disable command and a separate version check. The similarly named JavaScript repository needs its own evidence. [Source and scope](https://github.com/browser-use/browser-harness/blob/main/skills/browser-harness/references/install.md).

## SeleniumBase

**Test failures can save screenshots and logs in the local latest_logs directory.** Archiving can also keep earlier runs. Check CI report access and artifact expiry before using private accounts in tests. [Source and scope](https://seleniumbase.io/examples/example_logs/ReadMe/).

## Puppeteer

**Optional protocol debugging logs can include sensitive browser information.** The maintainers warn about verbose debugging output. Avoid publishing raw logs and review the CI console retention policy. [Source and scope](https://pptr.dev/guides/debugging).

## Yandex Search

**Potentially unsafe for sensitive searches. Yandex uses previous queries and result clicks for personalization. Keep confidential terms out of searches.** This editorial warning concerns the [personalization of search results](https://yandex.com/support/search/en/troubleshooting/searchsettings/personal). Disabling hints and clearing search history are separate actions. Check search settings separately from browser settings. The historical Android app findings do not transfer to this search service. [Source and scope](https://yandex.com/support/search/en/search-results/settings). The publisher describes a delay of a few minutes for clearing history. This does not establish deletion of backend logs or history in a separate app.

## Basilisk

**Location requests use the public IP address with IP-API.** Basilisk says it requests approximate coordinates without supplying local Wi-Fi details. Review site permissions and the geo.enabled preference before allowing location lookups. [Source and scope](https://www.basilisk-browser.org/privacy.html).

## Blisk

**Blisk documents automatic cloud upload after a video recording finishes.** Check the visible content and the cloud workspace before recording. The guide distinguishes videos from screenshots that users choose to save to cloud storage. [Source and scope](https://www.blisk.io/questions/getting-started-with-blisk-browser).

## Bromite

**Bromite removed Safe Browsing, so do not assume Google’s URL reputation checks are present.** The project describes this as a privacy choice. Review available phishing protections independently. This finding applies to Bromite, not every Chromium fork. [Source and scope](https://github.com/bromite/bromite/blob/master/README.md).

## Chrome for Testing

**Chrome for Testing has no automatic updates. Pinned builds can lack later security fixes.** Google publishes reproducible browser versions for testing. Keep real account data out of old test profiles and update pinned versions deliberately. [Source and scope](https://developer.chrome.com/docs/automation-and-testing/chrome-for-testing).

## Cromite

**The project warns against relying on its fingerprint protections for high-risk journalism.** The maintainers describe incomplete coverage and call out risks where freedom of expression is restricted. This is a limit on anonymity guarantees, not evidence of covert collection. [Source and scope](https://github.com/uazo/cromite/blob/master/README.md).

## Firefox Developer Edition

**Developer Edition sends diagnostic data by default. A submitted desktop crash report can also include the page URL.** Mozilla describes this as pre-release testing and troubleshooting. Review the data collection settings in the Developer Edition profile. The channel notice does not say that every visited URL is transmitted. [Source and scope](https://www.firefox.com/en-US/channel/desktop/). In the [desktop crash reporter](https://support.mozilla.org/en-US/kb/mozillacrashreporter), the address is included when its checkbox is selected. This optional field is separate from default channel diagnostics. Confirm the dialog in the installed build.

## Floorp

**Optional Mozilla Sync stores encrypted records remotely. On iOS, supported categories start enabled after sign-in.** Review the selected categories before signing in. Floorp describes end-to-end encryption and distinguishes Sync from desktop telemetry, which it says is disabled by default. [Source and scope](https://floorp.app/en/privacy).

## FREE Browser

**Manual backups can leave browser databases, bookmarks and preferences in Documents/browser_backup.** The Android project documents a separate backup and restore workflow. Include exported copies in device cleanup and check whether a document backup service also retains them. [Source and scope](https://github.com/woheller69/browser/blob/newmaster/README.md).

## Helium

**Optional crash reports can contain sensitive memory fragments. Helium says it keeps reports and metadata for up to 30 days.** The policy describes transient use of the client IP for rate limiting and says the crash service does not retain the address. This is voluntary reporting. [Source and scope](https://helium.computer/privacy). The publisher lists stack data, system details and crash annotations. Its separate 24-hour limit for certain service logs does not apply to crash dumps. No report was submitted for this review.

## iCab

**iCab for Mac can synchronize tabs, bookmarks and reading lists through iCloud.** The iCab 6.0 release notes describe compatibility with iCab Mobile, including shared filters and search engine settings. Check the selected iCloud account before enabling cross-device sync. [Source and scope](https://icab.de/news.html).

## Ladybird

**The Ladybird alpha announcement explicitly gives no security assurance for that build.** Keep confidential sessions separate from preview testing. This is a dated limitation of the alpha milestone. Recheck any later release against its own security statement. [Source and scope](https://ladybird.org/posts/alpha/).

## LibreWolf

**LibreWolf disables Google Safe Browsing by default.** The project documents this tradeoff and how to restore the protection. Evaluate phishing protection separately from tracking prevention. [Source and scope](https://librewolf.net/docs/faq/).

## Lynx

**Persistent cookies can be written to a file on exit and loaded on a later launch.** This requires a build with persistent cookie support and the runtime option enabled. Check COOKIE_SAVE_FILE and COOKIE_FILE, particularly on shared systems. [Source and scope](https://lynx.invisible-island.net/lynx_help/body.html).

## Min

**Default usage reports include an installation ID and feature-use frequency.** The project also lists installation time, OS, language and browser version. It excludes browsing history and passwords. Clear Send usage statistics in preferences to opt out. [Source and scope](https://github.com/minbrowser/min/blob/master/docs/statistics.md).

## Mullvad Browser

**Mullvad Browser alone does not mask the client IP address.** Browser fingerprint protections and network routing address different risks. A separate network service is required to change the source address seen by sites. [Source and scope](https://mullvad.net/en/browser/hard-facts).

## Orion

**Voluntary crash reports can send diagnostic data to Kagi.** Kagi says users control what is submitted and that ordinary usage telemetry is off by default. Check the report contents before sending. [Source and scope](https://browser.kagi.com/privacy.html).

## Pale Moon

**An allowed location lookup can disclose the client IP and generic browser data to IP-API.** The policy distinguishes this lookup from sending local network data. Review which websites have permission to request location. [Source and scope](https://www.palemoon.org/policies/privacy.shtml).

## Polypane

**Public Portal mode makes a local development preview reachable through a shareable URL.** Polypane distinguishes local-network and public portals. Verify the chosen mode and the page contents before distributing the link or QR code. [Source and scope](https://polypane.app/docs/portal/).

## qutebrowser

**Excluding URLs from completion leaves them in browsing history.** The completion.web_history.exclude setting hides suggestions. It does not erase recorded visits. Check the history itself when clearing sensitive entries. [Source and scope](https://qutebrowser.org/doc/help/settings.html).

## Safari Technology Preview

**Safari Technology Preview can access Safari favorites, bookmarks and Reading List through iCloud.** Apple describes cross-browser access to these items. A separate preview app does not guarantee separate cloud data. Check account synchronization before testing. [Source and scope](https://developer.apple.com/safari/technology-preview/).

## SeaMonkey

**SeaMonkey accepts diagnostic data when users choose to submit crash reports.** The project describes these voluntary submissions in its privacy policy. Check the reporting dialog for the installed build before sending diagnostics. [Source and scope](https://www.seamonkey-project.org/en/legal/privacy).

## SigmaOS

**Airis may include visible personal information in the page context sent to OpenAI.** SigmaOS distinguishes visible page text from browser-managed passwords and cookies. Removing an account identifier does not redact names inside the page itself. [Source and scope](https://docs.sigmaos.com/terms-conditions).

## ungoogled-chromium

**The project cannot guarantee authenticity for all community-submitted binaries.** The README distinguishes builds submitted by volunteers from specific platform packages. Check the chosen distributor and build provenance. This caution does not establish tampering. [Source and scope](https://github.com/ungoogled-software/ungoogled-chromium/blob/master/README.md).

## Waterfox

**New profiles use a split DNS service involving Fastly and Cloudflare by default.** Waterfox describes a Fastly relay seeing the client IP and encrypted query, while Cloudflare resolves the name and sees the relay address. Review DNS over HTTPS settings if policy restricts external resolvers. [Source and scope](https://www.waterfox.com/docs/policies/privacy/).

## Zen

**Zen may contact external services at startup for updates, connectivity and browser services.** The policy lists location and push services among possible connections while separately disclaiming telemetry and crash reports. A service connection alone does not show location sharing. [Source and scope](https://zen-browser.app/privacy-policy/).

## Firefox Multi-Account Containers

**Container names and site assignments can sync to other signed-in devices.** Mozilla distinguishes the extension’s sync features from native container isolation. Check account membership when container names identify sensitive projects. This finding does not establish cookie synchronization. [Source and scope](https://support.mozilla.org/en-US/kb/containers).

## Ghost Browser

**The same permanent Identity can carry its cookies across different Workspaces.** Ghost Browser documents separate behavior for temporary identities. Moving to another workspace is insufficient to separate signed-in accounts if the same permanent Identity remains selected. [Source and scope](https://support.ghostbrowser.com/article/320-identities).

## NetworkChuck Cloud Browser

**The operator retains site and dashboard logs separately from the disposable browser session.** The FAQ explicitly excludes in-session interactions from those central logs. Resetting the remote session does not delete the dashboard activity record. [Source and scope](https://browser.networkchuck.com/docs/latest/faq.html).

## Browser Harness JS

**The JavaScript bridge keeps a browser session alive across commands until stopped.** The project documents a persistent session and a shutdown command that drops session state. End the session between unrelated tasks. No telemetry conclusion is inherited from the other Browser Harness CLI. [Source and scope](https://github.com/browser-use/browser-harness-js/blob/main/SKILL.md).

## Browserbase MCP example

**The MCP server documents context persistence as enabled by default.** Check the selected Browserbase context and persistence flag before reusing it. The model provider and hosted context are separate data boundaries. [Source and scope](https://github.com/browserbase/mcp-server-browserbase/blob/main/README.md).

## CUAWright

**CUAWright writes run trajectories and screenshots to disk for inspection.** A new browser process may still leave a prior run’s files behind. Review workspace access and exclude private captures from shared build artifacts. [Source and scope](https://github.com/microsoft/CUAWright/blob/main/README.md).

## ExecuteAutomation Playwright MCP

**In stdio mode the server redirects logs to a file in the user’s home directory.** The documented path is ~/playwright-mcp-server.log. Check its contents and rotation policy before sharing the home directory or a support bundle. The project does not establish that every log contains page data. [Source and scope](https://github.com/executeautomation/mcp-playwright/blob/main/README.md).

## HyperAgent

**Optional visual mode adds screenshots and overlays to agent observations.** The README lists enableVisualMode as false by default and describes remote model options. Verify what is visible to the selected provider before enabling visual input. [Source and scope](https://github.com/hyperbrowserai/HyperAgent/blob/main/README.md).

## Mini-browser

**The screenshot command defaults to shot.png in the working directory. Recordings also produce files.** Use a private working directory and check which files accompany a shared script. The documented capture commands are operator initiated. [Source and scope](https://github.com/runablehq/mini-browser/blob/main/README.md).

## Noi

**Noi documents local retention of history, prompts and settings.** Include the device profile and backups in cleanup. Local history storage alone does not establish what a connected chat service retains. [Source and scope](https://github.com/lencx/Noi/blob/main/README.md).

## Playwright Computer Use

**The demo uploads converted conversation messages to Invariant when its API key is configured.** The example creates a separate tracing client and pushes a trace after the model run. Verify inherited environment settings before testing private pages. This is specific to the demo. [Source and scope](https://github.com/invariantlabs-ai/playwright-computer-use/blob/main/demo.py).

## Pydoll

**HAR recording can preserve requests and response data beyond a browser session.** When recording is enabled, check exported HTTP archives for private URLs and content before attaching them to reports. The library also supports in-memory processing. [Source and scope](https://pydoll.tech/docs/guides/network-recording/).

## ROM

**Repeated evaluations in one native RomRuntime share cookies, storage and global state.** The Node and Python bindings document this behavior within one live runtime. Separate unrelated jobs instead of assuming an evaluation starts a clean session. [Source and scope](https://github.com/Rxflex/rom/blob/main/README.md).

## Vibetest MCP

**The summarizer can send agent tasks and findings to Google Gemini.** The code builds a summary request when reports exist and a Google API key is configured. Testing a local site does not guarantee that the resulting findings stay local. [Source and scope](https://github.com/browser-use/vibetest-use/blob/main/vibetest/agents.py).

## Colly

**Enabling the disk cache can leave copies of GET responses in the configured directory.** The backend serializes eligible responses. A cache age controls reuse, not guaranteed deletion of every old file. Check directory contents before sharing a workspace. [Source and scope](https://github.com/gocolly/colly/blob/master/http_backend.go).

## Firecrawl Simple

**The Redis queue sets a 25-hour removal age for both completed and failed jobs.** The reviewed configuration sets 90,000 seconds. Actual removal depends on the queue and deployment. This is not a verified deadline for purging captured content or backups. [Source and scope](https://github.com/devflowinc/firecrawl-simple/blob/main/apps/api/src/services/queue-service.ts).

## Pipet

**An HTML pipe can pass the entire selected element to a downstream command.** Normal text extraction and piping differ. Attributes and nested markup can include details absent from visible text. Check the receiving process and its logging. [Source and scope](https://github.com/bjesus/pipet/blob/main/README.md).

## RSSHub

**RSSHub defaults to an in-memory cache with separate route and content expiration settings.** The reviewed configuration sets five minutes for routes and one hour for content. Operators can change these settings or use Redis or HTTP caching. Verify the deployed instance. [Source and scope](https://github.com/DIYgod/RSSHub/blob/master/lib/config.ts).

## ScrapeServ

**A successful response can bundle page data, headers and multiple screenshots.** The API documents a multipart response. Check every part before logging or forwarding it. This describes the response format and does not establish server retention. [Source and scope](https://github.com/goodreasonai/ScrapeServ/blob/main/README.md).

## WebMainBench

**The benchmark can save original samples alongside extraction outputs in a results dataset.** The documented dataset_with_results.jsonl file can duplicate the source corpus. Inspect it separately from summary metrics before publishing benchmark results. [Source and scope](https://github.com/opendatalab/WebMainBench/blob/main/README.md).

## Chromium

**Chromium builds from the project download page do not auto-update.** Check how security updates arrive before using a downloaded snapshot with private accounts. Distribution packages can have their own update mechanism. [Source and scope](https://www.chromium.org/getting-involved/download-chromium/).

## Epic Privacy Browser

**Activating Epic’s encrypted proxy routes browser traffic through Epic servers.** The vendor describes encryption between the browser and its servers. That adds an intermediary. The feature description does not establish what the proxy logs or how long it retains metadata. [Source and scope](https://epicbrowser.com/encrypted_proxy/).

## Falkon

**Saved passwords can be stored in plaintext. The reviewed upstream code selects that database when no backend is set.** The [database implementation](https://github.com/KDE/falkon/blob/master/src/lib/autofill/passwordbackends/databasepasswordbackend.cpp#L30-L33) explicitly labels it plaintext. An encrypted backend exists separately. Check the active password manager before saving credentials and protect profile backups. This source review does not establish the defaults of every packaged build or any remote transmission. [Source and scope](https://github.com/KDE/falkon/blob/master/src/lib/autofill/passwordmanager.cpp#L65-L84).

## GNOME Web Epiphany

**Search suggestions can send address-bar text to a search provider while you type.** The [upstream settings schema](https://github.com/GNOME/epiphany/blob/main/data/org.gnome.epiphany.gschema.xml#L30-L52) enables suggestions by default and defines provider URLs. The model builds a suggestion request from a query when supported. Verify the installed settings and chosen engine. [Source and scope](https://github.com/GNOME/epiphany/blob/main/src/ephy-suggestion-model.c#L690-L716).

## NetSurf

**The GTK front end saves cookies to a file and reloads them on startup.** The reviewed front end defines a Cookies file in the profile configuration area. Include it in cleanup on shared machines. Other NetSurf front ends require separate checks. [Source and scope](https://github.com/netsurf-browser/netsurf/blob/master/frontends/gtk/gui.c).

## Nyxt

**Nyxt’s history file can retain visited URLs and page titles.** The reviewed implementation serializes global history entries for a profile. Review profile storage and backups when URLs contain identifying information. This does not establish behavior in a private profile. [Source and scope](https://github.com/atlas-engineer/nyxt/blob/master/source/history.lisp).

## Camoucat

**Camoucat Pro named profiles restore cookies and storage at launch and sync them back on close.** The Python driver distinguishes this Pro workflow from a local persistent directory and manual state exports. Review authorized devices and profile access. The paid service’s draft privacy policy does not establish final retention terms. [Source and scope](https://github.com/CamouBrowser/camoucore/blob/main/python/camoucat/docs/README.md).

## Blood Browser

**In agent mode the selected model endpoint receives the prompt and tool results, potentially including private page content.** The project documents a no-model command mode and a local model example. Check the actual endpoint and attachments before running an agent. The scope is limited to model-assisted tasks. [Source and scope](https://github.com/context-dot-dev/blood-browser/blob/main/apps/web/content/docs/agent.mdx#what-the-model-sees).

## Puppeteer examples

**The crawlsite example logs page URLs and writes crawl.json. Screenshots are optional.** Check the output directory and console history before sharing test results. This is specific to crawlsite.js and does not imply that every Puppeteer script records a crawl. [Source and scope](https://github.com/puppeteer/examples/blob/master/crawlsite.js).

## Chrome Extension Source Viewer

**The web viewer can proxy download URLs. Chrome and Firefox 1.7.1 leave them unchanged in the reviewed helper.** In both packages, `get_equivalent_download_url` in `cws_pattern.js` returns its input. The [upstream source](https://github.com/Rob--W/crxviewer/blob/master/src/cws_pattern.js#L262-L287) has separate web and Opera branches. Avoid confidential URLs in the hosted viewer. Chrome declares optional broad web access. Firefox requests broad access and cookies at installation. This check covers one helper and does not rule out other network requests. [Chrome listing](https://chromewebstore.google.com/detail/chrome-extension-source-v/jifpbeccnghkjeaalbbjmodiffmgedin) · [Firefox listing](https://addons.mozilla.org/en-US/firefox/addon/crxviewer/) · [Package evidence](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-comparison.json).

[Chrome Safety Check observation](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/chrome-safety-check.json) · 27 December 2026. Chrome showed this store build as enabled without a visible review warning. The profile summary contained no per-extension verdict.

## ClearURLs

**ClearURLs 1.28.0 for Firefox tried rules2.clearurls.xyz after installation and restart. URL logging defaults to off.** The [default configuration](https://github.com/ClearURLs/Addon/blob/master/core_js/storage.js#L208-L226) has logging off. An original URL in the log can still contain identifiers removed from the clean copy. This is a local log in the [1.28.0 source tree](https://github.com/ClearURLs/Addon/blob/master/manifest.json). [Source and scope](https://github.com/ClearURLs/Addon/blob/master/core_js/tools.js#L237-L260). In the [Firefox package](https://addons.mozilla.org/api/v5/addons/addon/clearurls/versions/6742574/), `core_js/storage.js` sets logging off and both update endpoints to `rules2.clearurls.xyz`. `clearurls.js` requests a digest and fetches rules when it differs. The update check alone does not establish transmission of visited URLs. See [package identifiers and file hashes](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/firefox-evidence.json). [Two clean installations](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md) produced attempts during the first six seconds. The proxy rejected them before the service could return a digest. No rule download or browsing history transfer was observed. The [same profile](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-network.md#restart-tests) retried the rules host on the next launch after the first connection failed. This does not establish the update interval when requests succeed.

## LocalCDN

**LocalCDN 2.6.87 for Firefox leaves missing-resource blocking off. The Chrome listing reviewed describes an unofficial release.** The [Chrome listing](https://chromewebstore.google.com/detail/localcdn/njdfdhgcmkocbgbhcioffdbicglldapd) names Emanuel Bennici and version 2.6.79. We did not obtain that package. Do not assume its defaults, publisher or update schedule match Firefox. Review the missing-resource blocking setting. The [tutorial](https://www.localcdn.org/tutorial) describes compatibility problems when an unknown dependency is blocked. A fallback request is distinct from extension analytics. [Source and scope](https://www.localcdn.org/). The [Firefox archive](https://addons.mozilla.org/api/v5/addons/addon/localcdn-fork-of-decentraleyes/versions/6645689/) bundles resources. In `core/constants.js`, `BLOCK_MISSING` defaults to false. The missing-resource branch in `core/interceptor.js` can upgrade HTTP to HTTPS or allow a request through. Existing profiles can override this setting. See [package evidence](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/firefox-evidence.json).

## Resurrect Pages

**Resurrect Pages 10 for Firefox can include the target URL in a request to one of five archive services.** The [Firefox package](https://addons.mozilla.org/api/v5/addons/addon/resurrect-pages/versions/6597670/) offers the Internet Archive, archive.is, WebCite, Ghost Archive and Australian Web Archive. Two providers have additional list views. `background.js` selects a destination and `common.js` builds the URL. Inspect paths and query strings for private information before a lookup. The [package review](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/firefox-evidence.json) establishes menu choices only. Availability and retention at each destination remain unverified.

## CreepJS

**The fingerprint report displays a fingerprint ID and a similarity value that can link shared results.** The reviewed script renders these values on the results page. Redact them before publishing screenshots. Display alone does not establish server-side storage. [Source and scope](https://github.com/abrahamjuliot/creepjs/blob/master/docs/creep.js).

## Web Platform Tests

**Generated WPT reports can retain run metadata, test names and failure messages.** The formatter also records reference-test image hashes when supplied. Check diagnostic messages before publishing a report. Generating one does not imply automatic upload. [Source and scope](https://github.com/web-platform-tests/wpt/blob/master/tools/wptrunner/wptrunner/formatters/wptreport.py).

## Lunascape

**The iOS and iPadOS App Store disclosure lists location as potentially used for tracking across other companies’ apps and sites.** Lunascape Corporation also lists usage and diagnostic data under analytics. Apple identifies this as an unverified developer declaration. The same listing’s promotional text disclaims tracking. The label warrants caution until the publisher reconciles these statements. Review system tracking and location permissions. The notice does not establish collection in any specific session or on desktop. [Source and scope](https://apps.apple.com/us/app/lunascape-browser/id380065805).

## Tsurugi Linux

**The documented LAB live session lacks password protection for its default user.** Do not leave sensitive research open on a shared or unattended machine. Verify the live image and local access controls. Installed systems and other distributions require separate review. [Source and scope](https://tsurugi-linux.org/documentation_tsurugi_linux_1.php).

## JA3

**TLS handshakes can expose a recognizable client pattern even when the application payload is encrypted.** Salesforce shows how the same client software can yield a repeatable fingerprint across connections. A match does not identify an individual or establish surveillance by the JA3 project. [Source and scope](https://github.com/salesforce/ja3/blob/master/README.md).

## Browserling

**Users can save and share browser screenshots separately from the disposable session.** Browserling’s [feature announcement](https://www.browserling.com/blog/785-basic-screenshots) describes saving captures to an account. Review saved images and recipients separately from session cleanup. The 2015 post does not establish current retention periods. [Source and scope](https://www.browserling.com/).

## Nook Browser

**Nook’s development branch reports viewed segment IDs to SponsorBlock when enabled outside private pages.** The [page handler](https://github.com/nook-browser/Nook/blob/develop/Packages/NookWeb/Sources/NookWeb/PageSession%2BScripts.swift#L392-L395) passes a segment identifier, not a user ID. Separately, the [suggestion code](https://github.com/nook-browser/Nook/blob/develop/Packages/NookWeb/Sources/NookWeb/SearchManager.swift#L322-L334) can send query text to Google only when web suggestions are requested, Google is selected and the window is not private. Verify the shipped release before applying these findings to an installation. [Source and scope](https://github.com/nook-browser/Nook/blob/develop/Packages/NookTweaks/Sources/NookTweaks/SponsorBlockManager.swift#L200-L213).

## PrivacyTests

**The local Mac test runner may require Full Disk Access for Terminal. Reading published results requires no such permission.** The setup guide describes this as a possible requirement for local tests. Use an isolated test environment and review granted permissions afterward. The scripts write JSON results and document publishing as a separate operation. This does not show that the website can access visitors’ files. [Source and scope](https://github.com/privacytests/privacytests/blob/master/scripts/README.md).

## PeekVoya

**Lookups send a Facebook username or ID to a third party. When logging is enabled, the lookup can be linked to a visitor ID and IP address.** The policy dated 11 December 2026 describes a random visitor ID saved when browser storage is available and sent at session start. The [methodology](https://peekvoya.com/methodology) confirms that requesting comments sends the public post URL. The [terms](https://peekvoya.com/terms) describe reliance on external sources. A Facebook login is not required.

The browser profile can show up to 30 recent searches. Selecting a saved item repeats the lookup. Clearing site data resets the local list and visitor ID. It does not demonstrate deletion of provider logs or cached responses. No personal profile was queried for this review. The policy does not establish whether logging is active or how long lookup records persist. [Source and scope](https://peekvoya.com/privacy).

## GNU IceCat

**Fedora 44’s IceCat recipe allows unsigned add-ons in application and system scopes. Its packaged preferences disable extension update checks.** **Scope.** We inspected the x86_64 RPM for [Fedora 44](https://packages.fedoraproject.org/pkgs/icecat/icecat/fedora-44-updates.html) build `153.9.0-2.rh1.fc44`. The recipe’s exception concerns bundled and system add-ons. It does not establish that arbitrary user-installed extensions bypass checks. Review the provenance of installed extensions and follow Fedora package updates.

**What the package contains.** The [build configuration](https://src.fedoraproject.org/rpms/icecat/raw/29c94f8a12e6d9375c062142bb16f437f569e14b/f/icecat-mozconfig-common) disables the built-in browser updater. The packaged browser preferences set `extensions.update.enabled` and `extensions.blocklist.enabled` to false. The same file sets telemetry and health-report uploads to false, clears the telemetry server and disables search suggestions. Those entries describe configuration. They neither prove that every setting takes effect at runtime nor rule out independent extension requests.

**Evidence.** The [package record](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/package-evidence.json) identifies the RPM and the exact preference file by SHA-256. The build links use the Fedora f44 commit reviewed on 27 December 2026. No application code was run. [Source and scope](https://src.fedoraproject.org/rpms/icecat/raw/29c94f8a12e6d9375c062142bb16f437f569e14b/f/icecat.spec).

## SRWare Iron

**The Linux package lists an external HTTP homepage. Automatic loading was not established.** Check the Home button destination before using a sensitive profile. In the [reviewed Debian package](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/package-evidence.json) for amd64 (`iron64` version `159.0.8350-0`), `master_preferences` lists `http://iron-start.com` and enables the Home button. Both `session.startup_urls` and `first_run_tabs` are empty.

[Chromium’s documentation](https://www.chromium.org/administrators/configuring-other-preferences/) describes a template for new profiles. Iron may handle this file differently. The template alone cannot establish whether Iron contacts the host, upgrades the request to HTTPS or sends any telemetry. This observation covers only the Linux download reviewed on 27 December 2026. [Source and scope](https://www.srware.net/iron/).

## Screening criteria

Prioritize evidence of covert identity linkage, durable hardware identifiers, ignored consent, exposure of personal data or a compromised distribution channel. Distinguish the host, extension, publisher and product edition. For browser add-ons verify the exact store ID, maintainer, permission changes and update channel using [Mozilla’s extension review advice](https://support.mozilla.org/en-US/kb/tips-assessing-safety-extension). Broad permissions, cloud storage and country of origin alone cannot establish misconduct.

For capture tools such as Hunchly and Zeeschuimer, first check what the operator chooses to capture and retain. For userscript managers, review installed scripts separately. For hosted tools, document the destination and retention of uploaded content. This targeted literature review does not cover every catalog entry or its dependencies.

## Extension revocation checks

On 27 December 2026, the nine Firefox versions in the [audit snapshot](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/extension-status.json) had no matches in Mozilla’s hard or soft blocklists or their incremental updates. The inspected certificates did not match OneCRL. No OCSP or CRL distribution endpoints were present in the packaged chains. Google still served the six reviewed CRX files byte for byte. In a separate signed-out Chrome 159 profile, [Safety Check](https://developer.chrome.com/blog/extension-safety-hub) displayed no current recommendations. No review warning was visible for the [six matching IDs and versions](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/chrome-safety-check.json). Five were enabled from the store. Hunchly was disabled and marked as added by external software. Chrome showed no per-item pass verdict or scan completion time. See [scope and sources](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/README.md#extension-revocation-and-blocking) before interpreting these results.

## Yandex Browser Lite

The 2025 Android finding for the standard browser cannot be attributed to Lite without package-specific evidence.

[Source 1](https://yandex.ru/support/browser-mobile-lite/ru/) · [Source 2](https://nic.yandex.com/contact/)

## Aurora Browser

Check the OS release and browser package separately. This entry covers the Aurora OS application, not Firefox Aurora.

[Source 1](https://auroraos.ru/applications/aurora_browser) · [Source 2](https://developer.auroraos.ru/release_notes/browser_2.2.0) · [Source 3](https://auroraos.ru/about)

## Loona Browser

The shutdown date needs independent confirmation. This product is unrelated to Lunascape.

[Source 1](https://loonabrowser.ru/) · [Source 2](https://texterra.ru/blog/luna-brauzer-gde-skachat.html) · [Source 3](https://www.loonabrowser.ru/legal/agreement)

## Orbitum

The project profile lists Saint Petersburg. Current distribution and maintenance remain unverified.

[Source 1](https://www.orbitum.com/ru/about/) · [Source 2](https://www.orbitum.com/ru/rf/) · [Source 3](https://spark.ru/startup/orbitum)

## Rambler Nichrome

The historical review covers Chromium 30 on Windows. It gives no current support guarantee.

[Source 1](https://www.cnews.ru/news/line/rambler_vypustil_svoj_brauzer_na_osnove) · [Source 2](https://3dnews.ru/966085/svoyo-rodnoe-sravnitelniy-obzor-chetiryoh-rossiyskih-brauzerov)

## Sputnik Browser

A 2024 report describes a warning from the Russian incident coordination center concerning the former update domain. Do not use the old updater.

[Source 1](https://www.company.rt.ru/press/news/d434438/) · [Source 2](https://www.cnews.ru/news/top/2024-08-02_fsb_rekomendovala_prekratit)

## Amigo

The publisher announced the end of development in 2018. Treat historical installation reports separately from other Mail.ru products.

[Source 1](https://hi-tech.mail.ru/news/38926-amigo-vse/) · [Source 2](https://www.vedomosti.ru/technology/articles/2012/09/28/brauzer_s_vidom_na_socialnuyu_set) · [Source 3](https://www.dp.ru/api/amp/a/2019/02/05/Mail_ru_Group_zapustila) · [Source 4](https://udger.com/resources/ua-list/browser-detail?browser=Amigo)

## Atom Browser

The registry record identifies the publisher. A secondary source reports support ended in 2024. The exact date needs primary confirmation.

[Source 1](https://www.vedomosti.ru/technology/articles/2023/03/28/968363-brauzer-atom-ot-vk-vklyuchen-v-reestr-otechestvennogo-po) · [Source 2](https://vc.ru/services/57559-mailru-group-vypustila-bezopasnyi-brauzer-atom-za-naidennuyu-v-nem-uyazvimost-obeshayut-1-mln-rublei) · [Source 3](https://platforms.su/platform/18508/news)

## URAN

The uCoz support notice covers URAN. It does not apply to the website builder.

[Source 1](https://forum.ucoz.ru/forum/41-67178-5) · [Source 2](https://www.softportal.com/software-42198-uran-browser.html) · [Source 3](https://www.ucoz.ru/details)

## Chromium-Gost

The Russia flag identifies the address of a documented contributor, CryptoPro. It does not establish sole ownership, a single country of development or a technical compromise.

[Source 1](https://github.com/deemru/chromium-gost) · [Source 2](https://cryptopro.ru/products/chromium-GOST) · [Source 3](https://cryptopro.ru/contacts)

## Yandex Station Duo Max

Reviewed 29 December 2026. [Yandex LLC](https://nic.yandex.com/contact/) lists its headquarters in Russia. The [Duo Max guide](https://alice.yandex.ru/support/ru/station/browser-duo-max) describes local search history on the browser home page, deletion controls and no synchronization of queries with search history on other devices. This does not establish what a search provider retains. Consider who can access the display before entering sensitive queries.

The jurisdiction warning is an editorial precaution. The Android tracking report for Yandex Browser does not establish tracking on this display.
