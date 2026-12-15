# Trace an observation to its input

The [W3C provenance model](https://www.w3.org/TR/prov-dm/) distinguishes entities, activities and responsible agents. In this exercise the HTML and JSON are entities. Parsing is an activity. The reviewer is responsible for checking the result.

## Reproduce the sample bundle

| File | Role |
| --- | --- |
| [article.html](../examples/article.html) | Synthetic input with a date but no time zone or capture timestamp |
| [extract_article.py](../examples/extract_article.py) | Local transformation, run with Python 3.12 |
| [article-observation.json](../examples/article-observation.json) | Input digest, transformation identity, expected output and explicit unknowns |

1. Obtain the raw files from the same revision. A GitHub file preview is a different document.
2. Compare the SHA-256 digest of each source file with the manifest. Preserve exact bytes, including line endings.
3. Run the [offline example](../extraction/parsers.md). Compare parsed objects rather than the order of JSON keys. The order of paragraphs matters.
4. Check that the date remains a calendar date. Assigning a capture timestamp from that field would change the claim.

The example is a small teaching manifest. For a formal package, compare the payload and manifest requirements in [BagIt, RFC 8493](https://www.rfc-editor.org/info/rfc8493/). A digest supports a byte comparison. It cannot establish authorship, collection time or legal admissibility.

[Research note](report-template.md) · [Data formats](../preservation/formats.md) · [Replay checks](../preservation/verify-a-capture.md)
