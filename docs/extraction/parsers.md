# Choosing an HTML parser

A parser consumes the document you give it. The [article](../examples/article.html) contains a title in the page head and a separate heading inside the article. Establish which one belongs in the result before comparing libraries.

| Library | Suitable task | Reproducibility detail |
| --- | --- | --- |
| [Python HTMLParser](https://docs.python.org/3/library/html.parser.html) | Small event-driven exercise | State which tag boundaries and error cases the example handles. |
| [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) | Navigating a parsed HTML tree | Name the parser backend. Recovered trees can differ on broken markup. |
| [lxml](https://lxml.de/parsing.html) | HTML or XML trees and XPath selection | Record HTML versus XML mode, encoding and recovery policy. |
| [Cheerio](https://cheerio.js.org/docs/basics/loading/) | HTML or XML processing in JavaScript | Specify document versus fragment input and loading options. |

## Run the example offline

From a checkout, run the [companion script](../examples/extract_article.py) with Python 3.12. It reads only the neighboring HTML file and writes JSON to standard output.

```sh
python3 docs/examples/extract_article.py
python3 -m unittest discover -s tests -p test_extraction.py
```

Compare all three fields with the [expected record](content.md). The example retains repeated paragraphs and decodes character references. It rejects missing dates and multiple articles. It assumes a small, well-formed document with one article. General HTML recovery and script execution lie outside the example.

Try the [bookmark exercise](html-or-browser.md) next. Its list entries are constructed after loading. Changing the parser cannot turn the original empty list elements into rendered records.
