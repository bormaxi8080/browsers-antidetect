# Did the extractor preserve the article?

The [sample article](../examples/article.html) has two plausible titles. The browser tab says **Field notes | Example Journal**. The article heading says **Garden log**. An extractor can return valid text from the wrong part of the page.

## Write the expected record first

```json
{
  "title": "Garden log",
  "date": "2026-04-09",
  "paragraphs": [
    "Three seedlings appeared on Tuesday.",
    "The north tray remained empty."
  ]
}
```

Take the heading from the article, the date from the time element's machine-readable attribute and the paragraphs in document order. Keep the visible date separately if the study concerns presentation. The journal header and the practice notice in the footer are outside the article.

## Compare approaches

| Source | Question for a trial |
| --- | --- |
| [Mozilla Readability](https://github.com/mozilla/readability) | Does the article detector accept a very short post? Does it select the heading or tab title? |
| [Trafilatura](https://github.com/adbar/trafilatura) | Do metadata and main text survive the chosen output format? |
| [Xberg](https://github.com/xberg-io/xberg) | Does a common document pipeline preserve the fields you need from HTML? |
| [WebMainBench](https://github.com/opendatalab/WebMainBench) | How closely do the benchmark's documents, labels and scoring match your material? |

Record each tool version, its settings and its raw output. Score title, date, ordered paragraphs and unrelated text separately. An empty result on a short article is worth recording. Do not silently replace it with output from a fallback parser.

## Try a different kind of page

Repeat the exercise on the [bookmark page](../examples/bookmarks.html). Here the links are the subject of the study. A reader mode that removes navigation may discard the entire dataset. Switch to [list-level checks](../research/dashboard-coverage.md) before comparing tools.

[Choose the input](html-or-browser.md) · [Extraction ecosystem](ecosystem.md) · [Preserve outputs](../preservation/formats.md)
