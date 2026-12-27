# Privacy and supply chain advisories

Reviewed 27 December 2026. These are editorial recommendations based on published evidence. No current binaries were tested. A missing notice means no finding is recorded here. It conveys no assurance of safety.

[Review all 200 entries and remaining questions](privacy-review.md)

## How to read a notice

A vendor disclosure documents a feature or data flow. A measured finding concerns a particular build. A historical incident may already be fixed. Only the explicitly labeled editorial recommendation expresses a suitability judgment. No notice alone is a malware verdict. Follow the source for scope before changing protections.

## Yandex Browser

**Unsafe for sensitive research.** Our precaution reflects concerns about spyware-like tracking. We have no evidence here establishing that current releases are spyware.

- In [2020 desktop measurements](https://www.scss.tcd.ie/Doug.Leith/pubs/browser_privacy.pdf), Douglas Leith reported that Yandex Browser sent a hashed hardware identifier to backend servers.
- In 2025, the [Local Mess researchers](https://localmess.github.io/) identified the native Android app `com.yandex.browser` version **25.4.1.100** among apps involved in connecting web activity to app identifiers through Yandex Metrica. The researchers subsequently reported that **Yandex stopped the practice**. This finding concerns an installed Android app. It does not establish the same behavior in every desktop release or in Yandex Search.

For confidential sources, choose an independently reviewed environment until the relevant edition has a current assessment. The risk judgment is ours. The cited researchers reported observations about specific versions.

## Microsoft Edge

[Leith’s 2020 measurements](https://www.scss.tcd.ie/Doug.Leith/pubs/browser_privacy.pdf) found that the tested Edge installation transmitted a hardware UUID to Microsoft. A device identifier can persist beyond a browser reinstall. The same study discusses long-lived identifiers in Chrome and Firefox. Their presence alone cannot establish covert cross-app surveillance. Reassess the current platform, policy and diagnostic settings before generalizing.

## UC Browser

[Citizen Lab in 2016](https://citizenlab.ca/research/a-tough-nut-to-crack-look-privacy-and-security-issues-with-uc-browser/) documented weak protection of identifying data in Windows and Android versions. Alibaba reported fixes. Follow-up testing showed substantial improvements and some remaining concerns in the Android builds examined. This was a data protection issue. Intent cannot be inferred from weak transport protection.

## Maxthon

[Exatel in 2016](https://exatel.pl/app/uploads/2016/07/exatel-report-maxthon-EN.pdf) reported that diagnostic uploads continued after opting out of the user experience program. [Maxthon disputed the scope](https://news.softpedia.com/news/maxthon-browser-collects-sensitive-data-even-if-users-opt-out-506327.shtml) of the information sent after opting out. The report warrants checking consent and telemetry on the exact release in use.

## AdsPower

[MetaMask’s January 2025 security report](https://metamask.com/en-GB/news/metamask-security-report-january-2025) describes malicious substitutions of wallet extensions in the AdsPower distribution channel. This was a third-party supply chain compromise. It provides no basis for labeling the profile manager itself spyware.

## Apple Safari

**Search suggestions on Mac can disclose text to the search provider before you submit it.** Check the search engine suggestions setting before typing case names. This path is separate from Apple’s own Safari Suggestions. [Source and scope](https://support.apple.com/guide/safari/customize-searching-ibrwe75c2a3c/mac).

## Google Chrome

**Enhanced Safe Browsing sends visited URLs and samples of page content to Google.** This additional inspection is a protection feature. Check the protection level and organizational requirements before opening sensitive URLs. Standard protection has different reporting rules. [Source and scope](https://support.google.com/chrome/answer/13844634?hl=en).

## Mozilla Firefox

**Firefox telemetry can send device details and feature interactions to Mozilla.** Review technical and interaction data controls under Privacy & Security. Examples include load times and tab feature use. This evidence does not establish transmission of a full browsing history. [Source and scope](https://support.mozilla.org/en-US/kb/technical-and-interaction-data).

## Brave

**Historical DNS leak when opening onion links in a regular window. Fixed in 1.20.110.** The 2021 release notes tie the fix to a specific window type. DNS requests can disclose the requested hostname. This finding does not concern the standalone Tor Browser. [Source and scope](https://community.brave.app/t/release-channel-1-20-110/209974).

## DuckDuckGo

**Historical tracker-blocking gap. DuckDuckGo expanded coverage to Microsoft tracking scripts in 2022.** The change concerns third-party script loading. It does not establish sale of search histories or a current general exemption for Microsoft. [Source and scope](https://usc.spreadprivacy.com/more-privacy-and-transparency/).

## Vivaldi

**Vivaldi’s privacy policy describes a daily check-in with an installation profile ID.** The publisher lists browser version, CPU architecture and screen resolution for user counting. A persistent installation ID can link check-ins. The policy alone does not show the content of current network traffic. [Source and scope](https://vivaldi.com/privacy/browser/).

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

**Historical AI assistant disclosure risk. Brave reported an apparent fix on 13 August 2025.** Brave, a browser competitor, demonstrated that untrusted page content could influence the assistant across sites. Its follow-up concerns that specific demonstration. No evidence of widespread collection follows from the test. [Source and scope](https://brave.com/blog/comet-prompt-injection/).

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

**BrowserQL Session Replay can capture keyboard activity, console logs and page changes.** This concerns sessions where replay is enabled. Verify masking and recording access before testing forms containing personal information. [Source and scope](https://docs.browserless.io/browserql/session-management/session-replay).

## Hyperbrowser

**Recorded sessions can include DOM changes, interactions or video.** The two recording formats expose different information. Review both before sharing bug reports and verify deletion for hosted copies. [Source and scope](https://www.hyperbrowser.ai/docs/sessions/recordings).

## TestMu AI

**TestMu AI documents video recording as enabled by default for Selenium tests.** This scope is limited to the documented Selenium capabilities. Review recording controls and access to artifacts before testing personal accounts. [Source and scope](https://www.testmuai.com/support/docs/selenium-automation-capabilities/).

## GoLogin

**Profile sync can upload cookies, local storage and extensions to GoLogin’s cloud.** Review devices, account access and sharing before opening sensitive sites. A synced profile can include active account state. [Source and scope](https://support.gologin.com/en/articles/14404855-profile-synchronization).

## Multilogin

**Cloud profiles can make cookies and session data available across authorized devices.** The vendor distinguishes local and cloud storage. Check the selected profile mode and who can open shared profiles. [Source and scope](https://multilogin.com/academy/multilogin-cloud-and-local-storage/).

## Kameleo

**Cloud profiles reside on Kameleo servers. Local workspaces and exported profiles leave separate copies.** Check the storage mode for each profile. Include exports in retention and device disposal procedures. [Source and scope](https://help.kameleo.io/article/77-what-traces-does-kameleo-leave-is-the-data-online-or-offline).

## Dolphin Anty

**Cloud synchronization stores browser profile data on Dolphin servers.** The vendor documents a dependency between sharing and sync settings. Review team access before changing synchronization. [Source and scope](https://docs.dolphin-anty.com/en/working-with-profiles/profile-cloud-sync).

## Incogniton

**Profile data and settings can synchronize through encrypted cloud storage.** The vendor describes encryption and multi-device access. Verify which team members and devices may open a profile. Encryption does not limit authorized sharing. [Source and scope](https://docs.incogniton.com/welcome/introduction-to-incogniton).

## Octo Browser

**Mobile cloud profiles synchronize across devices when stopped.** The mobile settings guide distinguishes storage modes. Closing a session can trigger synchronization. Check storage selection before use. [Source and scope](https://docs.octobrowser.net/en/mobile/profiles/profiles-settings/).

## MoreLogin

**Cookie synchronization can save generated cookies when a profile closes.** Check the synchronization settings before using shared profiles. Retained cookies may outlive the task that created them. [Source and scope](https://support.morelogin.com/en/articles/10198603-setting-center).

## AliasMode

**Cloud mode synchronizes encrypted profiles and keeps deleted profiles in trash for 30 days.** The policy describes a local working cache and workspace membership. Local mode is distinct. Check device access and the trash retention window when removing a profile. [Source and scope](https://aliasmode.com/privacy/).

## OpenTabs

**OpenTabs discloses opt-out anonymous telemetry and a local audit log.** Local execution and usage reporting are separate. Check telemetry preferences and restrict access to logs. The project describes telemetry as anonymous. [Source and scope](https://github.com/opentabs-dev/opentabs).

## The Hound

**The publisher describes an integrated proxy routing traffic through servers in Hungary.** The proxy is an additional trust boundary. Confirm the operator, visible metadata, logging period and configuration before sensitive work. Location alone provides no evidence of misconduct. [Source and scope](https://truth-hounds.org/the-hound/).

## DNSlytics

**A lookup may send the current hostname to DNSlytics and add new names to its database.** The Firefox policy describes retaining hostnames without personal attribution. Internal project names can still be sensitive. It describes hostnames rather than full URL paths. [Source and scope](https://addons.mozilla.org/en-US/firefox/addon/ip-address-and-domain-info/privacy/).

## Tampermonkey

**The Firefox extension policy describes usage statistics and automatic error reports.** The policy lists browser and OS details and script installation information for blocklist updates. Review Anonymous statistics and Script Blacklist Source. Individual userscripts require their own review. [Source and scope](https://addons.mozilla.org/en-US/firefox/addon/tampermonkey/privacy/).

## Chameleon

**The optional time zone IP check contacts ipapi.co.** That request exposes the network address to a separate service. The Firefox developer states that the extension itself does not collect data. The warning concerns only the optional lookup. [Source and scope](https://addons.mozilla.org/en-US/firefox/addon/chameleon-ext/privacy/).

## NoScript

**Using Site Info sends the selected domain to NoScript after a one-time prompt.** The Firefox privacy policy says the query is used only to return the information page and is not retained. Avoid disclosing confidential hostnames. Normal script blocking is outside this finding. [Source and scope](https://addons.mozilla.org/en-US/firefox/addon/noscript/privacy/).

## Hunchly

**Active capture records visited pages, URLs, timestamps and full-page images.** Private material elsewhere on the page can appear in evidence. Review capture state and exports before switching to unrelated browsing. [Source and scope](https://hunch.ly/).

## Zeeschuimer

**Active collection can retain social platform items and export them to a 4CAT instance.** The README distinguishes local collection from export. Review unrelated personal data before transferring a dataset and scope recipient access. [Source and scope](https://github.com/digitalmethodsinitiative/zeeschuimer/blob/master/README.md).

## Wayback Machine

**Optional automatic saving can submit visited pages or bookmarks to the Internet Archive.** Check both Auto Save Page and Auto Save Bookmarks before browsing private material. A URL can disclose sensitive identifiers even if the page cannot be archived. [Source and scope](https://github.com/internetarchive/wayback-machine-webextension).

## Internet Archive Wayback Machine

**In 2024 an Internet Archive breach exposed email addresses, screen names and password hashes.** This affected Internet Archive account records. It does not demonstrate disclosure of every archived page or every lookup. Review reused credentials separately. [Source and scope](https://haveibeenpwned.com/breach/internetarchive).

## ArchiveBox

**Authenticated captures and browser profile material can expose private account data.** ArchiveBox warns against sharing an archive directory containing private links or authenticated content. Keep the whole archive private until reviewed, including supporting files. [Source and scope](https://docs.archivebox.io/dev/Security-Overview.html).

## Perma cc

**Perma records are generally public by default to anyone with the link.** Check the record’s visibility and applicable organizational defaults. A link that is hard to guess does not enforce confidentiality. [Source and scope](https://perma.cc/docs/perma-link-creation).

## OpenWPM

**Configured measurements can write profile cookies to the crawl database.** The documented example explicitly collects cookie state. Review the enabled instruments and remove identifiers before distributing research datasets. [Source and scope](https://openwpm.readthedocs.io/en/latest/Configuration.html).

## AmIUnique

**The fingerprint study uses a four-month cookie to link repeat measurements.** The project describes anonymization and a research purpose. If cookies are accepted, visits can be associated over time to study changes in browser attributes. [Source and scope](https://amiunique.org/privacy-policy).

## EFF Cover Your Tracks

**The fingerprint test collects browser attributes and a hashed IP value for research.** EFF describes anonymization and a commitment against re-identification. Running the test contributes measurements to a research service. [Source and scope](https://coveryourtracks.eff.org/privacy).

## Blacklight

**The Markup documented a 24–48 hour scan result cache in 2024.** A later query for the same site can receive prior results. Submit only public targets. A fresh scan option is separate from deletion. [Source and scope](https://themarkup.org/blacklight/2024/03/13/blacklight-updated-with-new-tracking-info-and-caching-options).

## Visualping

**Change history can persist for months. Visualping documents one year for Business accounts.** The plan guide describes three months by default and longer retention on request. Review account history and notification recipients for confidential pages. [Source and scope](https://help.visualping.io/en/articles/14476033).

## Stillio

**Sharing a webpage link grants access to all its screenshots, even when a specific one is selected.** The vendor says the link cannot limit access to one screenshot. Review historical captures as well as the selected image before sharing. [Source and scope](https://support.stillio.com/article/30-share-urls-screenshots).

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

**Authenticated Browsertrix profiles can contain temporary session cookies.** The crawler guide distinguishes session state from login credentials. Restrict access to the stored profile and check personalized captures before publishing. [Source and scope](https://crawler.docs.browsertrix.com/user-guide/browser-profiles/).

## lxml

**Historical local file disclosure risk in two XML parser defaults before lxml 6.1.0 (CVE-2026-41066).** The advisory covers iterparse and ETCompatXMLParser processing untrusted input. Update to a supported patched version and check any explicit parser settings. The scope does not extend to every HTML parse. [Source and scope](https://github.com/advisories/GHSA-vfmq-68hx-4jfw).

## Chrome DevTools Protocol

**Exposed remote debugging can compromise browser cookies. Chrome tightened defaults in version 136.** Google reports observed abuse. Limit debugging access to trusted operators and keep personal profiles separate from automation. The finding concerns Chrome’s debugging interface and does not imply that the protocol itself collects data. [Source and scope](https://developer.chrome.com/blog/remote-debugging-port).

## Mojeek

**Mojeek logs request times, requested pages and potentially referrers.** The policy describes deletion of standard logs after 90 days, separate browser information logs and distinct rules for aggregated search terms. Review its stated exceptions before assuming complete non-retention. [Source and scope](https://www.mojeek.com/about/privacy/).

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

**Search personalization can use previous searches and clicks on results.** The service provides history-based suggestions and personalized results. Check search settings separately from browser settings. The historical Android app findings do not transfer to this search service. [Source and scope](https://yandex.com/support/search/en/search-results/settings).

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

**Developer Edition sends data to Mozilla and sometimes partners by default.** Mozilla describes this as pre-release testing and troubleshooting. Review the data collection settings in the Developer Edition profile. The channel notice does not say that every visited URL is transmitted. [Source and scope](https://www.firefox.com/en-US/channel/desktop/).

## Floorp

**Optional Mozilla Sync stores encrypted records remotely. On iOS, supported categories start enabled after sign-in.** Review the selected categories before signing in. Floorp describes end-to-end encryption and distinguishes Sync from desktop telemetry, which it says is disabled by default. [Source and scope](https://floorp.app/en/privacy).

## FREE Browser

**Manual backups can leave browser databases, bookmarks and preferences in Documents/browser_backup.** The Android project documents a separate backup and restore workflow. Include exported copies in device cleanup and check whether a document backup service also retains them. [Source and scope](https://github.com/woheller69/browser/blob/newmaster/README.md).

## Helium

**With explicit consent, Helium may send crash reports to a company-hosted service.** The policy describes transient use of the client IP for rate limiting and says the crash service does not retain the address. This is voluntary reporting. [Source and scope](https://helium.computer/privacy).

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

## Screening criteria

Prioritize evidence of covert identity linkage, durable hardware identifiers, ignored consent, exposure of personal data or a compromised distribution channel. Distinguish the host, extension, publisher and product edition. For browser add-ons verify the exact store ID, maintainer, permission changes and update channel using [Mozilla’s extension review advice](https://support.mozilla.org/en-US/kb/tips-assessing-safety-extension). Broad permissions, cloud storage and country of origin alone cannot establish misconduct.

For capture tools such as Hunchly and Zeeschuimer, first check what the operator chooses to capture and retain. For userscript managers, review installed scripts separately. For hosted tools, document the destination and retention of uploaded content. This targeted literature review does not cover every catalog entry or its dependencies.
