# Visual extraction and web data APIs

Choose a workflow by deciding what one output row represents. A visual task can repeat clicks across a list. An extraction endpoint can return fields for a known URL. Search introduces a separate decision about which pages to include.

[Web crawling](../research/glossary.md#web-crawling) and [structured extraction](../research/glossary.md#structured-extraction) answer different questions about coverage.

## Choose the input first

| Starting point | Example workflow | Check before reuse |
| --- | --- | --- |
| Repeated rows behind a button | Build a task in [Octoparse](https://docs.octoparse.com/en/desktop/build-your-first-task) or define steps in [Axiom.ai](https://axiom.ai/docs/). | Check the last visible row after each interaction. |
| Existing automation | Run a [Browse AI robot](https://docs.browse.ai/api/) or a [ParseHub project](https://www.parsehub.com/docs/ref/api/v2/) through its API. | Save the task revision and run identifier alongside the result. |
| A known article | Compare [Jina Reader](https://jina.ai/reader/) text with [Diffbot Extract](https://www.diffbot.com/products/extract) fields. | Check bylines, dates and tables against the page. |
| A search question | Record the ranked URLs before asking [Tavily Extract](https://docs.tavily.com/documentation/api-reference/endpoint/extract) for their content. | Keep rank and retrieval time even when multiple results resolve to one page. |
| A page with a known schema | Choose the response fields in [Zyte API](https://docs.zyte.com/zyte-api/usage/reference.html). | Distinguish a missing field from an empty value or a failed request. |

## Related projects

The [Blood Browser maintainers](https://github.com/context-dot-dev/blood-browser) describe the browser as a Context.dev project. [Context.dev](https://www.context.dev/) offers hosted search, crawling and extraction. The project relationship does not establish which engine served a particular request.

The [ScrapeGraphAI library](https://github.com/ScrapeGraphAI/Scrapegraph-ai) runs Python pipelines. The [hosted API](https://docs.scrapegraphai.com/introduction) accepts requests for extraction and other jobs. Record the endpoint or installed package in your notes. A client license does not define the service's retention policy.

## Verify row coverage

Open the [synthetic bookmark page](../examples/bookmarks.html). Extract one row per link with the list name, label and destination. Leave the destinations unopened.

| Page state | Occurrences | Distinct destinations |
| --- | ---: | ---: |
| Initial render | 13 | 12 |
| After **Show 97 more** | 110 | 109 |

Reference 007 appears in both lists. Deduplicating on URL before recording list membership loses a real observation. A result with 13 rows after expansion suggests the task read the initial page state. Compare with the [expected counts](../examples/expected.json) and repeat from a fresh page.

Use synthetic inputs for evaluation. Check where the provider stores task definitions, page contents and exported rows before submitting private data.

[Extraction overview](ecosystem.md) · [Content extraction](content.md) · [Screenshot control](../preservation/screenshots.md)

## Visual extraction

| Product | Example workflow | What it does |
| --- | --- | --- |
| [Browse AI](https://www.browse.ai/) | Robot | Train a robot to extract repeated records and monitor a page for changes. |
| [Axiom.ai](https://axiom.ai/) | Browser steps | Build an editable bot in a Chrome extension to collect fields and pass rows to a spreadsheet. |
| [Octoparse](https://www.octoparse.com/) | Desktop task | Define a task in the desktop editor and choose a local or cloud run to collect structured records. |
| [ParseHub](https://www.parsehub.com/) | Saved project | Create a selection project, launch runs through the REST API and retrieve the resulting data. |
| [Kadoa](https://www.kadoa.com/) | Managed pipeline | Build monitored datasets and validate incoming records for financial research. |
| [Web Scraper Cloud](https://webscraper.io/) | Saved project | Run extraction sitemaps in the cloud and schedule recurring exports. |
| [Houyi Collector](https://www.houyicaiji.com/) | Desktop task | Select lists in a visual flow editor and export local results to CSV, Excel or HTML. |
| [Keydatas](https://www.keydatas.com/) | Saved project | Select fields visually in a hosted workspace and deliver records to files or publishing systems. |
| [Locoy](https://www.locoy.com/) | Desktop task | Configure collection, processing and publication rules in the Locoy desktop collector. |

## Web data APIs

| Product | Example workflow | What it does |
| --- | --- | --- |
| [Zyte API](https://www.zyte.com/zyte-api) | Extraction API | Request browser output or typed records for products, articles and job postings. |
| [Jina Reader](https://jina.ai/reader/) | Reader API | Convert a page URL into text or Markdown for downstream language model input. |
| [Context.dev](https://www.context.dev/) | Search and extract | Search the web, read a URL as Markdown or collect selected fields through the hosted Context.dev API. |
| [Diffbot Extract](https://www.diffbot.com/products/extract) | Extraction API | Identify article, product and list fields using page-specific extraction schemas. |
| [Tavily](https://www.tavily.com/) | Search and extract | Find sources with Search, then use Extract for known URLs or Crawl for a site. |
| [ScrapeGraphAI API](https://scrapegraphai.com/) | Extraction API | Send prompts and URLs to the hosted extraction API and retrieve structured results. |
| [Crawlbase](https://crawlbase.com/) | Crawl API | Collect JavaScript-rendered pages and deliver crawl results through asynchronous jobs. |
| [Gaffa](https://gaffa.dev/) | Browser steps | Request browser actions and return HTML, Markdown, structured fields or screenshots. |
| [GcrawlAI](https://gcrawlai.com/) | Crawl API | Turn pages and crawls into Markdown or structured JSON for indexing. |
| [HasData](https://hasdata.com/) | Extraction API | Request a page as JSON or Markdown or configure a recurring scraper job. |
| [Nimble](https://www.nimbleway.com/) | Search and extract | Find ranked pages through Search and request structured web records through Extract. |
| [Olostep](https://www.olostep.com/) | Extraction API | Retrieve a page in Markdown or HTML and optionally capture its visual appearance. |
| [Parse (parse.bot)](https://parse.bot/) | Extraction API | Web extraction API winding down. The operator says existing credits work until January 15, 2027. |
| [Scrape.do](https://scrape.do/) | Extraction API | Choose a general page request or a ready-made endpoint with a parsed JSON response. |
| [ScrapeBadger](https://scrapebadger.com/) | Extraction API | Use dedicated endpoints to request JSON records for search results and commerce pages. |
| [ScraperAPI](https://www.scraperapi.com/) | Extraction API | Submit asynchronous page requests or use structured endpoints for supported sites. |
| [Scrapfly](https://scrapfly.io/) | Extraction API | Collect page content, extract structured fields and request separate full-page captures. |
| [ScrapingAnt](https://scrapingant.com/) | Extraction API | Render a URL with a browser and return the page in Markdown or JSON. |
| [ScrapingBee](https://www.scrapingbee.com/) | Extraction API | Return HTML or Markdown, select elements or request structured fields with AI extraction. |
| [Scrapingdog](https://www.scrapingdog.com/) | Extraction API | Use a general scraping endpoint or request parsed JSON from a specialized endpoint. |
| [Spider Cloud](https://spider.cloud/) | Crawl API | Read one page or crawl linked pages as Markdown or JSON for indexing. |
| [WebCrawlerAPI](https://webcrawlerapi.com/) | Crawl API | Collect documentation sites as Markdown for retrieval systems and knowledge bases. |
| [WebScrapingAPI](https://www.webscrapingapi.com/) | Extraction API | Choose between page rendering, search results and marketplace records. |
| [ZenRows](https://www.zenrows.com/) | Extraction API | Fetch pages as Markdown, submit a batch of URLs or monitor changes over time. |
