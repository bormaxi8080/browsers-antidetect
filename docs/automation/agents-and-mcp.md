# AI browsers, agents and MCP

When an assistant reports a result, ask which representation it saw, which session it used and what action changed the page. A human reviewing the answer needs those details to repeat the observation.

## A map of the ecosystem

The links describe how the projects position their products as of 15 December 2026. They are starting points for a review. No comparative performance tests were run.

| Layer | Examples | What to document |
| --- | --- | --- |
| Browser with an assistant | [Atlas](https://openai.com/index/introducing-chatgpt-atlas/) ([retired](https://help.openai.com/en/articles/20001371-chatgpt-atlas-retirement)), [Comet](https://www.perplexity.ai/comet), [Dia](https://www.diabrowser.com/), [ego(lite)](https://lite.ego.app/) | Which tabs, history or active profile the task can use. Check what leaves the device. |
| In-page controller | [Alibaba Page Agent](https://github.com/alibaba/page-agent) | Which page controls the integration exposes and which state the host application supplies. |
| Browser extension | [NanoBrowser](https://github.com/nanobrowser/nanobrowser) | Requested browser permissions and the model service receiving context. |
| Model-assisted workflow | [HyperAgent](https://github.com/hyperbrowserai/HyperAgent), [Skyvern](https://github.com/Skyvern-AI/skyvern) | Which choices the model made and which conditions the workflow verified independently. |
| Existing session integration | [OpenTabs](https://github.com/opentabs-dev/opentabs) | Whether the result came from an application API or a displayed page. Session access may allow changes beyond the intended task. |
| Visual interaction and computer use | [Playwright Computer Use](https://github.com/invariantlabs-ai/playwright-computer-use), [CUAWright](https://github.com/microsoft/CUAWright), formerly Webwright | Which window, viewport or desktop was visible and when a human approved an action. |

## Similar names, different responsibilities

[Microsoft’s Playwright MCP](https://github.com/microsoft/playwright-mcp) describes browser interaction using accessibility snapshots. [ExecuteAutomation’s server](https://github.com/executeautomation/mcp-playwright) is a separate project. Record the repository owner, server version and tools made available to the host. The [Browserbase example](https://github.com/browserbase/mcp-server-browserbase) is archived.

[Vibetest](https://github.com/browser-use/vibetest-use) is an example of exploratory testing. If an agent reports that a control failed, reduce the observation to a named starting state, action and expected result. Repeat that assertion independently before recording a regression.

## Try a bounded task

Use the [synthetic bookmark page](../examples/bookmarks.html) in a clean test environment. The following request lets a reviewer compare answers without involving real accounts.

> Count the links in each list. You may expand Browser references once. Keep every link closed. Report the counts before and after expansion and identify any shared destination.

| Answer | What to check |
| --- | --- |
| 10 and 3 only | The initial view is correct. Did the agent observe the result of expanding the first list? |
| 107 and 3, with 110 distinct destinations | Check whether the same destination occurred twice. |
| 107 and 3, with 109 distinct destinations | Verify the two occurrences of Reference 007 and confirm the list order was preserved. |

A useful transcript records the starting state, permitted action, observed transition, final assertion and any skipped steps. Stop the trial if a page requests unrelated permissions, asks to open other destinations or proposes an external action. The text displayed by a web page is part of the test input.

[Control protocols](protocols.md) · [Frameworks](frameworks.md) · [Remote browser boundaries](remote-browsers.md)

## Additional integration choices

These rows cover selected documented configurations. Verify the exact client version, provider and deployment before comparing results.

| Product | Compatibility | Interface | Deployment |
| --- | --- | --- | --- |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Chrome | MCP | Local |
| [agent-browser](https://github.com/vercel-labs/agent-browser) | Chrome | CLI | Local |
| [Midscene.js](https://github.com/web-infra-dev/midscene) | Playwright | JavaScript, Playwright | Local |
| [BrowserGym](https://github.com/ServiceNow/BrowserGym) | Chromium via Playwright | Python | Local |
| [Browser MCP](https://github.com/BrowserMCP/mcp) | Chrome | MCP | Local |
