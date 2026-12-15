# What did a Chromium test cover?

[Blink](https://www.chromium.org/blink/) handles rendering within Chromium. [V8](https://v8.dev/) executes JavaScript. A branded browser adds distribution, policies and release decisions. [Microsoft's Edge launch](https://blogs.windows.com/windowsexperience/2020/01/15/new-year-new-browser-the-new-microsoft-edge-is-out-of-preview-and-now-available-for-download/) gives a concrete date for a change of upstream project.

## Trace a failed layout

1. Capture the branded product, platform, channel and build. Confirm that the affected page is web content rather than a toolbar or settings panel.
2. Locate the relevant release in [Chromium Dash](https://chromiumdash.appspot.com/releases). Preserve the lookup date and any unresolved mapping.
3. Repeat the same document with a recorded [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/) build and compatible viewport. Keep real-product and test-distribution outcomes separate.

A difference only in the branded build is a reason to check policy, profile and release differences before assigning the fault to Blink. A shared failure suggests an upstream investigation but does not locate the fault.

[Matrix](engine-matrix.md) · [Release evidence](update-maintenance.md) · [Runtime comparison](embedded.md)
