# How good is the export?

Choose the unit before computing a percentage. A destination can appear in two groups. For a bookmark inventory, an occurrence is identified by the group and position within that observation.

| Check | Test on the [synthetic file](../examples/bookmarks.html) | Failure pattern |
| --- | --- | --- |
| Coverage | 107 browser items and 3 reading items after expansion | A preview saves only 13 occurrences overall. |
| Identity | First list ends at 107 and contains every expected position | A duplicate can compensate for a missing row in a total. |
| Multiplicity | Reference 007 appears twice | Grouping by URL yields 109 destinations and loses one occurrence. |
| Fidelity | Match title and path separately | The displayed label can survive a changed destination. |
| Provenance | Link each row to its input, group, state and procedure | A merged table may conceal which snapshot supplied a row. |

## Precision and recall

A reviewer expects 110 occurrences. A candidate export has 108 rows, of which 106 match distinct expected occurrences. Precision is 106/108, approximately 98.1%. Recall is 106/110, approximately 96.4%. The two extra rows and four missing occurrences deserve separate investigation. The percentage of rows exported alone cannot separate these errors.

For discovery crawls with an unknown population, report inspected pages, exclusions, failures and stopping conditions. Claim recall only against an explicit reference set.

[Extraction ecosystem](ecosystem.md) · [Capture review](../preservation/verify-a-capture.md)
