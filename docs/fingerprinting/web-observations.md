# Reading browser observations

Two studies record a different number of browser characteristics. Does the larger count establish greater privacy risk? First match their observers, units and populations. [W3C guidance](https://www.w3.org/TR/fingerprinting-guidance/) distinguishes information supplied with communication from observations made through active use of web features.

| Question | Start here | Context that changes the interpretation |
| --- | --- | --- |
| Which product or language did a request describe? | [Headers and locale](headers-locale.md) | Request negotiation, platform and user preferences |
| What did the application draw? | [Rendering and audio](rendering.md) | Font loading, graphics environment, input and implementation |
| What was available to the page? | [Hardware and permissions](permissions.md) | Origin, embedding, permission state and privacy policy |
| What could another visit remember? | [Storage lifecycle](../browsers/profile-storage.md) | Profile, site boundary and time |
| Which exchange reached a network observer? | [Transport layers](network.md) | Connection endpoints and negotiated protocol |
| How strong is a population claim? | [Measurement exercise](measurement.md) | Sampling, repeat visits, missing data and errors |

## Keep a missing value meaningful

Use separate outcomes for **unavailable**, **denied**, **not measured** and **measured with an empty result**. An API can be present while an operation is disallowed. A study that silently folds every case into zero changes the sample distribution.

A privacy review should justify each retained field and remove identifiers from shared examples. Keep only the aggregate evidence needed to answer the question. [Privacy principles](https://www.w3.org/TR/privacy-principles/) · [Research tools](research-tools.md) · [Browser glossary](../research/glossary.md)
