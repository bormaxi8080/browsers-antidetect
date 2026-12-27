# Extension network observations

27 December 2026 · macOS arm64 · [Package hashes and signature results](extension-signatures.json)

## Test boundary

We ran one extension per fresh profile without accounts, imported settings or prior browsing history. A loopback HTTP proxy rejected external requests with HTTP 403. It recorded destination hosts from HTTP and CONNECT requests. No TLS interception took place. A listed host is an attempted connection. The test does not show that the service received a request, what an encrypted payload would contain, or how the service would retain it.

We observed six seconds after Firefox installation or Chrome test context creation. Counts below are independent clean profiles. Hosts also seen in a same-browser blank control are excluded. A dash means no additional host observed in that short window. This method can miss earlier requests, direct connections outside the proxy, delayed retries and behavior that depends on successful responses.

* Firefox 162.0.2 ran headless with Selenium 4.55 and geckodriver 0.37.1. Install the original XPI through WebDriver with temporary installation disabled. Set HTTP and HTTPS to the loopback proxy and disable DNS over HTTPS and add-on updates. Two control runs showed archive.mozilla.org, content-signature-2.cdn.mozilla.net, firefox-settings-attachments.cdn.mozilla.net and firefox.settings.services.mozilla.com.
* Chrome for Testing 160.0.8195.19 ran headless via Playwright with a fresh persistent context. Load only the extracted contents of the verified CRX. The unpacked extension ID differs from the store ID. Two control runs showed no hosts during the observation window. This is not a Chrome Web Store installation test.
* Hunchly was excluded from runtime testing because it can initiate native messaging. Its signature check covers the CRX only. No native client was tested.

## First-run observations

| Extension | Chrome runs | Chrome additional hosts | Firefox runs | Firefox additional hosts |
| --- | ---: | --- | ---: | --- |
| Extension source viewer | 1 | — | 1 | — |
| Wayback Machine | 1 | — | 2 | — |
| DNSlytics | 2 | — | 1 | — |
| NoScript | 3 | — | 2 | — |
| Tampermonkey | 2 | www.tampermonkey.net | 2 | www.tampermonkey.net |
| ClearURLs | 0 | Unavailable | 2 | rules2.clearurls.xyz |
| Chameleon | 0 | Untested | 2 | sereneblue.github.io |
| LocalCDN | 0 | Unavailable | 1 | — |
| Resurrect Pages | 0 | Untested | 1 | — |

Repeat runs showed tab navigation for Tampermonkey on both browsers and Chameleon on Firefox. A first-run page alone cannot establish analytics collection. The ClearURLs host matches the packaged rule update configuration. Blocking the first connection prevents a test of subsequent download behavior.

## User actions in Chrome for Testing

* NoScript 13.6.38. Open the packaged Site Info page for sample.invalid. In two separate profiles, accept the prompt and repeat the same lookup in the same profile. Both attempts in each profile reached the proxy for noscript.net. Only the first lookup prompted. In a third profile dismiss the prompt. No such host appeared during the three-second observation. This does not test cross-device consent sync.
* DNSlytics 4.0.6.7. Open the packaged popup as a tab with no public target. In two profiles no destination appeared during the initial 1.5 seconds. Select My IP and observe for 2.5 seconds. Both runs attempted addon.dnslytics.uk. This does not exercise the separate active-tab hostname lookup.

Firefox WebDriver refused navigation to NoScript’s internal page. The corresponding Firefox action remains unverified. No real hostname, account or bookmark was submitted.

## Restart tests

On 27 December 2026 we used the same browser versions and rejecting proxy described above. Each build had its own new profile. We closed the browser normally, reopened the same profile and repeated the procedure. Each session included at least 30 seconds of idle observation, then six seconds after navigating to a static local page at `http://sample.invalid/audit?utm_source=fixture&keep=one`. Only the local fixture received a successful response. No real site was visited. Controls used the same sequence without extensions.

| Build | First session | Reopened profile |
| --- | --- | --- |
| NoScript 13.6.38, Chrome | Site Info prompted before attempting noscript.net | Same action attempted noscript.net without another prompt |
| DNSlytics 4.0.6.7, Chrome | My IP attempted addon.dnslytics.uk | Same destination on My IP |
| ClearURLs 1.28.0, Firefox | rules2.clearurls.xyz during startup | Same host after the blocked update |
| Chameleon 0.22.89.1, Firefox | sereneblue.github.io during startup | No additional host |

