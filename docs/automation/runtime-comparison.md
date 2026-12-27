# Which part of the workflow needs a browser?

Start with the smallest observable result. A headline, a completed click, a saved export and a correctly replayed session each demand different evidence.

| Task | First choice | What to verify |
| --- | --- | --- |
| Recover an article from a fixed file | [HTML parser](../extraction/parsers.md) | Title, date and body order against the original |
| Check a state change on a local page | [Playwright, Puppeteer or Selenium](frameworks.md) | Target executable, controller version and the resulting state |
| Compare event delivery | [WebDriver, BiDi or CDP](protocols.md) | Which commands and events the specific implementation supports |
| Exercise a noninteractive test build | [Chrome headless documentation](https://developer.chrome.com/docs/automation-and-testing/headless) | Exact executable, browser generation, launch mode, fonts and viewport |
| Compare an alternative runtime | [Blood Browser, Lightpanda or ROM](../browsers/engines-and-products.md) | Which DOM, script and layout features the assertion needs |
| Review a hosted run | [Remote browser directory](remote-browsers.md) | Who owns the machine, session, logs and output |
| Evaluate an AI-assisted report | [Agent review](agent-review.md) | Input representation, authority and independent assertions |

## Reproduce a difference

Start from the [Puppeteer examples](https://github.com/puppeteer/examples) as historical examples. Check the [supported browser pairing](https://pptr.dev/supported-browsers) before applying their assumptions. Run the same [bookmark exercise](../examples/bookmarks.html) locally in the two environments being compared.

Record whether each run populated the initial list, expanded it, preserved the reading list and reached the final link. A runtime may populate the lists without painting the page. That is adequate for a count assertion and insufficient for a visual assertion. Report each result separately.

[Choose a source](../extraction/source-types.md) · [Check data quality](../extraction/data-quality.md)
