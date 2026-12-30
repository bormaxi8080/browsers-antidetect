# Research library

Use this annotated reading list to decide which claims a source can support. The links were reviewed on 15 December 2026. Study populations, measurements and release dates matter more than a single headline result.

[Full citations](bibliography.md) · [BibTeX](references.bib) · [RIS](references.ris) · [CSL JSON](references.csl.json) · [Review method](methodology.md) · [Primary source collections](collections.md)

## How identifiable is a browser?

| Source | What it contributes | Limit to remember |
| --- | --- | --- |
| [W3C · Mitigating Browser Fingerprinting in Web Specifications](https://www.w3.org/TR/fingerprinting-guidance/) | Vocabulary for passive and active observation, privacy risk and mitigations | Guidance for specification authors cannot establish product behavior. |
| [FP-STALKER · 2018](https://ieeexplore.ieee.org/document/8418634/) | The [conference abstract](https://www.ieee-security.org/TC/SP2018/program-papers.html) describes 98,598 fingerprint observations from 1,905 browser instances | Repeated measurements of one instance are dependent observations. |
| [FP-Scanner · USENIX Security 2018](https://www.usenix.org/conference/usenixsecurity18/presentation/vastel) | Examines privacy side effects when modified characteristics disagree | Results belong to the implementations studied at the time. |
| [Taming the Shape Shifter · 2020](https://researchconnect.stonybrook.edu/en/publications/short-paper-taming-the-shape-shifter-detecting-anti-fingerprintin/) | Historical evaluation of four anti-fingerprinting browsers | The small set of historical builds cannot rank current products. |
| [Assessing Web Fingerprinting Risk · WWW 2024](https://research.google/pubs/assessing-web-fingerprinting-risk/) | Uses measurements from tens of millions of Chrome browsers and accounts for dependencies among APIs | Summing separate entropy estimates can overstate combined information. |
| [Mozilla · Fingerprinting in the Wild · 2026](https://fingerprinting.study/) | Firefox release telemetry, model-specific uniqueness estimates, aggregate data and analysis materials | The results depend on the population, model and protections evaluated. |

**Reading exercise.** Compare the unit of analysis in FP-STALKER and Mozilla’s study. Which source could help explain changes between two visits, and which estimates the fraction of a population distinguishable under a given model? Try the [five-browser example](../fingerprinting/reading-a-study.md).

## Where was the observation made?

[Browser signals and privacy tests](../fingerprinting/browser-signals.md) groups the relevant API references by what a page or server can observe. [JA3, JA4 and related fingerprints](../fingerprinting/ja3-ja4.md) covers the network view and links to protocol standards. In a study that reports unique clients, check whether the authors actually counted browsers, TLS connections or requests.

## What does an automated crawl miss?

[State of the Krawlers, USENIX Security 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/stafeev) evaluated several kinds of coverage, including links, code and JavaScript sources. The relative performance of crawling strategies depended on the study and its resources. A crawler selected for link discovery might perform differently on a task that requires a specific interaction.

[Beyond the Crawl, WWW 2025](https://research.google/pubs/beyond-the-crawl-unmasking-browser-fingerprinting-in-real-user-interactions/) compared automated crawls with real browsing observations from 30 participants. The automated runs missed nearly half of the sites where researchers observed fingerprinting in those sessions. That estimate concerns a specific sample and task. It cannot establish a universal web-wide miss rate.

[OpenWPM](https://github.com/openwpm/OpenWPM) describes a measurement environment built on Firefox and Selenium. [PrivacyTests](https://github.com/privacytests/privacytests) documents a different test suite and cautions that running it correctly requires care. For either project, report the instrumentation, versions, interaction path and skipped observations.

**Reading exercise.** In the [dashboard case](dashboard-coverage.md), identify the denominator for the 9.3% result. Explain why comparing that percentage directly to the 2025 study would be misleading.

## What makes extraction results comparable?

- [WebMainBench](https://github.com/opendatalab/WebMainBench) describes 7,809 human-annotated pages spanning 46 languages and a 545-sample subset with detailed reference Markdown. Name the subset when reporting a score.
- [Trafilatura’s evaluation notes](https://github.com/adbar/trafilatura/blob/master/docs/evaluation.rst) document differences in how tools receive encoded input. A decoding failure can look like a failure to identify article content.
- [Scrapinghub’s article extraction benchmark](https://github.com/scrapinghub/article-extraction-benchmark) is archived. It remains useful for inspecting historical datasets and scoring choices. Record the evaluated release and who produced the comparison.
- [Browsertrix replay QA](https://crawler.docs.browsertrix.com/user-guide/qa/) provides an example of comparing a capture with a replay along several dimensions. A complete export of text and a faithful visual replay answer different questions.

**Reading exercise.** Use the [article and bookmark samples](../extraction/html-or-browser.md) to choose one quality measure for each. Explain what each would miss.

## A compact review record

For any new study, record its publication date, source type, population, method, outcome, limitation and the exact sentence in your article that relies on it. Distinguish a paper’s findings from the application you propose for them. Keep a versioned link when the source is likely to change.

[Return to the tool index](../index.md)

## Practitioner perspective

[Choosing the Right Browser for Your Investigations](https://hackers-arise.com/open-source-intelligence-osint-choosing-the-right-browser-for-your-investigations/) — Hackers Arise. Compare the author’s choices against the [browser selection guide](osint-browsers.md). This is practitioner commentary, outside the peer-reviewed bibliography.

## Research Library 2.0

Start with the [publication search](https://browsers.osintech.dev/#library?view=papers) or the [annotated bibliography](bibliography.md). The following additions emphasize open publisher records. PoPETs supplies the journal sample, so its distribution by year is not a measure of the whole field. The short abstracts, methods and scope notes are editorial summaries. Related catalog entries provide context and need not be products evaluated by the authors.

- [ReporTor · 2026](https://petsymposium.org/popets/2026/popets-2026-0020.php) — Can users report broken pages without routine telemetry?
- [Manifest V3 and ad blocking · 2026](https://petsymposium.org/popets/2026/popets-2026-0027.php) — How did Chrome’s manifest change affect blockers?
- [Tracking on government sites · 2026](https://petsymposium.org/popets/2026/popets-2026-0039.php) — How did tracking enter public services?
- [Fingerprinting awareness · 2026](https://petsymposium.org/popets/2026/popets-2026-0054.php) — Which inconveniences will people accept for privacy?
- [Entropy and fingerprinting risk · 2026](https://petsymposium.org/popets/2026/popets-2026-0102.php) — What properties should a risk statistic satisfy?
- [Comparing tracking detectors · 2026](https://petsymposium.org/popets/2026/popets-2026-0122.php) — Do common detectors agree on identifiers?
- [WebSP-Eval · 2026](https://petsymposium.org/popets/2026/popets-2026-0140.php) — Can agents complete user-facing privacy tasks?
- [HTTP response headers and tracking · 2025](https://petsymposium.org/popets/2025/popets-2025-0007.php) — Can a tracker classifier transfer between browsers?
- [Demographics and browser uniqueness · 2025](https://petsymposium.org/popets/2025/popets-2025-0038.php) — Who is represented in browser uniqueness studies?
- [Consent across visits · 2025](https://petsymposium.org/popets/2025/popets-2025-0138.php) — Do cookie choices persist across visits?
- [WebViews and mobile tracking · 2025](https://petsymposium.org/popets/2025/popets-2025-0155.php) — Where does mobile app tracking meet web tracking?
- [Behavioral fingerprinting · 2025](https://petsymposium.org/popets/2025/popets-2025-0158.php) — Can browsing patterns persist across changes in device attributes?
- [Cookie banner tools · 2024](https://petsymposium.org/popets/2024/popets-2024-0002.php) — Do automation tools implement equivalent choices?
- [Personalized consent interfaces · 2024](https://petsymposium.org/popets/2024/popets-2024-0011.php) — Can explanations adapt to prior knowledge?
- [CookieBlock usability · 2024](https://petsymposium.org/popets/2024/popets-2024-0012.php) — Can users recover when cookie controls break a page?
- [Privacy Pioneer · 2024](https://petsymposium.org/popets/2024/popets-2024-0048.php) — Can an in-browser history explain data collection?
- [Meta tracking accuracy · 2024](https://petsymposium.org/popets/2024/popets-2024-0086.php) — How often do server and browser measurements identify the correct profile?
- [FP-tracer · 2024](https://petsymposium.org/popets/2024/popets-2024-0092.php) — How often does identification span domains?
- [Cookie category labels · 2024](https://petsymposium.org/popets/2024/popets-2024-0093.php) — Do category names help people choose?
- [Server-side tracking · 2024](https://petsymposium.org/popets/2024/popets-2024-0125.php) — How does moving processing to a server affect observation?
- [Choosing third-party services · 2023](https://petsymposium.org/popets/2023/popets-2023-0002.php) — How do site maintainers consider visitor privacy?
- [Android browser privacy · 2023](https://petsymposium.org/popets/2023/popets-2023-0003.php) — What can app-level tests miss about browsing data?
- [Website owner responses · 2023](https://petsymposium.org/popets/2023/popets-2023-0051.php) — What makes privacy remediation difficult?
- [DRM and browser privacy · 2023](https://petsymposium.org/popets/2023/popets-2023-0112.php) — How do media components affect browser privacy boundaries?
- [OmniCrawl · 2022](https://petsymposium.org/popets/2022/popets-2022-0012.php) — Do simulated clients reproduce real browsing conditions?
- [Opt-out link visibility · 2022](https://petsymposium.org/popets/2022/popets-2022-0030.php) — How consistently can visitors find a sale opt-out link?
- [Tor adoption nudges · 2022](https://petsymposium.org/popets/2022/popets-2022-0040.php) — Does planning help people adopt a privacy browser?
- [Marketing email consent · 2022](https://petsymposium.org/popets/2022/popets-2022-0046.php) — How do sign-up forms and subsequent messages differ?
- [FP-Radar · 2022](https://petsymposium.org/popets/2022/popets-2022-0056.php) — Can longitudinal measurement reveal changes in API use?
- [Cookie respawning · 2022](https://petsymposium.org/popets/2022/popets-2022-0063.php) — How often do deleted cookies return in a browser-dependent form?
- [Consent platform defaults · 2022](https://petsymposium.org/popets/2022/popets-2022-0082.php) — How do design choices affect site publishers?
- [Predicting site breakage · 2022](https://petsymposium.org/popets/2022/popets-2022-0096.php) — Can compatibility problems be flagged before a filter change ships?
- [Fingerprinting code in the wild · 2021](https://petsymposium.org/popets/2021/popets-2021-0004.php) — Which fingerprinting services are absent from block lists?
- [Misconceptions about privacy tools · 2021](https://petsymposium.org/popets/2021/popets-2021-0049.php) — What protection do users expect from privacy tools?
- [Managing intrusive practices · 2021](https://petsymposium.org/popets/2021/popets-2021-0082.php) — Where should a browser place privacy decisions?
- [Mobile and desktop tracking · 2020](https://petsymposium.org/popets/2020/popets-2020-0016.php) — Can desktop measurements stand in for mobile visits?
- [Invisible pixels and filter lists · 2020](https://petsymposium.org/popets/2020/popets-2020-0038.php) — Do popular lists cover tracking pixels?
- [Longitudinal browser fingerprints · 2020](https://petsymposium.org/popets/2020/popets-2020-0041.php) — How does one person’s use of multiple devices affect measurement?
- [Third-party access to page data · 2020](https://petsymposium.org/popets/2020/popets-2020-0070.php) — Which embedded parties receive page data?
- [Four years of cookie regulation · 2019](https://petsymposium.org/popets/2019/popets-2019-0023.php) — How closely did banner deployment follow consent practices?
- [QUIC and browser state · 2019](https://petsymposium.org/popets/2019/popets-2019-0046.php) — Can transport state persist across web connections?
- [CERTainty · 2023](https://petsymposium.org/popets/2023/popets-2023-0073.php) — Can certificates help interpret anomalous DNS results?
- [Web architecture · 2004](https://www.w3.org/TR/webarch/) — How are resource identity and representation related?
- [RDFa Core 1.1 · 2015](https://www.w3.org/TR/rdfa-core/) — How can a reader interpret data embedded in markup?
- [Ethical Web Principles · 2024](https://www.w3.org/TR/ethical-web-principles/) — Whose interests should shape Web design?
- [Memento RFC 7089 · 2013](https://www.rfc-editor.org/rfc/rfc7089.html) — How can a client request an earlier state of a web resource?
- [TLS browser behavior · 2019](https://www.nist.gov/publications/browser-fingerprinting-using-combinatorial-sequence-testing) — Can browser behavior vary during transport negotiation?
