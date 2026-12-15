# What is the source of each row?

A search result, a page observation, a generated summary and a workflow event can all be represented as JSON. Preserve their origin before combining them.

| Source or layer | Output | Question before reuse |
| --- | --- | --- |
| [SearchApi](https://www.searchapi.io/docs/google) | Search result fields | Was the passage a snippet or text from the destination? |
| [Thunderbit](https://thunderbit.com/blog/scraping-content-from-other-websites) | Vendor-described browser and cloud extraction | Which environment processed the page and what did it retain? |
| [Scrapy, Crawlee and Colly](ecosystem.md) | Application-selected crawl and extraction records | Which permitted documents, encodings and stopping conditions defined the sample? |
| [Readability and Trafilatura](content.md) | Selected main content | Which bylines, tables or captions were lost? |
| [Zapier](https://help.zapier.com/hc/en-us/articles/22234847450893-Classic-Zaps-quick-start-guide) | A trigger and its downstream actions | Did a retry duplicate an observation or deliver the same event twice? |

## Join without overwriting

Give the source observation an ID and capture date. Give derived text a separate ID and refer back to its input. If a snippet uses an older title, preserve the difference and both observation times. Review the underlying permitted document before attributing a claim to its publisher.

[Parser exercise](parsers.md) · [Data quality](data-quality.md) · [Agent observations](../automation/agent-review.md)
