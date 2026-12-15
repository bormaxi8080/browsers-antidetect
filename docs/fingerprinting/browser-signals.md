# Browser signals and privacy tests

A request header describes what arrived at a server. A JavaScript API reports what the current page can access. A storage test asks whether data written earlier is available now. Identify the observer before comparing two results.

These references were reviewed on 15 December 2026. The [W3C fingerprinting guidance](https://www.w3.org/TR/fingerprinting-guidance/) distinguishes passive observation from active queries. The [W3C Privacy Principles](https://www.w3.org/TR/privacy-principles/) explain why the amount of information collected matters.

## Reading an API result

| Source | What it describes | What it cannot establish alone |
| --- | --- | --- |
| [User-Agent](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/User-Agent) | An HTTP header that can describe a client and platform, often with reduced detail. | The exact installed binary or patch version |
| [HTTP Client Hints](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Client_hints) and [User-Agent Client Hints API](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent_Client_Hints_API) | Information a supporting browser makes available to a server or page under the applicable policy. | Whether an absent value indicates unusual behavior |
| [Language preferences](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/languages) | The ordered language preferences exposed to the page. | A person’s nationality or physical location |
| [Internationalization settings](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/resolvedOptions) | Formatting choices resolved for a particular date formatter, including locale and time zone. | A device’s location or the user’s identity |
| [Viewport width](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerWidth) | The layout viewport in CSS pixels. | The physical monitor resolution |
| [Canvas](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API) and [WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API) | Drawing and graphics behavior in the current software and hardware environment. | A globally unique device or a specific person |
| [Web Audio](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) | Audio processing available to a web application. | The identity of the listener or the presence of a recording |
| [Permissions API](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API) | Permission state for supported features in the current context. | Whether a site actually used a feature |
| [State partitioning](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning) | How a browser can scope stored state to a top-level site. | Whether two visits are unlinkable through every other mechanism |

## Choose a test that answers the question

| Resource | Evidence it can supply | What to read before using a result |
| --- | --- | --- |
| [EFF Cover Your Tracks · methodology](https://coveryourtracks.eff.org/about) | An explanation of browser privacy tests and the comparison sample. | Who supplied the sample, which features were tested and how the result is expressed |
| [PrivacyTests.org](https://privacytests.org/) · [source](https://github.com/privacytests/privacytests) | Side-by-side results for particular browser versions and privacy tests. | Browser edition, date, default or private mode, and the assertion behind each cell |
| [Mozilla’s Firefox study](https://fingerprinting.study/) | Aggregate estimates of uniqueness in a defined Firefox population. | The modeled observer and population used for each estimate |
| [Web Platform Tests](https://wpt.fyi/results/) | Whether a browser build passed specific platform assertions. | The exact subtest, build, operating system and expected behavior |

A public diagnostic may receive information about the browser visiting it. Review its data policy before using it in a work profile. Prefer published methods and aggregate results when they answer the question.

## Example · Two windows, one browser

Imagine a report containing two viewport widths, 1280 and 960 CSS pixels. The same browser can produce both observations when someone resizes the window. Those observations describe two layouts. Counting them as two people would require evidence the measurements do not supply.

Likewise, a site can report different storage behavior in two contexts while a network observer reports the same TLS client family. Each observer describes a different layer. Keep those results in separate columns.

[Read a fingerprinting study](reading-a-study.md) · [Compare JA3 and JA4](ja3-ja4.md) · [Check profile boundaries](../antidetect/profile-boundaries.md)

[Explore the signal families](web-observations.md) · [Calculate distinctiveness](measurement.md)
