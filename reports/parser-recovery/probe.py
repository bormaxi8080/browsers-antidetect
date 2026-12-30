"""Print matching node counts and decoded text from the shared local input."""
from pathlib import Path

from parsel import Selector
from selectolax.lexbor import LexborHTMLParser

source = Path(__file__).with_name("sample.txt").read_text(encoding="utf-8")
lexbor = LexborHTMLParser(source)
parsel = Selector(text=source, type="html")
queries = ("table > div", "table > tbody", "p i")
print("selectolax", *(len(lexbor.css(q)) for q in queries), lexbor.css_first("td").text())
print("Parsel", *(len(parsel.css(q)) for q in queries), parsel.xpath("string(//td)").get())
