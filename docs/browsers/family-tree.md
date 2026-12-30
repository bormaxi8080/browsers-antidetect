# Browser family tree

What does it mean for two browsers to be related? A code fork, an embedding relationship and a replacement product answer different questions. Read the verbs on the edges before counting independent implementations.

```mermaid
flowchart LR
  KHTML -->|influenced early code| WebKit
  WebKit -->|fork in 2013| Blink
  WebKit -->|powers| Safari
  Blink -->|renders for| Chromium
  Chromium -->|upstream of| Chrome
  Chromium -->|basis of current desktop| Edge
  Gecko -->|renders for| Firefox
  Firefox -->|upstream of| LibreWolf
  Firefox -->|ESR base| IceCat
  Chromium -->|embedded by| Electron
```

## Read the tree without the diagram

- The [WebKit project](https://webkit.org/blog/44/thank-you-from-apple/) describes its relationship with KDE. Chromium's [Blink announcement](https://blog.chromium.org/2013/04/blink-rendering-engine-for-chromium.html) explains why a fork made sense for a multi-process architecture. Today's Safari and Chromium builds require separate tests.
- [Chrome and Edge](chromium.md) share a code base. The channel, publisher and rollout still belong to the product.
- [Firefox and derivatives](firefox.md) can share Gecko while shipping different defaults, extensions or update schedules. A Fedora package introduces another distribution boundary.
- An application embedding [Electron](embedded.md) ships a browser component inside an app. Treat the application version and Chromium revision as separate fields.

## A practical classification

A bug report covers Chrome, a Chromium-based Edge build, Safari and an Electron app. It contains four product observations. It provides evidence about two rendering families if all four engines have been confirmed. It supplies no Gecko observation. Add a Firefox build before making a three-family comparison.

[Engine matrix](engine-matrix.md) · [Independent implementations](independent.md) · [Directory](directory.md)

[Ownership map](ownership.md) · [Release timeline](timeline.md) · [Historical products](graveyard.md) · [Security advisories](security-advisories.md) · [Supply chain](supply-chain.md)

## Follow a relationship in Browser DNA

Open [Blink](https://browsers.osintech.dev/#ecosystem?view=dna&browser=blink). The [Chromium team](https://developer.chrome.com/docs/web-platform/blink?hl=en) describes the fork from WebKit. The Chrome desktop profile separately records Blink for rendering and [V8](https://v8.dev/) for JavaScript. The links work in both directions. The upstream GitHub link can point to a mirror. Consult the project documentation before treating it as the development repository.

### Reading the history

- [Edge Legacy](https://browsers.osintech.dev/#ecosystem?view=dna&browser=microsoft-edge-legacy) shows the [2018 plan](https://blogs.windows.com/windowsexperience/2018/12/06/microsoft-edge-making-the-web-better-through-more-open-source-collaboration/) and the [2021 support and replacement schedule](https://blogs.windows.com/msedgedev/2021/03/09/microsoft-edge-legacy-end-of-support/). Installation dates depend on the device.
- [Arc](https://browsers.osintech.dev/#ecosystem?view=dna&browser=arc) links to the acquisition of its developer. The [vendor notice](https://arc.net/) recommends Dia after desktop retirement. This recommendation supplies no evidence of a code fork.
- [Mullvad Browser](https://browsers.osintech.dev/#ecosystem?view=dna&browser=mullvad-browser) links to the developer and distributor separately. A group parent controls the named organization. Product rights require separate evidence.
