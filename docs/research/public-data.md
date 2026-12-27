# Which published data did you use?

The [W3C Data Catalog Vocabulary](https://www.w3.org/TR/vocab-dcat-3/) separates a dataset, its distributions and the service providing access. Preserve those distinctions when the same data appears in a table, a download and an API.

## Pick a source on purpose

| Representation | Useful property | Check before comparing |
| --- | --- | --- |
| Publisher download | A snapshot can be retained and hashed | Edition, license, delimiter, encoding and field definitions |
| Documented API | A defined query and response schema | Pagination, filters, default date range and total count semantics |
| Browser view | Visible labels, footnotes and interactions | Selected units, collapsed rows and rounding |
| [Public API Lists](https://github.com/public-api-lists/public-api-lists) | A discovery directory | Find the publisher's own documentation and access terms before relying on a listing. |

## What does a public Facebook viewer show?

[PeekVoya](https://peekvoya.com/) describes a free service for viewing public Facebook profiles, pages, posts, photos and Reels and downloading available videos without signing in or registering. Its [methodology](https://peekvoya.com/methodology) explains why the number of comments shown can be lower than the reported total. Record both counts and the observation time. Check the original source before drawing conclusions about missing material.

The label “Anonymous Facebook Viewer” refers to account-free browsing. The [lookup privacy notice](privacy-advisories.md#peekvoya) explains how a saved visitor ID can link requests. According to the [privacy policy](https://peekvoya.com/privacy), the browser sends the requested username or ID to a third-party lookup service and stores up to 30 recent searches locally. The service may cache responses. Account-free access does not guarantee anonymity. Review the [terms](https://peekvoya.com/terms) and permissions before reusing any media.

## Reconcile a discrepancy

A synthetic CSV contains 110 rows. The dashboard groups by destination and shows 109 values. The preview contains 13 occurrences. Reproduce these counts with the [bookmark fixture](../examples/bookmarks.html). Retain a separate occurrence table and a grouped view. If the issuer reports unique destinations, the grouped view is the appropriate comparison.

Record the source license and permission to republish separately. A public view can still contain personal data. Prefer minimal, aggregate releases. Document removed fields without including their values.

[Quality checks](../extraction/data-quality.md) · [Source selection](../extraction/source-types.md) · [Provenance](provenance.md)