For NoScript we accepted the initial prompt for sample.invalid. For DNSlytics we selected My IP in the packaged popup opened as a tab. Each action had a further three-second observation window. A retry after an error cannot establish normal successful refresh frequency. The experiment does not establish what crossed a successful connection.

## Extended coverage and repeatability

[Host observations](extension-restarts.json) cover five Chrome builds and nine Firefox builds in 14 pairs of sessions. An empty list means no additional host reached this proxy during the window. We excluded the fixture and the union of hosts from both control sessions for each browser. The JSON covers startup and fixture navigation only. Explicit actions are described separately above. Three Firefox profiles also contacted firefox.settings.services.mozilla.com on restart. That host appeared in the clean browser control and was excluded from attribution.

* Tampermonkey 5.5.1 contacted the proxy for www.tampermonkey.net in both sessions in three independent Chrome profiles. The main run and one repeat used 30 seconds of idle time. Another repeat used 45 seconds. In the Firefox profile that host appeared only after installation. One Chrome restart also showed a.tampermonkey.net, absent in both repeats. Both packaged background scripts reference a Matomo URL on this host. We could not establish the request path or payload in that run.
* No additional host appeared at idle or during the fixture for the two viewer builds, two Wayback builds, two DNSlytics builds, two NoScript builds, Firefox LocalCDN or Firefox Resurrect Pages. This short observation does not cover their full feature sets.
* Firefox reported each tested XPI active at the expected version after both sessions. The ClearURLs test left the fixture query intact while the rules host was blocked. An isolated page with a failed rules download cannot establish behavior on a normal installation.

Hunchly remains outside the runtime sample. Browser automation, restored tabs, denied requests and unpacked Chrome IDs can change first-run behavior. We did not collect cookies, payloads or user browsing histories.

## Tampermonkey statistics

27 December 2026 · Tampermonkey 5.5.1 · no installed userscripts or signed-in accounts.

