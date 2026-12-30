# Choosing an HTML parser

A parser consumes the document you give it. The [article](../examples/article.html) contains a title in the page head and a separate heading inside the article. Establish which one belongs in the result before comparing libraries.

| Library | Suitable task | Reproducibility detail |
| --- | --- | --- |
| [Python HTMLParser](https://docs.python.org/3/library/html.parser.html) | Small event-driven exercise | State which tag boundaries and error cases the example handles. |
| [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) | Navigating a parsed HTML tree | Name the parser backend. Recovered trees can differ on broken markup. |
| [lxml](https://lxml.de/parsing.html) | HTML or XML trees and XPath selection | Record HTML versus XML mode, encoding and recovery policy. |
| [Cheerio](https://cheerio.js.org/docs/basics/loading/) | HTML or XML processing in JavaScript | Specify document versus fragment input and loading options. |

## Recovering malformed HTML

Can the same selector match a different number of elements after parsing? On December 30, 2026 we ran six parser configurations against this one document. Each probe supplied UTF-8 text or UTF-8 input bytes. The fixture contains a misplaced element in a table and overlapping formatting tags.

```html
<main><table><div>outside?</div><tr><td>Café &amp; 東京</table><p><b><i>A</b>B</i></p></main>
```

| Parser and version | Language | Selector support | `table > div` | `table > tbody` | `p i` | License |
| --- | --- | --- | ---: | ---: | ---: | --- |
| [selectolax 1.0.2](https://selectolax.readthedocs.io/en/latest/) · Lexbor | Python | CSS | 0 | 1 | 2 | MIT |
| [Parsel 1.12.1](https://parsel.readthedocs.io/en/latest/) · lxml 6.2.1 | Python | CSS, XPath | 1 | 0 | 1 | BSD-3-Clause |
| [jsoup 1.24.1](https://jsoup.org/) | Java | CSS, XPath | 0 | 1 | 2 | MIT |
| [Nokogiri 1.13.8](https://nokogiri.org/) · HTML4 | Ruby | CSS, XPath | 1 | 0 | 1 | MIT |
| [Nokogiri 1.13.8](https://nokogiri.org/) · HTML5 | Ruby | CSS, XPath | 0 | 1 | 2 | MIT |
| [goquery 1.14.0](https://pkg.go.dev/github.com/PuerkitoBio/goquery) · net/html | Go | CSS via Cascadia | 0 | 1 | 2 | BSD-3-Clause |

All six returned **Café & 東京** from the first cell. Four inserted a table body, moved the div outside the table and produced two italic elements. Even within Nokogiri, changing the parser changed all three counts. Record the backend alongside any selector used as evidence.

[Reproduce the comparison](https://github.com/bormaxi8080/browsers-antidetect/tree/main/reports/parser-recovery). The counts describe this input and these versions. We supplied a known encoding and did not test charset detection. Decode other encodings before passing HTML to goquery. The license column describes the named projects. Dependencies can have separate notices.

## Run the example offline

From a checkout, run the [companion script](../examples/extract_article.py) with Python 3.12. It reads only the neighboring HTML file and writes JSON to standard output.

```sh
python3 docs/examples/extract_article.py
python3 -m unittest discover -s tests -p test_extraction.py
```

Compare all three fields with the [expected record](content.md). The example retains repeated paragraphs and decodes character references. It rejects missing dates and multiple articles. It assumes a small, well-formed document with one article. General HTML recovery and script execution lie outside the example.

Try the [bookmark exercise](html-or-browser.md) next. Its list entries are constructed after loading. Changing the parser cannot turn the original empty list elements into rendered records.
