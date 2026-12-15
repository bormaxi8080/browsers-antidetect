# Comparing browser privacy designs

A tracker-blocking test, a storage test and a population study measure different outcomes. Choose the outcome first. Someone testing whether a third-party widget remembers a preference needs a different experiment from someone studying how distinctive a browser looks.

## Six designs in their publishers’ words

The table paraphrases documentation reviewed 15 December 2026. It describes selected mechanisms and leaves unmeasured behavior open. A row is neither an overall score nor a guarantee of protection.

| Browser | Documented focus | Question for a fair comparison |
| --- | --- | --- |
| [Firefox](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop) | Enhanced Tracking Protection and isolation of cross-site state. | Which mode, exception list and top-level sites were involved? |
| [Brave](https://brave.com/shields/) | Shields combines network blocking, cookie controls and fingerprinting protections. | Were site-specific changes active? Was a resource blocked or did an API behave differently? |
| [Tor Browser](https://support.torproject.org/tor-browser/features/fingerprinting-protections/) | Groups users into common observable configurations to reduce distinctiveness. | What comparison population and browser build did the study use? |
| [Mullvad Browser](https://mullvad.net/en/browser) | Browser protections developed with the Tor Project, usable without the Tor network. | Did the measurement concern a browser choice or the network route? |
| [Safari and WebKit](https://webkit.org/tracking-prevention/) | WebKit describes partitioning and tracking prevention across storage mechanisms. | Which Safari and OS release shipped the behavior described? |
| [DuckDuckGo](https://duckduckgo.com/duckduckgo-help-pages/privacy/web-tracking-protections) | Documents tracker blocking and platform-specific web protections. | Which app and system web component handled this observation? |

## Compare one property at a time

Use two approved test pages on distinct top-level sites that embed the same synthetic component. Record a harmless preference in the first page. Check its visibility in the second and confirm that the original still works. A missing preference can mean partitioning, a blocked component or an application error. Check that the component loaded in both cases before drawing conclusions.

Keep the interaction, sample and date fixed when comparing products. Record build, platform, browsing mode, active extensions, site exceptions and observed breakage. Explicitly distinguish *not run*, *not applicable* and *could not observe*. A login failure is a compatibility finding worth reporting alongside privacy outcomes.

[Browser signals](browser-signals.md) · [Counting unique observations](reading-a-study.md) · [Test state and storage](../browsers/profile-storage.md)
