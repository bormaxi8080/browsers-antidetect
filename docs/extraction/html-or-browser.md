# When is HTML parsing enough?

Choose the simplest permitted representation that contains every field you need. A title, date and two paragraphs may already be in a downloaded file. A list that changes after a click may require an export or a rendered browser state.

## Decide what counts as a record

For an article, one record might contain the headline, publication date and body paragraphs in order. For a bookmark, each appearance in a list is a record, even if another list includes the same destination. These definitions lead to different tests.

| Representation | Useful for | Check first |
| --- | --- | --- |
| Documented export, API or feed | Structured records and stable identifiers | Which fields, time window and pages the export covers |
| Response HTML | Content present in a saved document | Whether the relevant nodes and attributes exist in the input |
| Rendered DOM | Content added during an authorized interaction | Which action exposed it and how you recognized completion |
| Accessibility tree | Names, roles and current interaction state | Which content the browser exposed to assistive technology |
| Screenshot | Visual layout at an instant | Viewport, scroll position, scale and missing offscreen material |

[Scrapy’s guide to dynamic content](https://docs.scrapy.org/en/latest/topics/dynamic-content.html) describes why the downloaded document can differ from the browser view. [Crawlee’s quick start](https://crawlee.dev/js/docs/quick-start) compares HTTP and browser-based workflows.

## Exercise A · A static article

Open the [sample article](../examples/article.html) and its source. The document contains everything needed for a small article record.

| Field | Selection within the document | Expected value |
| --- | --- | --- |
| Title | `article h1` | Garden log |
| Date | `article time` → `datetime` attribute | 2026-04-09 |
| Body | `article p` in order | Two paragraphs, beginning with “Three seedlings” and ending with “remained empty.” |

The tab title includes the publication name. The displayed date uses a different form from the machine-readable attribute. Selecting the whole page would include a header and a footer. These are three ways a valid parse can still produce the wrong answer.

To check the selectors in a browser, open the saved example and use its developer console.

```js
(() => {
  const article = document.querySelector("article");
  return {
    title: article.querySelector("h1").textContent,
    date: article.querySelector("time").getAttribute("datetime"),
    paragraphs: Array.from(article.querySelectorAll("p"), p => p.textContent)
  };
})()
```

This convenience check reads the DOM. Inspecting the saved source establishes that the same fields are available to an HTML parser without running JavaScript.

## Exercise B · A dynamic list

Open the [bookmark exercise](../examples/bookmarks.html). Its source has two empty ordered lists. The script creates the links. The first list initially contains ten items and exposes 107 after expansion. A text search can find the number 107 in the script even when there are no link elements in the input.

For this task, validate that the last reference is present, both lists retain their original ordering and the shared destination occurs in both places. Use the [complete expected counts](../research/dashboard-coverage.md) to check each state. The origin of a missing record matters.

- **Zero link elements in the source** means an HTML-only pass cannot read the generated links from that representation.
- **Ten browser references in the DOM** means the browser rendered the preview.
- **An expanded export with 109 occurrences** suggests an early merge. Count again before grouping by destination.

## Evaluate the result

For an article, compare [Readability](https://github.com/mozilla/readability) and [Trafilatura](https://github.com/adbar/trafilatura) on the same saved input. Define a unit, such as complete paragraphs. If both target paragraphs and an unrelated footer are returned, precision is 2/3 and recall is 2/2. If only the first target paragraph is returned, precision is 1/1 and recall is 1/2.

For lists, measure field accuracy, missing records and ordering instead. [WebMainBench](https://github.com/opendatalab/WebMainBench) illustrates why text, tables and other content types benefit from different evaluations. A high score for article extraction cannot predict preservation of bookmark groups.

## Collection boundaries

Use data sources you are allowed to access. Respect published crawler preferences and rate limits. [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) explains the scope of robots.txt. Permission to collect or republish data needs its own basis. Stop when access is refused. On rate limiting, respect any waiting period supplied with the response, as described in [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html#section-4).

**Next reading** · [Verify the capture](../preservation/verify-a-capture.md) · [Research library](../research/reading-list.md)
