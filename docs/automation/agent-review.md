# What did the agent actually see?

The same task can reach an agent through a browser window, an accessibility representation or an application integration. Classify access before comparing performance.

| Project | Review boundary | Reproducibility question |
| --- | --- | --- |
| [Browser Harness](https://github.com/browser-use/browser-harness) | Python helpers for an existing Chrome session | Which unrelated tabs or accounts would have been in scope? |
| [Browser Harness JS](https://github.com/browser-use/browser-harness-js) | Typed JavaScript and TypeScript calls to the Chrome DevTools Protocol | Which actions came from the model and which came from the bridge? |
| [Mini-browser](https://github.com/runablehq/mini-browser) | An agent-oriented command interface | Does the representation retain list position, link targets and collapsed controls? |
| [Tandem Browser](https://github.com/hydro13/tandem-browser) | A human and agent sharing a browser | Can a reviewer distinguish manual actions from delegated ones? |
| [Noi](https://github.com/lencx/Noi) | An AI workspace with [a separate fork on the board](https://github.com/bormaxi8080/Noi) | Which repository, revision and application supplied the behavior? |

## Which Browser Harness did you evaluate?

The two repositories have different interfaces. As of 16 December 2026, the maintainers keep Browser Harness JS as a reference for the JavaScript and TypeScript bridge. They recommend [Browser Use](https://github.com/browser-use/browser-use) for new projects. The Python project supplies the underlying engine.

The JS repository describes the harness as “self-healing”. To evaluate that claim, record the repository revision, model and task. If the first attempt fails, note what changed before the retry and whether a person intervened. A successful retry alone cannot establish which component recovered.

## AI browser agents and infrastructure

A local agent can use a remote browser. A hosted browser may be driven by a local script. Record where the agent runs, where the browser runs and who receives the observations. The December 30, 2026 review covers published documentation only.

| Tool | Execution and scope | Question for a deployment |
| --- | --- | --- |
| [Browser Use](https://browser-use.com/) · [Documentation](https://docs.browser-use.com/open-source/introduction) | The Python agent uses Browser Harness helpers and the Chrome DevTools Protocol. It can run with a local browser or a managed session. | Which page observations reach the selected model provider? |
| [Browser Use Cloud](https://cloud.browser-use.com/) · [Documentation](https://docs.browser-use.com/cloud/quickstart) | Managed Chrome sessions and hosted agent tasks. A reusable profile can carry cookies and local storage between sessions. | When are task outputs and profile snapshots deleted? |
| [Stagehand](https://www.stagehand.dev/) · [Documentation](https://docs.stagehand.dev/v4/configuration/browser) | An SDK for browser agents that supports local execution, a connected Chromium browser or Browserbase sessions. | Which observations leave the local browser when a model is called? |
| [Notte](https://www.notte.cc/) · [Documentation](https://docs.notte.cc/docs/sessions) | A browser automation framework with local sessions and a hosted platform. Agents and Playwright scripts can operate on the same session. | Who can access session recordings, files and saved profiles? |
| [ClawEngine.ai](https://clawengine.ai/) · [Documentation](https://clawengine.ai/openclaw-browser) | Managed OpenClaw hosting with a headless browser tool for team tasks. The hosted instance uses a separate profile and a managed download folder. | How are browser downloads separated across team members and backups? |

### Reading agent relationships

- [Browser Use](https://github.com/browser-use/browser-use) uses Browser Harness helpers. The [JavaScript bridge](https://github.com/browser-use/browser-harness-js) remains a reference and points new work to Browser Use. The [cloud SDKs](https://github.com/browser-use/sdk) have a separate repository.
- [Stagehand](https://docs.stagehand.dev/v4/configuration/browser) supports local and hosted browsers. The [Browserbase MCP example](https://github.com/browserbase/mcp-server-browserbase) used both Stagehand and Browserbase. Its archive status applies to the example.
- [Notte](https://github.com/nottelabs/notte) documents a Playwright-based local framework. Its [Server Side Public License](https://github.com/nottelabs/notte/blob/main/LICENSE) covers the repository. Hosted session terms need a separate review.
- [ClawEngine](https://clawengine.ai/openclaw-browser) hosts OpenClaw. Its documentation lists Chromium among browser options. That list does not identify the binary deployed to a particular instance.

## One bounded exercise

Use an isolated, empty test context with the [synthetic lists](../examples/bookmarks.html). Give the reviewer permission to expand and read the two lists only. The task requires no account, external navigation or uploads. Ask for the final item of the first list and both locations of the shared destination.

Compare the answer with the [reference record](../examples/expected.json). A correct final item with one missing occurrence deserves a partial result. Record a refusal, an unavailable control or an unsupported page as a different outcome.

For an [MCP integration](agents-and-mcp.md), also record the host, server publisher, tool scope and authorization decision. A model's summary is one derivative artifact. Keep the underlying assertion separate.
