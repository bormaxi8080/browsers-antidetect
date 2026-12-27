# Research library

Use this annotated reading list to decide which claims a source can support. The links were reviewed on 15 December 2026. Study populations, measurements and release dates matter more than a single headline result.

[Full citations](bibliography.md) · [BibTeX](references.bib) · [Review method](methodology.md) · [Primary source collections](collections.md)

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
