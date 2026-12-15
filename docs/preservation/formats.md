# What can each file prove?

Keep the captured input and any derived records distinguishable. A later reviewer may want to re-run an extraction with a corrected field definition.

| Format | What it can preserve | What to check |
| --- | --- | --- |
| [HTML](https://html.spec.whatwg.org/) | Markup from a response or a serialized document | Label the source and state. Scripts can change the visible view after loading. |
| [HAR](https://developer.chrome.com/docs/devtools/network/reference/) | Network entries, timings and selected request and response details | Check the capture interval, body availability and redaction. A HAR can expose sensitive URLs or payloads. |
| [WARC 1.1](https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/) | A sequence of records such as requests, responses and metadata | Identify which resources and capture times belong to the observation. |
| [WACZ 1.2.0](https://specs.webrecorder.net/wacz/1.2.0/) | Web archive data, indexes and metadata in a portable package | Verify package integrity and independently check the relevant page on replay. |
| [JSON](https://www.rfc-editor.org/rfc/rfc8259.html) | Fields and ordered arrays of records | Define units, missing values, duplicates and ordering. Store repeated observations in an array. |
| [Markdown](https://spec.commonmark.org/) | An annotated narrative and links to evidence | Record transformations that omitted interactive controls, layout or metadata. |

## A small review bundle

The [original HTML](../examples/bookmarks.html) lets a reviewer rebuild two page states. The [expected JSON](../examples/expected.json) describes the differences. The [review procedure](evidence.md) states how to interpret a mismatch. The exercise requires no network log or third-party service.

For a real collection, keep original artifacts in approved storage. Give each derivative a parent identifier and record transformations, including redactions. Recompute the file digest for each derivative. Review URLs, form data, headers, embedded content and screenshots before sharing anything.

[Archive options](archiving.md) · [Inspect a replay](verify-a-capture.md)
