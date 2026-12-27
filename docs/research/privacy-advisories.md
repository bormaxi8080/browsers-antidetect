# Privacy and supply chain advisories

Reviewed 27 December 2026. These are editorial recommendations based on published evidence. No current binaries were tested. A missing notice means no finding is recorded here. It conveys no assurance of safety.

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

## Screening criteria

Prioritize evidence of covert identity linkage, durable hardware identifiers, ignored consent, exposure of personal data or a compromised distribution channel. Distinguish the host, extension, publisher and product edition. For browser add-ons verify the exact store ID, maintainer, permission changes and update channel using [Mozilla’s extension review advice](https://support.mozilla.org/en-US/kb/tips-assessing-safety-extension). Broad permissions, cloud storage and country of origin alone cannot establish misconduct.

For capture tools such as Hunchly and Zeeschuimer, first check what the operator chooses to capture and retain. For userscript managers, review installed scripts separately. For hosted tools, document the destination and retention of uploaded content. This targeted literature review does not cover every catalog entry or its dependencies.
