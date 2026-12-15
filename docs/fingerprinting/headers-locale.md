# Product names, languages and clocks

A support report gives a browser family, a language and a local date. Which of these came from the server, the page or the reporter?

| Signal | Meaning | Limitation |
| --- | --- | --- |
| [User-Agent](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/User-Agent) | A request header describing software | Compatibility tokens and reduced version detail make exact build attribution uncertain. |
| [HTTP Client Hints](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Client_hints) | Negotiated request information | Availability can vary with browser support, origin, policy and request sequence. |
| [User-Agent Client Hints API](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent_Client_Hints_API) | A browser-side interface to related information | An unsupported interface is a separate outcome from an empty value. |
| [Language preferences](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/languages) | Ordered language preferences exposed to a page | A page can select a different translation if the preferred one is missing. |
| [Internationalization and time zone](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/resolvedOptions) | Resolved options used by a particular formatter | Application overrides and locale conventions affect display. A time zone alone cannot establish physical location. |

## A date that appears to move

A fictional event occurs at 00:15 UTC on 10 April. A viewer using a fixed UTC−04:00 offset sees 20:15 on 9 April. Both represent the same instant. Keep the original timestamp, the display zone and the rendered string. Contrast this with the [sample article](../examples/article.html), where the date alone supplies no time of day. Assigning midnight UTC would introduce information.

When two sources disagree, ask whether both describe the same response, the same formatter and the same version. [Interpret a study](reading-a-study.md) · [Web observations](web-observations.md)
