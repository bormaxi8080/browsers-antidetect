# Browser glossary

Use the contrasts in the right column to decide what to record in a report.

## Products and delivery

| Term | Meaning in this guide | Common ambiguity |
| --- | --- | --- |
| Browser | Application that presents and navigates web content | A brand can ship several engines. |
| Build | Particular compiled distribution | A channel can contain many builds over time. |
| Channel | Release stream such as stable or beta | Two channels may temporarily share a version. |
| Engine | Component implementing web platform behavior | A JavaScript engine executes scripts within a broader environment. |
| ESR | Extended Support Release | Compare the named maintenance branch with the relevant advisory. |
| Fork | Project derived from a particular code base | Shared ancestry leaves present behavior open. |
| Port | Integration of an engine with a platform | WebKitGTK and Apple's port use different host integrations. |
| Upstream | Source project from which a downstream build takes code | The distributor controls package delivery. |
| WebView | Web content component inside another application | The host controls how the view is configured. |

[Engine matrix](../browsers/engine-matrix.md) · [Distribution evidence](../browsers/supply-chain.md)

## State and measurement

| Term | Meaning in this guide | Common ambiguity |
| --- | --- | --- |
| Origin | Scheme, host and port for an ordinary web URL | Site boundaries may group multiple origins. |
| Profile | Group of browser settings and saved state | One profile can hold many site sessions. |
| Context | Isolated test session defined by a controller | A context does not imply a separate operating system. |
| Partition | Additional boundary on access to stored state | An inaccessible value may still exist. |
| Fingerprint | Summary of observations at a defined point | A shared label can cover many clients. |
| Entropy | Uncertainty of a distribution, measured here in bits | A sample statistic depends on its population. |
| Singleton | Observation whose value occurs once in a sample | A unique observation can change on the next visit. |
| Linkability | Ability to associate separate observations | Correct and incorrect associations both matter. |
| TLS | Transport Layer Security | A TLS connection can carry several HTTP requests. |
| ALPN | Application-Layer Protocol Negotiation | The protocol offered and the protocol selected can differ. |

[State lifecycle](../browsers/profile-storage.md) · [Measurement](../fingerprinting/measurement.md) · [Transport](../fingerprinting/network.md)

## Automation and preservation

| Term | Meaning in this guide | Common ambiguity |
| --- | --- | --- |
| CDP | Chrome DevTools Protocol | A protocol is separate from the library calling it. |
| BiDi | WebDriver bidirectional protocol | Event handling depends on implementation support. |
| MCP | Model Context Protocol | A tool description alone grants no authorization. |
| DOM | Document Object Model | The live tree can differ from the original HTML. |
| HAR | HTTP Archive | A request log may omit bodies and can contain private data. |
| WARC | Web ARChive record format | Stored resources may be insufficient for replay. |
| WACZ | Web Archive Collection Zipped | Package integrity and replay fidelity are separate properties. |
| Provenance | Documented history of an artifact and its transformations | A checksum alone leaves authorship and collection scope open. |

[Protocols](../automation/protocols.md) · [Data formats](../preservation/formats.md) · [Evidence](../preservation/evidence.md)
