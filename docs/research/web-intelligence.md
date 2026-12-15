# When did a published claim change?

A historical research note needs the text, the time evidence and the uncertainty between observations. Begin with publisher records. The [MediaWiki comparison interface](https://www.mediawiki.org/wiki/API%3ACompare/en) illustrates explicit revisions. External snapshots can supply a second timeline.

## Four times worth preserving

| Timestamp | Origin | What it can establish |
| --- | --- | --- |
| Publication or edit date | Publisher page or revision history | What the publisher asserted for that version |
| Last modified | [HTTP metadata](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Last-Modified) | The server's estimate for the selected representation |
| Capture time | Archive record, including [Memento datetime](https://www.rfc-editor.org/info/rfc7089/) where supported | When a historical representation was recorded |
| Review time | Your own UTC note | When a reviewer inspected it |

## Worked interval

A fictional publisher's page says “April” at 10:00 UTC on 1 March. A snapshot at 15:00 on 4 March says “May”. A 2 March capture contains an error page. Report the change between the two comparable observations. The error page neither proves removal nor narrows that interval. A change could also have been reverted and repeated.

1. Capture a short passage with its heading and date label. Preserve the original and archived URLs, including the final destination of any redirect.
2. Check language, layout, page state and whether a replay fetched any live content. Record an incomplete capture explicitly. The [Library of Congress](https://www.loc.gov/programs/web-archiving/for-researchers/) discusses limits of collection and access.
3. Compare the same passage across snapshots. Treat an archived shell, an image and a revision diff as different evidence.
4. Complete the [report template](report-template.md) and preserve the [derivation record](provenance.md).

[Web archiving](../preservation/archiving.md) · [Change monitoring](../preservation/monitoring.md) · [Extension provenance](extension-review.md)
