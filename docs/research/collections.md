# Which source can answer the question?

Start from the kind of claim. Follow a vendor announcement to the matching version, a conference talk to the paper and a chart to the underlying measurement definition.

| Collection | Use it for | Preserve |
| --- | --- | --- |
| [Annotated papers](bibliography.md) and [BibTeX](references.bib) | Study design, findings and limitations | Edition, venue and stable citation key |
| [USENIX Security presentation and proceedings](https://www.usenix.org/conference/usenixsecurity18/presentation/vastel) | Compare a conference explanation with the published paper | Slide or recording timestamp and paper page |
| [Chromium Blog](https://blog.google/chromium/), [Mozilla history](https://www.mozilla.org/en-US/about/history/), [WebKit engineering blog](https://webkit.org/blog/) | Design decisions and historical announcements | Publication date, project and whether the feature shipped |
| [Engine and standards manuals](../browsers/engine-documentation.md) and [protocol references](../fingerprinting/ja3-ja4.md) | Definitions, conformance requirements and terminology | Specification version and section |
| [Web Platform Tests](https://github.com/web-platform-tests/wpt) and [results](https://wpt.fyi/results/) | Inspect the exact tests behind a compatibility statement | Revision, browser builds and expected failures |
| [Mozilla aggregate data](https://fingerprinting.study/download.html) and [analysis code](https://github.com/tomrittervg/fingerprinting_paper_artifacts) | Examine the link between a paper and its derived tables | Dataset version, selected population and model assumptions |
| [Web Almanac methodology](https://almanac.httparchive.org/en/2024/methodology) | Understand selection and measurement in HTTP Archive research | Edition, sampling frame, devices and pages per site |
| [WebMainBench](https://github.com/opendatalab/WebMainBench) | Compare main-content extraction metrics | Label definitions, language and document mix |
| [OpenWPM](https://github.com/openwpm/OpenWPM) and [PrivacyTests](https://github.com/privacytests/privacytests) | Review measurement implementations | Commit, configuration, test cases and exclusions |

## CrawlRoute discovery

On December 30, 2026 we compared 102 [CrawlRoute](https://crawlroute.com/) entries with the 347 resources in catalog 1.75.0. Only 29 had dedicated English pages in the [sitemap](https://crawlroute.com/sitemap.xml). Those pages supplied 149 distinct external references for follow-up.

| Decision | Entries | Next check |
| --- | ---: | --- |
| Likely duplicates | 17 | Verify the product and edition before enriching an existing record. |
| Ambiguous matches | 2 | Compare Selenium with WebDriver and Mozilla Readability with the linked repository. |
| Related resources | 7 | Distinguish a hosted service from its library or a platform from its integration. |
| Unmatched candidates | 76 | Verify relevance, publisher and official sources before listing. |

[Browse the 102 decisions](https://github.com/bormaxi8080/browsers-antidetect/blob/v1.75.0/reports/discovery/crawlroute.md) · [Source metadata](https://github.com/bormaxi8080/browsers-antidetect/blob/v1.75.0/data/discovery/crawlroute.json) · [Review method](https://github.com/bormaxi8080/browsers-antidetect/tree/v1.75.0/scripts/discovery)

For example, [Browserbase](https://crawlroute.com/tools/browserbase/) describes a platform. The catalog already covers a Browserbase MCP example. Those entries deserve separate reviews. The directory [discloses](https://crawlroute.com/disclosure/) that its operator also runs AdsCrawl and places it first. We ignore rank and treat open-source labels as claims until the license is verified. This review added no products to the catalog.

See the [current review queue](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/discovery/crawlroute.md) and [HTTP, selectors and crawler references](../extraction/http-data.md#when-a-page-needs-more-work) for subsequent decisions.

## Before reusing a chart

Reconstruct the denominator from the methodology. Determine whether the chart contains site visits, unique sites, users or runs. Check whether the source releases aggregate counts, raw observations or only a visualization. A public chart does not automatically authorize redistribution of underlying data.

[Review method](methodology.md) · [Historical timeline](../browsers/timeline.md) · [Study interpretation](../fingerprinting/reading-a-study.md)

## Bookmark source review

Reviewed on 29 December 2026. These references answer limited questions about source type, publication history or documented functionality. They have no separate product card. The [bookmark tracker](https://github.com/bormaxi8080/browsers-antidetect/blob/main/drafts/STATUS.md) distinguishes these citations from full catalog records.

| ID | Source | Scope |
| --- | --- | --- |
| B008 | [AOL Desktop Gold](https://www.aol.com/products/browsers/desktop-gold/) | A subscription desktop suite combines mail and browsing. Compare the suite separately from browser-only editions. |
| B017 | [browsers.fyi](https://www.browsers.fyi/) | A version and release notes index with feed and API access. Count products independently of their shared engines. |
| B025 | [browsers.wiki](https://browsers.wiki/) | A secondary tracker for stable and preview releases. Verify each date with the publisher before treating a release as shipped. |
| B029 | [CCleaner Browser](https://support.ccleaner.com/s/article/updating-ccleaner-browser?language=en_US) | Support documents automatic updates and manual checks through About. The page gives no guarantee of patch latency. |
| B032 | [Comodo IceDragon](https://forums.comodo.com/t/comodo-icedragon-v65-0-2-15-is-now-available-for-download/318001) | The 19 June 2019 announcement confirms version 65.0.2.15. It does not establish the final build or end of support. |
| B104 | [Web-Use](https://github.com/Jeomon/Web-Use) | The original [CursorTouch link](https://github.com/CursorTouch/Web-Use) resolves to Jeomon. The project describes a browser agent using CDP. |
| P001 | [AIL Project](https://ail-project.org/) | The framework processes unstructured data across sources. Treat analysis and web collection as distinct stages. |
| P008 | [hrequests](https://github.com/daijro/hrequests) | The Python project describes an HTTP client. Library behavior and rendered browser output require separate evidence. |
| P016 | [Oxylabs](https://developers.oxylabs.io/help-center/data-for-llms/do-you-deliver-data-in-an-llm-optimized-format) | The documentation describes formatted output from a service. Preserve the original response separately from any derived representation. |
| P020 | [Scraping APIs for Devs](https://github.com/cporter202/scraping-apis-for-devs) | An API directory supports discovery. Check individual service contracts and terms before citing a capability. |
| P024 | [Scrapfly](https://scrapfly.io/) | The vendor distinguishes scraping, cloud browsing and screenshots. Record the service used before comparing retention policies. |
| P027 | [SpiderSuite](https://spidersuite.io/) | The graph represents relationships between resources. A graph edge does not establish the contents of the linked document. |
| P028 | [Thordata](https://doc.thordata.com/doc/scraping/web-scraper-api/getting-started-guide) | The Web Scraper API is a hosted service. Track it separately from network infrastructure sold under the same brand. |
| P033 | [ZennoPoster](https://docs.zennolab.com/en/zennoposter/Hello/what-is-zennoposter/) | ZennoLab documents workflow automation. Treat the workflow tool and its browser components as separate subjects. |
| B001 | [360 Extreme Browser](https://browser.360totalsecurity.com/) | The publisher page linked a Windows installer numbered 22.3.5116.64 on 29 December 2026. The filename alone cannot establish its rendering engine, signature or update policy. |
| B102 | [Wannabrowser](https://www.wannabrowser.net/) | The diagnostic displays response headers, body and links. Its browser labels refer to user agent strings. An HTML response cannot establish rendering compatibility. No query was submitted. |

## Page checks and document conversion

Use public examples or synthetic input when testing hosted validators. A successful markup check cannot predict search placement. For the selection process see the [directory review](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/discovery/directories.md).

- [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview) — Run page audits in Chrome DevTools or from the command line to identify performance and accessibility issues.
- [PageSpeed Insights](https://pagespeed.web.dev/) — Compare a Lighthouse lab run with available field data for a page or origin.
- [Rich Results Test](https://search.google.com/test/rich-results) — Check a URL or code sample for structured data eligible for Google rich results.
- [Schema Markup Validator](https://validator.schema.org/) — Check Schema.org structured data independently of search engine eligibility rules.
- [Nu Html Checker](https://validator.github.io/validator/) — Check HTML, CSS and SVG locally using the command-line checker.
- [lychee](https://lychee.cli.rs/) — Check links in Markdown and HTML from the command line or in continuous integration.
- [MarkItDown MCP](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) — Connect a trusted local MCP client to MarkItDown to convert supported documents to Markdown.

## Checking browser downloads

Start with the publisher's release channel and the exact file digest. A signature can bind a file to an identity. Provenance can describe the build process and inputs. Neither establishes how a program handles browsing data. Follow the publisher's documented format and verification policy.

- [Sigstore Cosign](https://docs.sigstore.dev/cosign/verifying/verify/) — Check signed blobs and bundles against an expected issuer and identity when the publisher provides compatible evidence.

- [SLSA](https://slsa.dev/spec/v1.2/provenance) — Distinguish evidence about a source revision from evidence about how a particular artifact was built.
