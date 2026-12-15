# JA3, JA4 and related network fingerprints

A TLS fingerprint summarizes selected properties of a handshake as seen at a particular point on a network. Multiple browsers and applications can use the same TLS library. One browser can also produce different observations across releases, connections and transports. A fingerprint alone cannot identify a person, a unique device or a specific browser build.

This reference is for interpreting network measurements in privacy reviews and authorized diagnostics. Sources were reviewed on 15 December 2026.

## JA3 and JA4 at a glance

| Question | JA3 | JA4 |
| --- | --- | --- |
| What is summarized? | Selected properties of the TLS client’s opening message, the ClientHello. | A structured summary of the client handshake, including a transport distinction. |
| What type of value is reported? | A single digest of a defined representation. | A multipart value with several components. |
| Does order matter? | Permutations in the extension list can change the result. | JA4 normalizes extension ordering, so some differences that affect JA3 are grouped together. |
| What is the server-side counterpart? | JA3S summarizes a server response. | JA4S summarizes the server side of the negotiation. |
| Can I translate one label into the other? | A stored JA3 digest lacks the original handshake information. | A JA4 value uses a different representation. Count each family separately. |

Start with [Salesforce’s JA3 and JA3S article](https://engineering.salesforce.com/tls-fingerprinting-with-ja3-and-ja3s-247362855967/), [FoxIO’s JA4+ overview](https://foxio.io/blog/ja4-network-fingerprinting) and [Cloudflare’s explanation of the two fields](https://developers.cloudflare.com/bots/additional-configurations/ja3-ja4-fingerprint/). These are method and implementation descriptions. The TLS specifications define the protocol itself.

## Read the suffix before interpreting a value

| Label | Unit of observation | Interpretation limit |
| --- | --- | --- |
| JA3 or JA4 | Client side of a TLS handshake | Several programs or devices can present similar behavior. |
| JA3S or JA4S | Server response to a particular client | A server’s selection can depend on the client offer. |
| JA4H | HTTP request | A request has different scope from its underlying connection. Treat request metadata as potentially sensitive. |
| JA4X | Characteristics of an X.509 certificate | A shared certificate pattern does not establish common ownership. |
| JA4T or JA4TS | TCP client or server handshake behavior | TCP observations cannot be applied directly to a QUIC connection. See [FoxIO’s TCP reference](https://foxio.io/blog/ja4t-tcp-fingerprinting). |
| JA4L | Network timing | Distance, routing and delay introduce uncertainty. Timing alone cannot locate a person. |

JA4+ is the family name. A dataset labeled only “JA4+” is ambiguous until the author identifies the specific field, implementation and collection point.

## Why the observation point matters

Consider an ordinary service that terminates a visitor’s TLS connection at an edge server and uses a separate TLS connection to its origin.

```text
Browser  ── connection A ──►  Edge service  ── connection B ──►  Origin
```

At the edge, the client on A is the browser. At the origin, the direct client on B is the edge service. If a log also contains metadata forwarded from A, label its provenance separately. Two different client fingerprints here can describe one visit. Conversely, two devices running similar client software may produce the same label at A.

A blank field also needs context. A provider may have no applicable TLS observation for that record, or the data pipeline may omit the field. Preserve the missing value and the documented reason where available. Grouping all missing records as one client would distort the analysis.

## Worked example · A change in counts

Suppose a controlled QA run records the following **invented labels** at the same edge. The test team knows that two devices participated.

| Event | Known test device | JA3 group | JA4 group |
| --- | --- | --- | --- |
| 1 | A | Red | Oak |
| 2 | A | Blue | Oak |
| 3 | B | Red | Oak |
| 4 | B | Missing | Missing |

Among the three comparable events there are two JA3 groups and one JA4 group. Device A appears in both JA3 groups and both devices share Oak. The fourth event is missing for both methods. The table cannot explain why the labels changed. Report the denominator, missing count and method alongside any group count.

## Protocol reading list

- [TLS 1.3 · RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html) defines the client and server handshake messages. [GREASE · RFC 8701](https://www.rfc-editor.org/rfc/rfc8701.html) explains reserved values used to maintain protocol extensibility.
- [Encrypted Client Hello · RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html) explains why observers at different points may have access to different handshake information.
- [ALPN · RFC 7301](https://www.rfc-editor.org/rfc/rfc7301.html) covers application protocol negotiation. Distinguish protocols offered by a client from the protocol selected for a connection.
- [HTTP/2 · RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html), [TLS in QUIC · RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html) and [HTTP/3 · RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html) provide the transport context. A single connection can carry multiple requests.
- [MDN on nextHopProtocol](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/nextHopProtocol) describes the application protocol reported for a browser resource. It cannot reveal a JA3 or JA4 value.

For a reproducible report, record the observer, time window, client and server roles, transport, method and software version, counting unit, and missing values. Publish aggregate counts or synthetic examples when individual observations are unnecessary.

[Browser-visible signals](browser-signals.md) · [How to interpret uniqueness](reading-a-study.md) · [Browser versions](../browsers/releases.md)

[Map transport layers and observation points](network.md)
