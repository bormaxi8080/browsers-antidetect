# Engines, products and builds

“Tested in Chromium” is useful until a reader needs to reproduce a problem in a particular version of Chrome or Edge. Record the executable you ran and the environment it ran in. Use engine names to organize comparisons.

**Look up a test environment** · [Browser directory](directory.md) · [Release histories](releases.md) · [Official engine manuals](engine-documentation.md)

## Start with the right layer

| Layer | Example | What it tells a reviewer |
| --- | --- | --- |
| Rendering engine | Blink, Gecko, WebKit | Which implementation family processed web content |
| Browser project or distribution | Chromium, Firefox, Safari | Which application integrated that engine |
| Release or build | Stable channel, a numbered release, a bundled revision | Which implementation was available at test time |
| Platform | OS version, desktop or mobile, hardware or emulator | Which system services and environment were in use |
| Controller | Playwright, Puppeteer, Selenium | Which library requested actions and observed results |
| Protocol | WebDriver, WebDriver BiDi, Chrome DevTools Protocol | How a client communicated with a supported browser or driver |

The layers have different release schedules. A library version can identify a default browser revision, but a run may use a separately installed product. Save both identifiers when they are available.

## Three engine families

| Family | Starting point | Limit of the inference |
| --- | --- | --- |
| Blink | [Chromium’s Blink documentation](https://www.chromium.org/blink/) describes the rendering engine used by Chromium. | A Chromium test does not establish a branded product’s policies, bundled features or version. |
| Gecko | [Mozilla’s Gecko overview](https://source.firefox.dev/docs/overview/gecko.html) describes components of the Firefox platform. | A Firefox result needs a channel, build and settings before it can be compared with a derivative. |
| WebKit | [The WebKit project](https://webkit.org/project/) describes an engine that multiple applications integrate. | A WebKit port and a particular Safari release are different test environments. |

[Blood Browser](https://bloodbrowser.context.dev/) is an independent headless browser written in Blood. Its [repository](https://github.com/context-dot-dev/blood-browser) documents Linux and macOS builds and an experimental Windows x64 CLI. The project supports Playwright and Puppeteer over CDP, Selenium over WebDriver and an MCP server. A working connection alone cannot establish Chrome compatibility. Check the [support matrix](https://github.com/context-dot-dev/blood-browser/blob/main/docs/SUPPORT.md) and [conformance results](https://github.com/context-dot-dev/blood-browser/blob/main/docs/CONFORMANCE.md) for the behavior under study. For example, compare the exported Markdown and a screenshot separately when a task depends on both text and layout.

Record an independent runtime under its own name. For instance, [Lightpanda](https://github.com/lightpanda-io/browser) describes an independent headless implementation and [ROM](https://github.com/Rxflex/rom) describes a browser-like runtime. Compare the behavior a workload requires before accepting a speed or compatibility claim.

## Why an old comparison may expire

Consider the phrase “headless Chrome”. Chrome 112 introduced a unified architecture for headless and visible operation. From Chrome 132, the old implementation was available separately as `chrome-headless-shell`. [Chrome’s mode history](https://developer.chrome.com/docs/automation-and-testing/headless) explains the change.

Two reports can both say *headless* and refer to different programs. A useful report names the binary, mode, version and run date. If a historical report lacks that information, preserve it as an observation of uncertain scope.

## Find a relevant test

1. Use [Browserslist](https://github.com/browserslist/browserslist) to describe the target versions of a project.
2. Look up the feature in [MDN browser compatibility data](https://github.com/mdn/browser-compat-data). Read any implementation notes and version qualifiers.
3. Search [web-platform-tests](https://github.com/web-platform-tests/wpt) for a focused test. Check the exact assertion before using its result to explain a user-visible failure.
4. Repeat the relevant behavior in the product and OS that matter to the reader.

For example, a site might display a date correctly but provide no machine-readable value for it. A compatibility table can tell you whether a browser implements the time element. Only the page itself can tell you whether the author supplied the expected value. Try the [static article](../examples/article.html) and inspect its date.

**Next reading** · [What a WebKit test says about Safari](../automation/webkit-and-safari.md) · [Field guide index](../index.md)
