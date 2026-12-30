# Did the page change?

A monitor reports a difference between two observations. A changed cookie prompt, a narrower window or an expanded list can explain that difference even when the publisher changed nothing.

[Compare screenshot APIs and PDF output](screenshots.md) before choosing a capture method.

## Choose the comparison

| Focus | Example | Evidence to retain |
| --- | --- | --- |
| A region of a rendered page | [Visualping](https://visualping.io/) | Both views, the selected region and the rule that triggered the alert |
| Changes over time | [Page Deltas](https://pagedeltas.com/) | The original snapshots, timestamps and the highlighted difference |
| Scheduled screenshots | [Stillio](https://www.stillio.com/) | Viewport, cadence, visible boundaries and missing runs |
| An event in a self-hosted workflow | [Huginn](https://github.com/huginn/huginn) | The source event, transformation and condition that produced the alert |

Check the available comparison modes and retention terms for your deployment. A scheduled screenshot can miss an edit that appears and disappears between runs.

## Calibrate on a false alarm

Open the [bookmark file](../examples/bookmarks.html) locally. Use the same viewport and browser for all three observations. The numbers below count occurrences in **both** lists.

| Observation | Total | Last browser reference | Interpretation |
| --- | ---: | --- | --- |
| A · Fresh page | 13 | 010 | Preview baseline |
| B · Select Show 97 more | 110 | 107 | Different interface state |
| C · Reload and expand again | 110 | 107 | Same expected state as B |

A comparison of A and B reports 97 additional rows. The source bytes did not change. Compare B and C by list, position and destination to test repeatability. Treat a failed render or missing list as an incomplete observation. Counting it as zero would create a false deletion alert.

## What to report

Record the last successful observation of the old value and the first successful observation of the new one, with time zones. This brackets the observed change. It cannot establish an exact publication time. Save the evidence behind the alert according to your retention policy.

[Archive choices](archiving.md) · [Record the comparison](evidence.md)
