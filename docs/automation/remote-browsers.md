# Where does the browser actually run?

A browser window on your laptop can display a session running on a provider’s machine. Record where the page executed, who could interact with it and which copies of the session survive. These are three separate questions.

## Seven starting points

The descriptions reflect project and vendor documentation reviewed on 15 December 2026. The questions in the last column are checks for a particular deployment. No provider’s deletion policy was tested.

| Source | What the product offers | What to check |
| --- | --- | --- |
| [Browserless](https://docs.browserless.io/) | Browser sessions for software clients. The [open-source project](https://github.com/browserless/browserless) also describes a self-hosted option. | Which party operates this deployment? Can a later task reconnect to a session? |
| [Browser.lol](https://browser.lol/en) | A cloud browser accessible from another browser. | Does closing the viewer end the remote process? |
| [Browserling](https://www.browserling.com/) | Interactive testing in remote browser and OS combinations. | Which browser version is running inside the viewer? |
| [Hyperbrowser](https://www.hyperbrowser.ai/docs/home) | Hosted browsers and other remote environments for software and agents. | Which parts of a run are recorded, how long are they kept and who can read them? |
| [n.eko](https://neko.m1k1o.net/) | A self-hosted, shared browser presented through WebRTC. | Are two people viewing one browser or using independent sessions? |
| [NetworkChuck Cloud Browser](https://browser.networkchuck.com/) | Cloud-hosted browser workloads in containers. | Does any workspace storage outlive a container? |
| [TestMu AI](https://www.testmuai.com/cross-browser-testing/) | Interactive and automated testing across browser and device configurations. | Was the result from a real device, an emulator or a desktop viewport? |

## A test for session continuity

Use a synthetic page your team is permitted to host. The [bookmark example](../examples/bookmarks.html) has a visible state change and stores no login data. A remote browser cannot ordinarily read files on your laptop. Use an approved test deployment for remote trials.

1. Open the page in session A and expand the list to 107 links. Record the remote build and the session start time.
2. If supported, disconnect the viewer and reconnect to the same session. Check whether the list is still expanded.
3. Start a fresh session B. Its initial list should contain ten links. Compare that with a fresh navigation in A.
4. End the test. Check the provider’s run history separately for any screenshots, recordings or traces. Record *unknown* if you cannot verify deletion.

An expanded list after reconnection is evidence of page continuity. It does not prove which storage was written to disk. Conversely, a fresh list cannot prove that old recordings were removed. The [profile boundary exercise](../antidetect/profile-boundaries.md) tests persistence separately.

## Record the observer

In an interactive test, the laptop’s screenshot can include the viewer controls. A remote screenshot can contain only the tested page. Record both the capture location and the viewport before comparing layouts. For a network observation, name the connection being measured using the [JA3 and JA4 guide](../fingerprinting/ja3-ja4.md).

[Browser releases](../browsers/releases.md) · [Testing WebKit and Safari](webkit-and-safari.md) · [Source inventory](https://github.com/bormaxi8080/browsers-antidetect/blob/main/drafts/2026-12-15/osintech-source-inventory.md#remote-browsers-and-testing)
