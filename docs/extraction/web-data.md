# Visual extraction and web data APIs

Choose a workflow by deciding what one output row represents. A visual task can repeat clicks across a list. An extraction endpoint can return fields for a known URL. Search introduces a separate decision about which pages to include.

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
