# Comparing mobile browsers

A mobile browser, an in-app view and an emulated viewport answer different questions. A small desktop window can test a layout breakpoint. A device test adds the operating system, input methods and browser integration.

## Record before comparing

- On Android, identify the browser or host, OS, device class and any [WebView provider](https://developer.android.com/develop/ui/views/layout/webapps/webview). A host can choose [GeckoView](https://mozilla.github.io/geckoview/) instead.
- On iOS and iPadOS, record the OS build, distribution and region when relevant. Apple documents [alternative engine entitlements](https://developer.apple.com/support/alternative-browser-engines/) for specific circumstances. Confirm the engine actually shipped by the product.
- For cross-platform brands, use a platform-specific source. [DuckDuckGo's documentation](https://duckduckgo.com/duckduckgo-help-pages/privacy/web-tracking-protections) lists differences between its implementations.

## Rotate, background, reopen

Use the [local bookmark fixture](../examples/bookmarks.html). Expand the list and rotate the device. Check the last visible item, the displayed total and whether the control remains expanded. Switch apps briefly and return. Repeat after reopening the page. Report orientation, viewport, app state and whether a reload was observed.

The distinction matters when a list returns to ten rows. A layout change can hide rows, while a fresh load rebuilds the preview. Inspect both the count and the control before reporting lost records.

[Matrix](engine-matrix.md) · [Verification procedure](../preservation/evidence.md)
