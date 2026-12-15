"""Extract the bundled, well-formed article fixture using the standard library."""

import json
from html.parser import HTMLParser
from pathlib import Path


class ArticleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.record = {"paragraphs": []}
        self.articles = 0
        self.inside = False
        self.field = None
        self.text = []

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self.articles += 1
            self.inside = True
        elif self.inside and tag == "time":
            if "date" in self.record:
                raise ValueError("Ambiguous date")
            self.record["date"] = dict(attrs).get("datetime")
        elif self.inside and tag in ("h1", "p"):
            if self.field or (tag == "h1" and "title" in self.record):
                raise ValueError("Ambiguous article structure")
            self.field = tag
            self.text = []

    def handle_data(self, data):
        if self.field:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "article":
            self.inside = False
        elif tag == self.field and self.inside:
            value = " ".join("".join(self.text).split())
            if tag == "h1":
                self.record["title"] = value
            else:
                self.record["paragraphs"].append(value)
            self.field = None


def extract(html):
    parser = ArticleParser()
    parser.feed(html)
    parser.close()
    result = parser.record
    if parser.articles != 1 or parser.inside or parser.field or not all(result.get(k) for k in ("date", "title", "paragraphs")):
        raise ValueError("Expected one complete article with a title, date and body")
    return result


if __name__ == "__main__":
    path = Path(__file__).with_name("article.html")
    print(json.dumps(extract(path.read_text(encoding="utf-8")), indent=2, ensure_ascii=False))
