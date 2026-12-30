# Choosing a web extraction workflow

A crawler finds pages. A renderer constructs a page state. A parser identifies fields. A workflow service can schedule the whole process. Several projects span more than one role, so evaluate them against the output you actually need.

[Compare visual tasks and web data APIs](web-data.md) and check row coverage on a synthetic page.

[Choose an HTTP client and process JSON locally](http-data.md) before adding browser automation.

## Where each tool fits

| Task | Candidates and sources | What to verify |
| --- | --- | --- |
| Read a documented resource | [Requests](https://requests.readthedocs.io/en/latest/) for HTTP, [Pipet](https://github.com/bjesus/pipet) for small HTML or JSON transformations | Whether the permitted response includes every field and how text was decoded |
| Discover linked documents | [Scrapy](https://docs.scrapy.org/en/latest/topics/dynamic-content.html) in Python, [Colly](https://github.com/gocolly/colly) in Go | Allowed scope, visited pages, duplicates and stopping conditions |
| Compare HTML with rendered content | [Crawlee](https://crawlee.dev/js/docs/quick-start) offers HTTP and browser-backed crawlers. [Playwright](https://playwright.dev/docs/browsers) can exercise an interactive view. | Which page state supplied the records |
| Schedule and store work | [Apify](https://docs.apify.com/) hosts tasks and data. The [Crawlee repository](https://github.com/apify/crawlee) documents the open-source framework. | Which account owns inputs, runs, logs and retained results |
| Read a feed | [RSSHub](https://github.com/DIYgod/RSSHub) can generate feeds from other material. | Whether a feed came from the publisher or was derived, and how many earlier items are omitted |
| Extract main content | [Readability](https://github.com/mozilla/readability), [Trafilatura](https://github.com/adbar/trafilatura) and [Xberg](https://github.com/xberg-io/xberg) cover different document needs. | Whether dates, captions, tables and paragraph order survive |
| Produce model-ready text | [Firecrawl](https://github.com/firecrawl/firecrawl) and [Firecrawl Simple](https://github.com/devflowinc/firecrawl-simple) are separate projects with different feature sets. | Which implementation and output options produced the text |
| Interpret fields with a model | [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) combines language models and processing steps. | Whether each field is explicitly present in the source or inferred |
| Save a visual record | [ScrapeServ](https://github.com/goodreasonai/ScrapeServ) describes a self-hosted screenshot service. | Which viewport and scroll state were visible. A screenshot cannot prove record counts. |

## Crawling frameworks and components

These entries cover developer tools. Review the storage and rendering choices for each run. A repository license covers the named project. Hosted plans and dependencies can have separate terms.

| Project | Role | Deployment question |
| --- | --- | --- |
| [Crawl4AI](https://docs.crawl4ai.com/) · [Repository](https://github.com/unclecode/crawl4ai) | Python crawler for collecting pages and producing Markdown or structured records. This entry covers the repository, separate from the hosted API. | Which results are cached locally or passed to a configured model provider? |
| [Scrapling](https://scrapling.readthedocs.io/en/latest/) · [Repository](https://github.com/D4Vinci/Scrapling) | Python framework combining HTML selection, HTTP or browser fetching and concurrent spiders. | What session data and checkpoints remain after a spider stops? |
| [Crawlee for Python](https://crawlee.dev/python/) · [Repository](https://github.com/apify/crawlee-python) | Python implementation of Crawlee with HTTP and Playwright crawlers, request queues and dataset storage. | Which run data persists in the Python storage backend? |
| [DrissionPage](https://www.drissionpage.cn/) · [Repository](https://github.com/g1879/DrissionPage) | Python automation library for Chromium browsers and direct HTTP requests. Commercial use requires permission under the repository terms. | How is session data handled when switching between browser and HTTP modes? |
| [feapder](https://feapder.com/) · [Repository](https://github.com/Boris-code/feapder) | Python framework for single-process, distributed and batch crawling with task scheduling and deduplication. | Which fields reach shared queues and monitoring logs? |
| [scrapy-redis](https://scrapy-redis.readthedocs.io/en/latest/) · [Repository](https://github.com/rmax/scrapy-redis) | Redis components for distributing Scrapy requests among workers and detecting repeated requests. | Who can read queued requests and how long do completed runs remain in Redis? |

### Reading the project terms

[Crawl4AI](https://github.com/unclecode/crawl4ai/blob/main/LICENSE) appends a prominent attribution requirement to its Apache 2.0 text. [DrissionPage](https://github.com/g1879/DrissionPage/blob/master/LICENSE) requires separate authorization for commercial use. For feapder, compare the [repository text](https://github.com/Boris-code/feapder/blob/master/LICENSE) with the [package metadata](https://pypi.org/project/feapder/).

The [JavaScript](https://crawlee.dev/js/docs/quick-start) and [Python](https://crawlee.dev/python/docs/quick-start) implementations of Crawlee have separate repositories. Record the implementation and package version before comparing runs. For parser behavior, see the [malformed HTML comparison](parsers.md#recovering-malformed-html).

## A decision you can test

Take the [synthetic article](../examples/article.html) and the [bookmark page](../examples/bookmarks.html). For the article, retain its title, machine-readable date and body. For the bookmarks, retain the parent list, position, visible title and destination.

1. Inspect the saved HTML. The article has two body paragraphs. The bookmark page starts with empty lists in the source.
2. Compare the rendered bookmark preview and expanded state. Record the interaction and the last item before accepting the count.
3. Group by destination only after preserving occurrences. The expected expanded export contains 110 rows and 109 unique destinations.
4. Compare two outputs field by field. If an article extractor discards the navigation list, it may have succeeded at article extraction while failing the inventory task.

## Before collecting externally

Use a permitted export or published feed where available. Honor site terms, privacy constraints and [crawler preferences](https://www.rfc-editor.org/rfc/rfc9309.html). If access is denied, stop. Record omissions and rate limits explicitly. Keep fixtures and test records free of account details.

*Project descriptions reviewed 15 December 2026.* [Selector exercise](html-or-browser.md) · [Coverage case](../research/dashboard-coverage.md) · [Capture review](../preservation/verify-a-capture.md)
