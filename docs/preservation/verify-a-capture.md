# Can another researcher verify the capture?

A saved page may open successfully and still omit the state you meant to preserve. Decide what a reviewer must be able to confirm, then save the smallest set of artifacts that supports that check.

## Compare three artifacts

| Artifact | A reviewer can check | Remaining uncertainty |
| --- | --- | --- |
| Structured records | Counts, field values, ordering and duplicate occurrences | What the interface looked like when the records were captured |
| Screenshot | Visible text, layout and controls within the viewport | Offscreen items, underlying link targets and available interactions |
| Web archive and replay | Whether stored resources reconstruct the relevant page and interaction | Anything missing at capture time or dependent on an external service |

[ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) illustrates the use of several capture formats. A [WACZ package](https://specs.webrecorder.net/wacz/1.2.0/) can bundle captured web records and indexes. [Browsertrix quality assurance](https://crawler.docs.browsertrix.com/user-guide/qa/) compares a capture with replay using evidence such as text and screenshots. File integrity and faithful reconstruction are separate checks.

## Reproduce a loss of state offline

Use the [synthetic bookmark file](../examples/bookmarks.html). Download the original HTML on GitHub or open it from a local checkout. This exercise uses a fresh load of a file to demonstrate a state change. A full web archive would require a separate replay test.

1. Open the file and expand the first list. Confirm 107 entries, then record the title and path of the final entry.
2. Record the expanded state and the three items in the reading list. Check that reference 007 appears in both groups.
3. Open the original file in a fresh tab. The first list starts with ten entries again. The saved source still has everything needed to rebuild the expanded view.
4. Expand it again. Check the last entry and the duplicate. Report separately whether the page opened in the desired state and whether you could reproduce that state.

A reviewer who requires the original view immediately should mark the fresh load incomplete. A reviewer studying whether the interaction can be repeated can accept the second expansion. Both conclusions follow from the same observation.

## Example capture record

This synthetic example contains only enough data to explain the expected check. For a real study, add the date, software versions, OS, input revision, handling rules and any failures. Keep access-restricted data outside public reports.

```json
{
  "input": "bookmarks.html",
  "action": "Expand Browser references",
  "expected": {
    "browser_references": 107,
    "reading_list": 3,
    "occurrences": 110,
    "distinct_destinations": 109,
    "shared_path": "/item/007",
    "last_browser_path": "/item/107"
  },
  "fresh_load": {
    "browser_references": 10,
    "requires_interaction": true
  }
}
```

If a screenshot shows “107 of 107” and the export contains only ten rows for that list, keep both findings. The first records a label displayed by the interface. The second describes the saved data. Reconcile them before reporting complete coverage.

Compare both page states with the [downloadable reference record](../examples/expected.json). The [reproducibility exercise](evidence.md) shows how to report a mismatch.

## Reviewing a real archive

- Compare capture and replay inside the same viewport. Record which actions were replayed. Verify text, destination paths and record counts separately.
- Keep a checksum for each approved file. A matching checksum supports byte equality with the recorded file. It cannot establish that the capture included everything you intended.
- Look for external dependencies. Report whether the replay needed a live network request and which parts were missing.
- Inspect every artifact for identifiers, cookies, form inputs and private material before sharing. Use synthetic substitutes in public examples.
- For extension-assisted collection, include publisher, extension ID, version and [requested permissions](https://developer.chrome.com/docs/extensions/develop/concepts/permission-warnings). [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer) illustrates how an observation can depend on what a person actually viewed.

**Next reading** · [Check the dashboard counts](../research/dashboard-coverage.md) · [Research library](../research/reading-list.md)
