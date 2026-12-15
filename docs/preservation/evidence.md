# Can a second reader reproduce the finding?

**Claim to test.** Expanding the first list adds 97 occurrences. One destination appears in both lists before and after expansion.

The [reference record](../examples/expected.json) contains expected results. Store your own observations separately so an unexpected value survives comparison.

## Repeat the observation

1. Download the original [bookmark HTML](../examples/bookmarks.html) and the JSON file from the same revision. Use the raw file contents when downloading from GitHub.
2. Compare the SHA-256 digest of the HTML bytes with the value in the JSON. On macOS use `shasum -a 256 bookmarks.html`. On Linux use `sha256sum bookmarks.html`. If the digests differ, check the revision and line endings before comparing results.
3. Open the local page with JavaScript enabled. Use the [counting exercise](../research/dashboard-coverage.md) on the preview, then again after **Show 97 more**. There is no need to follow any destination.
4. Check the last browser reference and locate both occurrences of `/item/007`. Confirm their list names and positions. Reload and repeat the interaction.
5. Give another reviewer the revision, steps and input digest. Compare their observed values with yours before looking at the expected counts.

## Copy this into a research note

| Field | What to record |
| --- | --- |
| Scope | Claim, allowed inputs, exclusions and unit of measurement |
| Input | File or permitted source, revision, digest and capture time in UTC |
| Environment | OS, browser and build, script settings, viewport and extension state |
| Interaction | Starting view, action, completion signal and any failure |
| Result | Rows per list, total, distinct destinations, shared path and last browser item |
| Review | Second observation, differences, explanations still open and retention decision |

## Interpret a disagreement

If a reviewer obtains 109 rows after expansion, inspect the two occurrences of reference 007. A unique-destination export legitimately has 109 entries. A list of occurrences should have 110. If both readers obtain 110, compare identities too. An extra duplicate can hide an omission.

The digest establishes whether the reviewers started with matching bytes. The counts test what they observed. Neither establishes coverage of any live dashboard.

[Compare page changes](monitoring.md) · [Check a replay](verify-a-capture.md) · [Choose an artifact](formats.md)
