# Privacy and supply chain advisories

Reviewed 27 December 2026. These are editorial recommendations based on published evidence. No current binaries were tested. A missing notice means no finding is recorded here. It conveys no assurance of safety.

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

## Screening criteria

Prioritize evidence of covert identity linkage, durable hardware identifiers, ignored consent, exposure of personal data or a compromised distribution channel. Distinguish the host, extension, publisher and product edition. For browser add-ons verify the exact store ID, maintainer, permission changes and update channel using [Mozilla’s extension review advice](https://support.mozilla.org/en-US/kb/tips-assessing-safety-extension). Broad permissions, cloud storage and country of origin alone cannot establish misconduct.

For capture tools such as Hunchly and Zeeschuimer, first check what the operator chooses to capture and retain. For userscript managers, review installed scripts separately. For hosted tools, document the destination and retention of uploaded content. This targeted literature review does not cover every catalog entry or its dependencies.
