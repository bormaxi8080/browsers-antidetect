# Why three views yielded 0, 10 and 107 links

A successful parse can still miss most of a collection. During a review of the [OSINTech Dashboard](https://start.me/p/nRz81L/osintech-dashboard), a browser widget initially exposed ten links. The “Show 97 more” control supplied a useful check on the expected total.

## What happened

These observations came from one review on 15 December 2026. The browser was DuckDuckGo on macOS. Counts in the browser came from its accessibility tree, which represents content available to assistive technology. The precise browser build and original HTTP response were not recorded.

| View | Readable links in the target list | What the count means |
| --- | ---: | --- |
| Public text reader | 0 | The reader returned a page title and no usable body text. The cause is unknown. |
| Browser, collapsed | 10 | The preview was available. The control offered 97 more. |
| Browser, expanded | 107 | The number of exposed links matched the preview plus the advertised remainder. |

Counting the preview alone gives **10 / 107 ≈ 9.3%** coverage. The denominator is the expanded list in this session. It says nothing about historical entries, other accounts or the completeness of a server database.

The wider review also illustrates why an occurrence and a destination need separate records. Three widgets contained 107, 33 and 13 entries. Their 153 occurrences mapped to 152 distinct host-and-path pairs. The same [isbot project](https://github.com/omrilotan/isbot) appeared in both the browser and parser lists. This comparison ignored query strings and fragments. That rule would be inappropriate for URLs where those parts select different records.

## Repeat the observation with synthetic data

Open the [local bookmark page](../examples/bookmarks.html) in a browser. On GitHub, download the HTML file first, then open the saved copy. It runs entirely on your device. The example uses invented destinations and makes no requests to them.

1. Count links in **Browser references** before using the button. Compare the count to the number displayed above the list.
2. Expand the list. Check that the first ten items are still present and the last item is *Reference 107*.
3. Check **Reading list** separately. It contains references 007, 108 and 109. The first one also occurs in the browser list.
4. Collapse the first list again. Its count should return to ten while the reading list stays unchanged.

| State | Browser references | Reading list | All occurrences | Distinct destinations |
| --- | ---: | ---: | ---: | ---: |
| Initial | 10 | 3 | 13 | 12 |
| Expanded | 107 | 3 | 110 | 109 |
| Collapsed again | 10 | 3 | 13 | 12 |

For an independent count, run this read-only snippet in the developer console of the **local example** in each state.

```js
(() => {
  const links = [...document.querySelectorAll("main ol a")];
  return {
    browsers: document.querySelectorAll("#browsers a").length,
    reading: document.querySelectorAll("#reading a").length,
    occurrences: links.length,
    destinations: new Set(links.map(link => link.href)).size
  };
})()
```

## Preserve the duplicate

Give each occurrence a list name and position before grouping by destination. Here are two legitimate rows from the expanded page.

| List | Position | Title | Destination path |
| --- | ---: | --- | --- |
| Browser references | 7 | Reference 007 | `/item/007` |
| Reading list | 1 | Reference 007 | `/item/007` |

If the expanded export has 109 rows, check whether grouping happened too early. If it has 110 rows but the first list ends at 106, an extra duplicate may be masking a missing item. Check both counts and identities.

The synthetic exercise reproduces the counts and interaction pattern. Its implementation cannot tell us how the live dashboard stores or delivers its data.

**Next reading** · [Choose a page representation](../extraction/html-or-browser.md) · [Check a replay](../preservation/verify-a-capture.md)
