# How to reproduce a browser literature review

**Example question.** How well does an automated sample represent what people see during interactive browsing? State the unit and the period before opening the results. A page load, site, script and returning browser instance need separate denominators.

## Choose evidence before comparing percentages

1. Define a question, platforms, study period, languages, eligible study designs and exclusions. Save the actual search strings and dates.
2. Collect publisher records and author artifacts. Resolve a preprint, conference paper and release announcement to a single study ID. Keep differences between versions.
3. Extract sample source, size, recruitment, observation interval, measured outcome, missingness and uncertainty. Mark anything absent as unknown.
4. Match the claim to its source. Preserve contradictory findings and identify the difference in population, method or version that might account for them.
5. Have a second reviewer repeat inclusion and extraction on a subset. Record disagreements and the decision rule used to resolve them.
6. Save a dated bibliography, relevant artifact revisions and the original question with the review. Keep sensitive records out of public notes.

## Worked synthesis

[State of the Krawlers](https://www.usenix.org/conference/usenixsecurity24/presentation/stafeev) compares different dimensions of crawl coverage. [Beyond the Crawl](https://research.google/pubs/beyond-the-crawl-unmasking-browser-fingerprinting-in-real-user-interactions/) compares observations from real sessions with automated sampling. Together they support checking both the metric and the sampling method. Pooling their percentages would erase the difference in what each study counted.

A defensible conclusion is that a study using automated visits should name the pages visited, interactions included and outcome measured. The two papers alone cannot establish a universal correction factor for missed activity.

## Reusable review note

| Item | Fill in |
| --- | --- |
| Claim | One answerable sentence and the outcome being measured |
| Search | Index, query, date, eligibility criteria and exclusions |
| Study | Citation key, primary URL, version, funding or affiliation where relevant |
| Sample | Unit, time frame, selection, sample size and missing observations |
| Result | Estimate, uncertainty, comparator and exact page or figure |
| Limits | Confounders, unsupported extrapolations and contrary evidence |
| Replication | Input revision, analysis version, reviewer, date and unresolved questions |

[Annotated bibliography](bibliography.md) · [BibTeX](references.bib) · [Research sources](collections.md) · [Statistical example](../fingerprinting/measurement.md)
