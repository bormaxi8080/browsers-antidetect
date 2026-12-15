# Which connection does a report describe?

A page can send many requests over one connection. A service can terminate that connection and open another one to an origin. The parties observe different exchanges.

```text
Browser  ---- connection A ----  service edge  ---- connection B ----  origin
              HTTP/3 over QUIC                       HTTP/2 over TLS
```

This is one possible deployment. The edge's upstream software originates B. A report collected only at the origin cannot attribute B's handshake directly to the browser.

| Layer | Read first | Scope |
| --- | --- | --- |
| TLS and negotiation | [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html) and [ALPN](https://www.rfc-editor.org/rfc/rfc7301.html) | Distinguish client offers from the protocol selected on a connection. |
| Extensibility | [GREASE](https://www.rfc-editor.org/rfc/rfc8701.html) | Reserved values exercise tolerance for unknown protocol elements. Their presence alone cannot identify a product. |
| Visibility | [Encrypted Client Hello](https://www.rfc-editor.org/rfc/rfc9849.html) | Distinguish what an external observer can see from what a terminating endpoint can process. |
| HTTP/2 | [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) | Multiple streams can share a connection. Count requests and connections separately. |
| HTTP/3 | [QUIC and TLS](https://www.rfc-editor.org/rfc/rfc9001.html) and [HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html) | QUIC integrates TLS and provides streams for HTTP/3. A TCP-only population excludes these exchanges. |
| Summary methods | [JA3, JA3S, JA4 and JA4+](ja3-ja4.md) | A client handshake, server response, TCP observation and HTTP request are different units. Keep the method and version. |

## Audit an aggregate

A synthetic log contains 120 requests, 12 client connections and four distinct client summary values. The mean is ten requests per connection. The data cannot establish four visitors or twelve devices. If a second system reports 15 upstream connections, first place both observers on the diagram.

Keep sites, network addresses, raw headers and handshake data out of public reports. A layer diagram, the method name and aggregate counts often suffice. [Measurement exercise](measurement.md)
