# Which source can answer the question?

Start from the kind of claim. Follow a vendor announcement to the matching version, a conference talk to the paper and a chart to the underlying measurement definition.

| Collection | Use it for | Preserve |
| --- | --- | --- |
| [Annotated papers](bibliography.md) and [BibTeX](references.bib) | Study design, findings and limitations | Edition, venue and stable citation key |
| [USENIX Security presentation and proceedings](https://www.usenix.org/conference/usenixsecurity18/presentation/vastel) | Compare a conference explanation with the published paper | Slide or recording timestamp and paper page |
| [Chromium Blog](https://blog.chromium.org/), [Mozilla history](https://www.mozilla.org/en-US/about/history/), [WebKit engineering blog](https://webkit.org/blog/) | Design decisions and historical announcements | Publication date, project and whether the feature shipped |
| [Engine and standards manuals](../browsers/engine-documentation.md) and [protocol references](../fingerprinting/ja3-ja4.md) | Definitions, conformance requirements and terminology | Specification version and section |
| [Web Platform Tests](https://github.com/web-platform-tests/wpt) and [results](https://wpt.fyi/results/) | Inspect the exact tests behind a compatibility statement | Revision, browser builds and expected failures |
| [Mozilla aggregate data](https://fingerprinting.study/download.html) and [analysis code](https://github.com/tomrittervg/fingerprinting_paper_artifacts) | Examine the link between a paper and its derived tables | Dataset version, selected population and model assumptions |
| [Web Almanac methodology](https://almanac.httparchive.org/en/2024/methodology) | Understand selection and measurement in HTTP Archive research | Edition, sampling frame, devices and pages per site |
| [WebMainBench](https://github.com/opendatalab/WebMainBench) | Compare main-content extraction metrics | Label definitions, language and document mix |
| [OpenWPM](https://github.com/openwpm/OpenWPM) and [PrivacyTests](https://github.com/privacytests/privacytests) | Review measurement implementations | Commit, configuration, test cases and exclusions |

## Before reusing a chart

Reconstruct the denominator from the methodology. Determine whether the chart contains site visits, unique sites, users or runs. Check whether the source releases aggregate counts, raw observations or only a visualization. A public chart does not automatically authorize redistribution of underlying data.

[Review method](methodology.md) · [Historical timeline](../browsers/timeline.md) · [Study interpretation](../fingerprinting/reading-a-study.md)
