# Does a Playwright WebKit test prove Safari compatibility?

**No.** A passing test establishes that the tested WebKit build satisfied a particular assertion. To make a claim about a Safari release, repeat the relevant test in that release on the target OS.

[Playwright’s browser guide](https://playwright.dev/docs/browsers) explains how it distributes patched builds and why its WebKit target differs from branded Safari. Even a project named *Desktop Safari* may use a device preset with Playwright WebKit. Record the actual product behind the project name.

Use the [release directory](../browsers/releases.md) for version evidence and the [engine manuals](../browsers/engine-documentation.md) to distinguish the WebKit port from the host application.

## Choose a control path

| Question | Useful starting point | Record in the report |
| --- | --- | --- |
| Does the same interaction work across Chromium, Firefox and WebKit builds? | [Playwright](https://playwright.dev/docs/browsers) | Library version, selected binary, revision, platform and mode |
| Is the issue reproducible in a shipped Safari release? | [Apple’s Safari WebDriver documentation](https://developer.apple.com/documentation/webkit/testing-with-webdriver-in-safari) or a manual Safari run | Safari and macOS versions, input and observed behavior |
| Which protocol controlled Chrome or Firefox? | [Puppeteer’s FAQ](https://pptr.dev/faq) | The configured protocol. Puppeteer documents CDP as its default for Chrome and BiDi for Firefox. |
| Which driver events were available? | [Selenium’s BiDi guide](https://www.selenium.dev/documentation/webdriver/bidi/) and the [W3C WebDriver BiDi draft](https://www.w3.org/TR/webdriver-bidi/) | Browser, driver, client binding and supported feature. A draft can describe features that a release lacks. |

Classic WebDriver handles commands and responses. WebDriver BiDi also supports events arriving from the browser. The Chrome DevTools Protocol (CDP) exposes Chromium debugging facilities. Choose the interface for the behavior under test and confirm support for the exact feature you need.

## A narrow comparison anyone can review

Use the [bookmark exercise](../examples/bookmarks.html) with a clean session in each target. On GitHub, download the file first. Keep the same input for every trial. The test requires no external account.

| Step | Expected observation |
| --- | --- |
| Open the example with JavaScript enabled | Browser references contains 10 links, Reading list contains 3 |
| Activate “Show 97 more” | The first list contains 107 links and the button reports an expanded state |
| Check the last item | Its accessible name is “Reference 107” |
| Activate “Show less” | The first list returns to 10 links and the second still has 3 |

These are expected outcomes for a fixture. A report should fill in actual results separately. If a comparison fails, identify whether the problem concerns the DOM, accessibility tree, visible pixels or the automation library. A screenshot alone cannot confirm the accessible name.

### Reporting example

Suppose the WebKit run observed all four expected states and nobody ran Safari. The report could read as follows.

> The bundled WebKit build passed the four bookmark checks. Safari coverage is unknown. This run did not evaluate touch interaction, screen reader speech or other pages.

For a real run, add the browser build, OS, controller version, mode, date, fixture revision and observed counts. Include any blocked or skipped steps.

## When an agent is involved

[Microsoft’s Playwright MCP](https://github.com/microsoft/playwright-mcp) describes a structured accessibility representation of pages. A screenshot-driven agent can observe a different subset of the same page. Record what the agent was shown, what it was allowed to do and which state it reached. Use a fresh session with synthetic data for the exercise.

Keep project identities straight. [ExecuteAutomation’s MCP server](https://github.com/executeautomation/mcp-playwright) is a separate implementation. The archived [Browserbase MCP example](https://github.com/browserbase/mcp-server-browserbase) explicitly describes itself as historical. A shared protocol name provides little evidence about maintenance or feature parity.

**Next reading** · [The original coverage case](../research/dashboard-coverage.md) · [How to verify a capture](../preservation/verify-a-capture.md)
