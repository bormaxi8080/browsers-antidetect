# Which copy of a page should you keep?

A researcher citing a paragraph needs a stable reference. A researcher investigating a missing list needs to know what happened after someone pressed a button. Decide which question a future reader must be able to answer before picking a service.

| Need | Starting point | First check |
| --- | --- | --- |
| Locate a historical snapshot | [Internet Archive Wayback Machine](https://web.archive.org/) and its [Save Page Now form](https://web.archive.org/save/) | Compare the snapshot timestamp with the event date. Check the dates of embedded resources too. |
| Preserve a cited source | [Perma.cc](https://perma.cc/about) | Open the preserved copy and find the exact passage, date and attribution. |
| Maintain a collection under your control | [ArchiveBox](https://archivebox.io/) and its [repository](https://github.com/ArchiveBox/ArchiveBox) | Check which outputs succeeded for each URL and who can access them. |
| Evaluate a browser capture | [Browsertrix Crawler](https://crawler.docs.browsertrix.com/user-guide/qa/) | Compare text and screenshots on replay. Check the specific state behind the research claim. |

[Compare screenshot APIs and PDF output](screenshots.md) before choosing a capture method.

## A two-part acceptance test

Use the [bookmark exercise](../examples/bookmarks.html) locally. Keep the original file. Expand the first list, record its last link and save an image of the count. Reopen the file. The preview returns because the opening state is part of the program.

- **Immediate view.** Can the reviewer see reference 107 on first load? With this source file, the answer is no.
- **Repeatable action.** Can the reviewer reproduce that view by selecting **Show 97 more**? With JavaScript available the expected answer is yes.

For a web archive, repeat these checks in the replay environment. Note any live requests, missing resources and differences in controls. A local file exercise alone says nothing about a particular archive service's fidelity.

Before submitting a URL to a public archive, check whether it can be shared. A private link can expose information even if the remote capture fails.

[Verify a capture](verify-a-capture.md) · [Compare data formats](formats.md) · [Monitor changes](monitoring.md)
