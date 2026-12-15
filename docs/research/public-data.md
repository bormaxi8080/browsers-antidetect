# Which published data did you use?

The [W3C Data Catalog Vocabulary](https://www.w3.org/TR/vocab-dcat-3/) separates a dataset, its distributions and the service providing access. Preserve those distinctions when the same data appears in a table, a download and an API.

## Pick a source on purpose

| Representation | Useful property | Check before comparing |
| --- | --- | --- |
| Publisher download | A snapshot can be retained and hashed | Edition, license, delimiter, encoding and field definitions |
| Documented API | A defined query and response schema | Pagination, filters, default date range and total count semantics |
| Browser view | Visible labels, footnotes and interactions | Selected units, collapsed rows and rounding |
| [Public API Lists](https://github.com/public-api-lists/public-api-lists) | A discovery directory | Find the publisher's own documentation and access terms before relying on a listing. |

## Reconcile a discrepancy

A synthetic CSV contains 110 rows. The dashboard groups by destination and shows 109 values. The preview contains 13 occurrences. Reproduce these counts with the [bookmark fixture](../examples/bookmarks.html). Retain a separate occurrence table and a grouped view. If the issuer reports unique destinations, the grouped view is the appropriate comparison.

Record the source license and permission to republish separately. A public view can still contain personal data. Prefer minimal, aggregate releases. Document removed fields without including their values.

[Quality checks](../extraction/data-quality.md) · [Source selection](../extraction/source-types.md) · [Provenance](provenance.md)
