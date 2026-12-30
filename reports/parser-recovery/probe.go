package main

import (
	"fmt"
	"os"

	"github.com/PuerkitoBio/goquery"
)

func main() {
	doc, err := goquery.NewDocumentFromReader(os.Stdin)
	if err != nil {
		panic(err)
	}
	fmt.Println("goquery", doc.Find("table > div").Length(), doc.Find("table > tbody").Length(),
		doc.Find("p i").Length(), doc.Find("td").First().Text())
}
