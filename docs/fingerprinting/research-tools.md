# Which privacy tool answers your question?

First decide what is under study. A website scan, an observation of your current browser and a population estimate have different denominators. Treat an unmeasured field as unknown.

| Resource | Unit of observation | How to interpret it |
| --- | --- | --- |
| [Blacklight](https://themarkup.org/blacklight) | A site visit by the inspector | Evidence about that visit and its conditions. A different region, consent choice or interaction can change the result. |
| [CreepJS](https://github.com/abrahamjuliot/creepjs) | A particular browser environment | Read the source to understand what a diagnostic represents. An unusual value alone does not establish identity or intent. |
| [EFF Cover Your Tracks](https://coveryourtracks.eff.org/about) | A browser compared with a test population | Report the comparison group and test date. A self-selected sample may differ from your audience. |
| [AmIUnique](https://amiunique.org/) | Observations contributed to a research dataset | Consider sampling, repeated visits and changes in the dataset over time. |
| [PrivacyTests](https://privacytests.org/) · [test suite](https://github.com/privacytests/privacytests) | A particular check on a browser build | Cite the relevant cell and test definition, including private or default mode. |
| [OpenWPM](https://github.com/openwpm/OpenWPM) | A research crawl using instrumented browsers | Record the chosen pages, interactions, skipped observations and browser build. |
| [Mozilla’s study](https://fingerprinting.study/) | Aggregate Firefox telemetry under named models | Interpret the estimates within the reported population and release. |

## Why two reports can disagree

Suppose a website scan sees a third-party resource. A browser comparison shows that access to third-party storage was restricted. These findings can coexist. Loading a resource, storing a value, reading it on a second site and recognizing a returning visitor are four different outcomes.

A minimal review records **question, observer, population, tested setting, result, limitation and source date**. To cite a statistic, state its numerator and denominator. If the underlying data or configuration is unavailable, acknowledge that gap.

## Minimize collection

Start with published datasets and documentation. Public tests can receive information from the visiting browser. Inspect their data handling before a trial. Never submit a private URL or a session-bearing link to a public site scanner. Use synthetic pages and approved environments for repeatable work.

*References reviewed 15 December 2026. The tools were not benchmarked here.* [Signal definitions](browser-signals.md) · [Privacy comparison](privacy-comparison.md) · [Research library](../research/reading-list.md)
