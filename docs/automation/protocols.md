# WebDriver, BiDi, CDP and MCP

A protocol names a boundary between components. A report that says “tested through MCP” leaves the responsible browser, controller and assertion unspecified.

| Interface | Boundary | What to verify |
| --- | --- | --- |
| [WebDriver Classic](https://www.w3.org/TR/webdriver2/) | A client issues commands to a remote end operating a browser session. | Which driver and browser implemented the command? |
| [WebDriver BiDi](https://www.w3.org/TR/webdriver-bidi/) | A bidirectional connection supports commands and browser events. | Does the driver and client binding support the specific event? Check [Selenium’s implementation notes](https://www.selenium.dev/documentation/webdriver/bidi/). |
| [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/) | A client uses debugging domains exposed by a supporting browser. | Which protocol revision and browser build supplied the data? |
| [Model Context Protocol](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) | A host connects to a server offering capabilities such as tools. Browser control is one possible tool. | What does the server expose, what permissions did it receive and which controller did it use? |

References reviewed 15 December 2026. Specifications and implementation support can evolve at different rates.

[CDP](../research/glossary.md#cdp) · [BiDi](../research/glossary.md#bidi) · [Browser context](../research/glossary.md#browser-context)

## Trace a single observation

Consider a hypothetical assistant reading a list through an MCP server.

```text
Assistant host → MCP server → automation library → browser → document
```

The server may return an accessibility snapshot while the browser holds a full DOM. The host may summarize the snapshot again. If the report shows ten records, check the page state, the returned representation and the final summary separately. The [dashboard case](../research/dashboard-coverage.md) shows how ten perfectly valid rows can describe a preview.

A second case is a test using [Puppeteer](https://pptr.dev/faq). Its documented Chrome and Firefox defaults differ, so “Puppeteer test” alone cannot identify the protocol. Preserve the library version, selected protocol and observed event with the result. If the underlying interface was hidden by a provider, mark it unknown.

## Keep comparisons interpretable

To compare two controllers, hold the browser build, fixture revision, test state and assertion constant. To compare browsers, keep the interaction and outcome fixed and document unavoidable protocol differences. For an assertion about visible layout, include a viewport and a screenshot. For an assertion about accessible names, preserve the relevant semantic observation.

[Framework comparison](frameworks.md) · [Engine manuals](../browsers/engine-documentation.md)
