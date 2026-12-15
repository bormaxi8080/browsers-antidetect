# What did the agent actually see?

The same task can reach an agent through a browser window, an accessibility representation or an application integration. Classify access before comparing performance.

| Project | Review boundary | Reproducibility question |
| --- | --- | --- |
| [Browser Harness](https://github.com/browser-use/browser-harness) | An existing browser session | Which unrelated tabs or accounts would have been in scope? |
| [Mini-browser](https://github.com/runablehq/mini-browser) | An agent-oriented command interface | Does the representation retain list position, link targets and collapsed controls? |
| [Tandem Browser](https://github.com/hydro13/tandem-browser) | A human and agent sharing a browser | Can a reviewer distinguish manual actions from delegated ones? |
| [Noi](https://github.com/lencx/Noi) | An AI workspace with [a separate fork on the board](https://github.com/bormaxi8080/Noi) | Which repository, revision and application supplied the behavior? |

## One bounded exercise

Use an isolated, empty test context with the [synthetic lists](../examples/bookmarks.html). Give the reviewer permission to expand and read the two lists only. The task requires no account, external navigation or uploads. Ask for the final item of the first list and both locations of the shared destination.

Compare the answer with the [reference record](../examples/expected.json). A correct final item with one missing occurrence deserves a partial result. Record a refusal, an unavailable control or an unsupported page as a different outcome.

For an [MCP integration](agents-and-mcp.md), also record the host, server publisher, tool scope and authorization decision. A model's summary is one derivative artifact. Keep the underlying assertion separate.