| Environment | Initial observation | Follow-up |
| --- | --- | --- |
| Google Chrome 159.0.8154.113, Web Store | Anonymous statistics checked in Settings | Clearing it persisted across a settings page reload. This was a UI check with normal connectivity. |
| Chrome for Testing 160.0.8195.19, unpacked verified CRX | Checked in both fresh profiles | One profile kept it on. We switched it off in the other. Both retained their choices after a browser restart. |
| Firefox 162.0.2, signed XPI | First popup offered to enable anonymous statistics | Selecting No dismissed the prompt. Reopening the popup did not repeat it. See [the follow-up](#firefox-consent-and-restart) for both choices in fresh profiles. |

### Network comparison

We used a rejecting HTTP proxy for the test browser and Firefox, separate from the Web Store UI check. In Chrome for Testing we opened the extension settings, selected advanced mode, checked the switch and observed 65 seconds per session. We restarted each profile and observed another 65 seconds. The two profiles ran concurrently.

| Statistics | First window | After restart |
| --- | --- | --- |
| On | www.tampermonkey.net, blacklist.tampermonkey.net | www.tampermonkey.net |
| Off | www.tampermonkey.net, blacklist.tampermonkey.net | www.tampermonkey.net |

The off profile began with the default on until we changed it. Work scheduled before the change may run later. A third clean profile cycled off, on and off for 16 seconds each. Neither that test nor either paired test reached the analytics host at the proxy. The Firefox proxy saw the website and blocklist hosts during the installation and consent session. We did not isolate the timing of the Firefox blocklist request relative to refusal.

### What remains uncertain

In both reviewed background scripts the Matomo destination is a.tampermonkey.net/matomo.php. The code includes a locally stored visitor identifier and visit counters. Chrome’s initial statistics flag is true. Firefox initializes it to null and offers a choice. Package digests are in the [signature record](extension-signatures.json). The [publisher policy](https://www.tampermonkey.net/privacy.php) describes usage statistics, error reports and separate controls for update-related requests.

The earlier single analytics-host attempt remains unexplained. A connection to the website or blocklist host is insufficient to identify a statistics event. The blocked tests establish neither successful delivery nor whether opting out suppresses every telemetry path. We collected no visitor identifiers or request bodies.

## How Tampermonkey selects Matomo events

The [package record](tampermonkey-sampling.json) identifies the files inspected in version 5.5.1. To reproduce the static check, locate the Matomo destination in background.js. Trace the build selector, event fallback, statistics change listener and sampling decision. Compare the same selector in extension.js and the Chrome offscreen bundle.

1. The Chrome Web Store build starts with statistics enabled. The signed Firefox build starts with an unresolved choice. Enable and No set the flag to true and false respectively. The [publisher policy](https://www.tampermonkey.net/privacy.php) discusses statistics and internal errors separately from blocklist and update checks.
2. Enabling statistics makes a pending initialization event eligible and schedules a daily ping. The code also has handlers for script activity, deployment, cloud features and errors. A disabled flag stops the scheduled ping. We did not run a full day or trigger each handler.
3. The build and event category select a sampling threshold. The Chrome store ID begins with dhdg. The stable Firefox ID maps to fire. The packaged default thresholds are 1% and 50% respectively. Script updates have a 10% setting in both configurations. Script and deployment categories have no further random gate in their own entries. An event still needs an active code path and consent. These figures describe the selector, not the percentage of users or requests observed. An unpacked Chrome ID can select a different branch.
4. The sampler can store a decision per site ID and threshold for 100 days when storage is available. This duration comes from comparing milliseconds against 8,640,000,000. It does not establish the lifetime of the separate mtm_visitor record. The request builder includes a visitor value, visit counters and event-specific fields. We did not collect their values.

The default branch covers events without their own entry, including pageview and error categories. The code also excludes some error messages. A missing connection in a short run cannot establish an opt-out or disprove a configured telemetry path.

## Firefox consent and restart

On macOS arm64 we installed the signed Tampermonkey 5.5.1 XPI with WebDriver in two clean Firefox 162.0.2 profiles without userscripts. We chose Enable or No in the first popup, checked Anonymous statistics in preferences and restarted Firefox with the same profile for each choice. The extension remained active in all four sessions. Automatic extension updates were off.

| Choice | Checkbox initially after choice / after restart | Install session | Restart session |
| --- | --- | --- | --- |
| Enable | Checked / checked | Analytics host at 21.10 s | Analytics host at 2.38 s |
| No | Unchecked / unchecked | No analytics host in 58.01 s | No analytics host in 111.75 s |

The [session log](tampermonkey-consent.json) measures elapsed time from driver launch through shutdown, including setup. Times are relative to launch, not the click. Both installs tried www.tampermonkey.net. The proxy also saw blacklist.tampermonkey.net during the Enable install and the No restart. Session lengths differed. A blocklist connection alone says nothing about analytics consent.

The loopback proxy rejected CONNECT with HTTP 403 before TLS. We recorded publisher hosts only. WebDriver BiDi supplied no matching request path for a.tampermonkey.net. The host matches the packaged Matomo destination, but the test cannot identify the event or payload. No analytics request reached that server through the proxy. With one profile per choice, [sampling](#how-tampermonkey-selects-matomo-events) could differ between profiles. These observations cannot establish universal behavior or explain the earlier Chrome attempt.

## Firefox consent withdrawal

We used the same signed XPI and blocking proxy as in [the first comparison](#firefox-consent-and-restart). We selected one clean Firefox 162.0.2 profile where the default sample was active before consent. No userscripts were installed. We changed only the statistics choice through the extension UI. We did not edit the sampling decision or visitor record.

| Phase | Anonymous statistics | Local visitor record | New CONNECT attempts to a.tampermonkey.net |
| --- | --- | --- | ---: |
| First session, delayed Enable | On | Absent at last check | 0 |
| Next startup | On | Present, comparison baseline | 1 |
| Clear the checkbox | Off | Byte-for-byte unchanged | 0 |
| Restart in the same profile | Off | Byte-for-byte unchanged | 0 |
| Check the box again | On | Same ID, record bytes changed | 1 |

The two attempts occurred 2.05 s and 25.04 s from their respective driver launches. The latter followed re-enabling. These are short, unequal windows. We did not identify either event or observe a successful transmission. The initial delay before Enable and the lack of a first-session attempt need separate testing.

We checked the extension origin's Firefox local storage in read-only mode. We compared the stored mtm_visitor bytes and its first field in memory, accounting for the compressed record's literal prefix. The first field is the 16-character visitor ID in the [reviewed package](tampermonkey-sampling.json). We retained only comparison results. This demonstrates local persistence through this withdrawal and restart. It gives no expiry date and says nothing about server deletion or other browsers.

## Firefox daily timer

The Firefox 5.5.1 background script listens for changes to statistics_enabled. It schedules a 24-hour interval (86,400,000 ms) on consent and clears it on withdrawal. The callback uses the pageview selector and builds a Matomo request with ping=1 if selected. A pending initialization pageview can run separately. A connection near startup is insufficient evidence of a daily ping.

We ran the [offline regression tests](check-tampermonkey.cjs) with Node 22.22.3 and Python 3. From the repository root, run `node reports/check-tampermonkey.cjs /path/to/tampermonkey.xpi`. The test checks both [pinned digests](tampermonkey-sampling.json) before evaluating the tracker excerpt. It uses synthetic storage and a virtual clock, disables pending initialization and replaces the image destination with an in-memory counter. It makes no network requests and does not change the installed extension or system clock.

| Simulated condition | Observed request construction |
| --- | --- |
| Unresolved choice, then consent with default sample active | None while unresolved or at 24 hours minus 1 ms after consent. One ping at 24 hours and another at 48 hours. |
| Withdraw 1 ms before the second tick | No additional ping over the next 24 hours plus 1 ms. Local visitor record unchanged. A new grant started another full interval. |
| Consent without default sampling | No ping and no new visitor record from this path over 48 hours. |

The XPI declares a nonpersistent background page. [Mozilla documents that ordinary timers stop when an event page idles](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/Background_scripts#change_timers_into_alarms). This replay keeps one context alive. It does not measure elapsed days in Firefox, suspension, wakeups, real traffic or delivery. The result applies only to the tested Firefox code path.

## Chrome consent withdrawal

We verified the [reviewed 5.5.1 CRX](tampermonkey-sampling.json) and its publisher and store signatures. In Chrome for Testing 160.0.8195.19 on macOS arm64 we loaded the unpacked files with the publisher public key added to the manifest. [Chrome's manifest key](https://developer.chrome.com/docs/extensions/reference/manifest/key) preserved the ID dhdgffkkebhmkfjojejmpbldmpobfkfo. We checked the actual worker origin. This is a lab installation, not a direct Web Store installation.

We used disposable profiles without userscripts and a local proxy that rejected CONNECT before TLS. With ordinary timing the initial sample was off, and selecting the sample and reloading did not immediately produce a visitor record. After clearing Anonymous statistics we saw it stay off on reload and browser restart.

For a test with an existing ID we set only the default sampling decision wsr_3_1 to true and advanced the options page clock. The extension generated mtm_visitor. We cleared Anonymous statistics, reloaded the page, restarted Chrome in the same profile and then granted consent again. The checkbox stayed off until the new grant. The first field of the visitor record matched at every checkpoint. The comparison was made in memory without retaining values.

This concerns the options page's local storage. The MV3 service worker reported no localStorage API. The result cannot establish worker ID reuse, retention on a server, a deletion deadline or the proportion of users affected.

## Chrome options timer

We observed a Matomo ping attempt after withdrawing consent in two separate sampled profiles under virtual time. The affected document was the options page that remained open when we cleared Anonymous statistics. In the repeat run a second settings tab already showed the saved choice as off before we advanced the original tab's clock. We closed the second tab before advancing time.

| Options page checkpoint | Default sample selected | Default sample excluded |
| --- | --- | --- |
| Just short of the first simulated day | No ping | No ping |
| First and second daily ticks with statistics on | One ping each | No ping |
| Next tick after opt-out, same document | One ping with the same ID | No ping |
| One day after reload with statistics off | No ping | No ping |
| One day after browser restart with statistics off | No ping | No ping |
| One day after re-enabling and reloading | One ping with the same ID | No ping |

The [Chrome setup](#chrome-consent-withdrawal) used a signed source archive loaded unpacked. We explicitly selected or excluded the default sample before reloading. The control produced no visitor record. Playwright advanced the page clock in 86,400,000 ms steps, splitting the first step to check for an early ping. We counted options-page requests to a.tampermonkey.net at /matomo.php with ping=1 and site ID 3. All four sampled request IDs matched the extension-generated local ID. The proxy rejected connections before TLS. No request values were saved.

In the reviewed extension.js the options initialization path starts the interval if statistics are enabled. The tick uses the previously selected tracker. Reloading with the preference off creates a fresh document without that timer. The background.js worker has its own change listener and cancellation path. [Chrome can terminate idle workers](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle). This experiment does not establish a real daily cadence, behavior in the worker or offscreen document, or delivery to Matomo.

To reproduce, install the repository's Playwright dependencies and matching Chromium, plus Python 3 with cbor2 and cryptography. Run the [two-profile test](check-chrome.cjs) from the repository root with the exact reviewed CRX.

~~~sh
node reports/check-chrome.cjs /path/to/tampermonkey.crx
~~~

Set PYTHON to the Python interpreter if needed. The test checks the archive digest and both signatures, uses temporary profiles and logs only phases, site ID and equality results for pings. The assertions capture this version's behavior for audit comparison. They do not prescribe how consent should work.
