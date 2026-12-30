# Browser glossary

Choose a letter or follow the links between terms. Each entry gives an example and a distinction to check when interpreting results.

[A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [H](#h) · [I](#i) · [J](#j) · [L](#l) · [M](#m) · [O](#o) · [P](#p) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [W](#w) · [X](#x)

<a id="products-and-delivery"></a>[Products and delivery](#browser) · <a id="state-and-measurement"></a>[State and measurement](#profile) · <a id="automation-and-preservation"></a>[Automation and preservation](#cdp)

## A

### ALPN

Application-Layer Protocol Negotiation lets a TLS client offer protocols and the server select one. An offer of h2 and http/1.1 does not establish which protocol was selected.

[TLS](#tls) · [HTTP requests and responses](#http-requests-and-responses) · [RFC 7301](https://www.rfc-editor.org/rfc/rfc7301.html)

## B

### BiDi

WebDriver BiDi is a bidirectional browser automation protocol. A controller can subscribe to log events while issuing navigation commands. Verify which events the tested implementation supports.

[CDP](#cdp) · [Browser context](#browser-context) · [WebDriver BiDi](https://www.w3.org/TR/webdriver-bidi/) · [WebDriver BiDi profile](https://browsers.osintech.dev/#resource/webdriver-bidi)

### Browser

An application that navigates and presents web content. The same browser brand can use different engines on different platforms. Record the platform with the product name.

[Engine](#engine) · [Build](#build) · [Engine matrix](../browsers/engine-matrix.md) · [Mozilla Firefox profile](https://browsers.osintech.dev/#resource/mozilla-firefox)

### Browser context

An automation context groups pages with their own session state. In Playwright, two pages in one context can share cookies, while a fresh isolated context starts independently. A context does not imply a separate operating system or network connection.

[Profile](#profile) · [Partition](#partition) · [Playwright isolation](https://playwright.dev/python/docs/browser-contexts) · [Playwright profile](https://browsers.osintech.dev/#resource/playwright)

### Build

A particular compiled distribution of software. Two packages from different distributors may share a version string. Record the package identifier and distributor as well.

[Channel](#channel) · [Upstream](#upstream) · [Distribution evidence](../browsers/supply-chain.md)

## C

### CDP

The Chrome DevTools Protocol exposes domains for controlling and inspecting browser targets. A Network event can report a response before a table appears in the page. The library observing the event is a separate layer from the protocol.

[BiDi](#bidi) · [DOM](#dom) · [CDP reference](https://chromedevtools.github.io/devtools-protocol/) · [Chrome DevTools Protocol profile](https://browsers.osintech.dev/#resource/chrome-devtools-protocol)

### Channel

A stream of releases such as stable or beta. Two channels can briefly carry the same version. Identify the update source before inferring the channel.

[Build](#build) · [ESR](#esr) · [Distribution evidence](../browsers/supply-chain.md)

### CSS selectors

A selector describes which elements match a pattern. For example, `article h2` matches second-level headings inside articles. A match identifies an element but does not specify whether to read its text, a link attribute or a computed style.

[DOM](#dom) · [XPath](#xpath) · [W3C Selectors Level 4](https://www.w3.org/TR/selectors-4/) · [selectolax profile](https://browsers.osintech.dev/#resource/selectolax)

## D

### Data pipeline

A sequence of steps moves records from input through processing to storage. A pipeline can receive 110 rows and write 109 after merging duplicates. Keep counts per stage so a deliberate merge can be distinguished from loss.

[Structured extraction](#structured-extraction) · [Provenance](#provenance) · [Scrapy item pipelines](https://docs.scrapy.org/en/latest/topics/item-pipeline.html) · [Scrapy profile](https://browsers.osintech.dev/#resource/scrapy)

### DOM

The Document Object Model exposes a tree of nodes that scripts can inspect and change. A list can grow from 10 to 107 items after a click even though the original HTML has not changed. Record the interaction and capture time.

[JavaScript rendering](#javascript-rendering) · [CSS selectors](#css-selectors) · [WHATWG DOM](https://dom.spec.whatwg.org/) · [Playwright profile](https://browsers.osintech.dev/#resource/playwright)

## E

### Engine

The component that implements web platform behavior such as layout. Blink handles rendering while V8 runs JavaScript. A script engine alone does not identify a browser.

[Port](#port) · [Browser](#browser) · [Engine matrix](../browsers/engine-matrix.md) · [Chromium profile](https://browsers.osintech.dev/#resource/chromium)

### Entropy

A measure of uncertainty in a distribution. Two equally likely outcomes have one bit of Shannon entropy. A value measured in a small sample may change in a different population.

[Fingerprint](#fingerprint) · [Singleton](#singleton) · [Measurement](../fingerprinting/measurement.md)

### ESR

Extended Support Release describes a longer-lived maintenance branch. When checking a Firefox advisory, match the ESR branch and patch level to the notice. An older major number alone does not indicate missing fixes.

[Channel](#channel) · [Build](#build) · [Distribution evidence](../browsers/supply-chain.md) · [Mozilla Firefox profile](https://browsers.osintech.dev/#resource/mozilla-firefox)

### Exponential backoff

A retry policy increases the waiting interval by a factor after each failure. Delays of 1, 2 and 4 seconds illustrate the pattern. A retry budget limits total attempts. Respect any longer server delay and check whether repeating the operation is safe.

[Idempotency](#idempotency) · [HTTP 429](#http-429) · [Retry guidance](https://docs.cloud.google.com/storage/docs/retry-strategy)

## F

### Fingerprint

A summary of selected observations at a particular time. A browser fingerprint might combine language and display values. Two clients can share those values. A request fingerprint instead identifies work for a scheduler.

[Request deduplication](#request-deduplication) · [Linkability](#linkability) · [Measurement](../fingerprinting/measurement.md)

### Fork

A project developed from another code base. Two forks of Chromium may use different update schedules and settings. Shared ancestry alone cannot determine current behavior.

[Upstream](#upstream) · [Engine](#engine) · [Engine matrix](../browsers/engine-matrix.md)

## H

### HAR

HTTP Archive is a format for logging network transactions. A capture may contain private request headers yet omit response bodies. Inspect and redact a copy before sharing it.

[HTTP requests and responses](#http-requests-and-responses) · [WARC](#warc) · [Data formats](../preservation/formats.md)

### Headless browser

A browser running without a visible application window can still execute scripts, compute layout and capture screenshots. A screenshot from a headless run depends on its viewport, fonts and build. A plain HTTP client does not perform this rendering step.

[JavaScript rendering](#javascript-rendering) · [Browser context](#browser-context) · [Chrome Headless](https://developer.chrome.com/docs/chromium/headless) · [Puppeteer profile](https://browsers.osintech.dev/#resource/puppeteer)

### HTTP 429

The status code 429 means Too Many Requests. A response may include `Retry-After`, for example 120 seconds. Its absence does not reveal when a quota resets. Pause and consult the service policy.

[Rate limiting](#rate-limiting) · [Exponential backoff](#exponential-backoff) · [RFC 6585 §4](https://www.rfc-editor.org/rfc/rfc6585.html#section-4) · [Requests profile](https://browsers.osintech.dev/#resource/requests)

### HTTP requests and responses

An HTTP request specifies a method and target. The response carries a status and may include content. A GET that returns 200 can still contain an empty results page. Verify the media type and expected records separately.

[HTTP 429](#http-429) · [Idempotency](#idempotency) · [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [HTTPX profile](https://browsers.osintech.dev/#resource/httpx)

## I

### Idempotency

A method is idempotent when repeating an identical request has the same intended server effect as making it once. A second DELETE can return 404 after the first succeeds. Response codes and log entries may differ.

[HTTP requests and responses](#http-requests-and-responses) · [Exponential backoff](#exponential-backoff) · [RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

## J

### JavaScript rendering

Scripts can construct or update page content after the initial HTML arrives. A table might appear only after an API response. Waiting for the document load event alone may miss later rows. Check a meaningful completion condition.

[DOM](#dom) · [Headless browser](#headless-browser) · [Dynamic list exercise](../extraction/html-or-browser.md#exercise-b-a-dynamic-list) · [Playwright profile](https://browsers.osintech.dev/#resource/playwright)

## L

### Linkability

The ability to associate observations across events. Matching two visits by a shared label can join different users or split one returning user. Report both kinds of error.

[Fingerprint](#fingerprint) · [Singleton](#singleton) · [Measurement](../fingerprinting/measurement.md)

## M

### MCP

The Model Context Protocol connects applications to tools and resources. A browser integration may advertise a screenshot tool. Discovery does not establish authorization to capture a page.

[Browser context](#browser-context) · [CDP](#cdp) · [Automation protocols](../automation/protocols.md) · [Model Context Protocol profile](https://browsers.osintech.dev/#resource/model-context-protocol)

## O

### Origin

For ordinary HTTP URLs, an origin is the scheme, host and effective port together. Two subdomains can belong to the same site while having different origins.

[Partition](#partition) · [Profile](#profile) · [RFC 6454](https://www.rfc-editor.org/rfc/rfc6454.html)

## P

### Pagination

A collection may be split into pages or batches identified by numbers, links or cursors. If a new item arrives between two offset-based requests, one record may appear twice. Check stable item identifiers before reporting a total.

[Request deduplication](#request-deduplication) · [Data pipeline](#data-pipeline) · [GitHub pagination](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api) · [Scrapy profile](https://browsers.osintech.dev/#resource/scrapy)

### Partition

An additional boundary on access to state. A third-party frame may see different storage under different top-level sites. An unreadable value may still exist in another partition.

[Origin](#origin) · [Browser context](#browser-context) · [State lifecycle](../browsers/profile-storage.md)

### Port

In engine development, a port integrates an engine with a platform. WebKitGTK uses a particular host toolkit. In a URL, a port instead identifies a network endpoint on a host.

[Engine](#engine) · [Origin](#origin) · [Engine matrix](../browsers/engine-matrix.md)

### Profile

A collection of settings and saved browser state. One profile may contain several signed-in site sessions. Signing out of one site need not erase the profile.

[Browser context](#browser-context) · [Partition](#partition) · [State lifecycle](../browsers/profile-storage.md)

### Provenance

The recorded history of an artifact and its transformations. Keep the source URL, retrieval time and conversion settings alongside a file digest. A digest alone cannot identify its author.

[Data pipeline](#data-pipeline) · [WACZ](#wacz) · [W3C PROV](https://www.w3.org/TR/prov-overview/)

### Proxy server

A proxy intermediates traffic. A forward proxy acts for a client, while a reverse proxy accepts requests for a service. A server log can show the intermediary address even when the original client used a different network.

[Residential proxy](#residential-proxy) · [Sticky session](#sticky-session) · [HTTP intermediaries](https://www.rfc-editor.org/rfc/rfc9110.html#section-3.7)

## R

### RAG

Retrieval-augmented generation supplies retrieved material to a model when it produces an answer. A system might retrieve two passages from a saved article. A relevant passage can still be outdated or fail to support the answer. Keep the passage and source version.

[Web to Markdown](#web-to-markdown) · [Provenance](#provenance) · [Original RAG paper](https://arxiv.org/abs/2005.11401) · [WebCrawlerAPI profile](https://browsers.osintech.dev/#resource/webcrawlerapi)

### Rate limiting

A service restricts how much work a caller may request during a period. A quota of 60 requests per minute does not specify whether a burst of 60 is permitted. Check the documented window and scope before scheduling work.

[HTTP 429](#http-429) · [Exponential backoff](#exponential-backoff) · [RFC 6585 §4](https://www.rfc-editor.org/rfc/rfc6585.html#section-4)

### Request deduplication

A scheduler uses an equivalence rule to avoid repeated requests. Two links to the same URL may lead to one fetch yet represent two source observations. Record the request method and the fields used to decide equivalence.

[Fingerprint](#fingerprint) · [Pagination](#pagination) · [Scrapy request fingerprints](https://docs.scrapy.org/en/latest/topics/request-response.html) · [Scrapy profile](https://browsers.osintech.dev/#resource/scrapy)

### Residential proxy

A service routes traffic through an endpoint on a residential internet connection. A provider may describe an address as residential without identifying the device owner. The label alone establishes neither consent nor who initiated a request.

[Proxy server](#proxy-server) · [Provenance](#provenance) · [FBI consumer advisory](https://www.fbi.gov/investigate/cyber/alerts/2026/evading-residential-proxy-networks-protecting-your-devices-from-becoming-a-tool-for-criminals)

### Robots.txt

The Robots Exclusion Protocol lets a site publish crawler rules at `/robots.txt`. A rule can exclude a calendar path from crawling while ordinary visitors still see it. Permission to collect or republish content is a separate question.

[Web crawling](#web-crawling) · [User-Agent](#user-agent) · [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)

## S

### Singleton

An observation whose value occurs once in a sample. A rare language and platform combination might appear once today and twice tomorrow. Sample uniqueness says little about persistence.

[Entropy](#entropy) · [Linkability](#linkability) · [Measurement](../fingerprinting/measurement.md)

### Sticky session

Session affinity directs related requests to the same backend or intermediary when possible. A load balancer might keep a cart on one server until that server fails. Routing affinity and a signed-in browser session can expire independently.

[Proxy server](#proxy-server) · [Browser context](#browser-context) · [Load balancing and session affinity](https://docs.cloud.google.com/load-balancing/docs/backend-service)

### Structured extraction

A schema defines the fields and types to collect from source material. In a product record, a missing price differs from a price of zero. Validate units and missing values even if the result parses as JSON.

[Data pipeline](#data-pipeline) · [Web scraping](#web-scraping) · [JSON example](../extraction/http-data.md#preserve-missing-values) · [jq profile](https://browsers.osintech.dev/#resource/jq)

## T

### TLS

Transport Layer Security protects data in transit between endpoints. A single connection can carry several HTTP requests. State where the connection terminated before attributing a handshake to a browser.

[ALPN](#alpn) · [Proxy server](#proxy-server) · [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html)

## U

### Upstream

The project from which a downstream distributor receives code. A change merged upstream can be absent from a packaged build until its distributor ships it.

[Fork](#fork) · [Build](#build) · [Distribution evidence](../browsers/supply-chain.md)

### User-Agent

The User-Agent request header describes the client software. A browser can send a reduced version string, so two builds can report the same value. A header alone cannot establish the installed build or the identity of its user.

[Build](#build) · [Fingerprint](#fingerprint) · [MDN User-Agent](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/User-Agent) · [curl profile](https://browsers.osintech.dev/#resource/curl)

## W

### WACZ

Web Archive Collection Zipped packages web archive material with indexes and metadata. A package can pass integrity checks while a captured page still lacks an image needed for replay.

[WARC](#warc) · [Provenance](#provenance) · [Data formats](../preservation/formats.md)

### WARC

Web ARChive is a record format for captured resources and associated metadata. A WARC can contain an HTML response without its supporting scripts. Test replay separately.

[WACZ](#wacz) · [HAR](#har) · [Archive choices](../preservation/archiving.md)

### Web crawling

A crawler discovers URLs and decides which ones to visit. A site map might list 100 pages while only 80 are linked from the start page. Record the discovery source separately from the number of fields collected.

[Web scraping](#web-scraping) · [Request deduplication](#request-deduplication) · [Scrapy requests](https://docs.scrapy.org/en/latest/topics/request-response.html) · [Scrapy profile](https://browsers.osintech.dev/#resource/scrapy)

### Web scraping

Web scraping converts selected page content into records. Reading prices from one saved table is scraping even when no links are followed. A successful download alone says nothing about field coverage.

[Web crawling](#web-crawling) · [Structured extraction](#structured-extraction) · [Row coverage](../extraction/web-data.md#verify-row-coverage) · [Beautiful Soup profile](https://browsers.osintech.dev/#resource/beautiful-soup)

### Web to Markdown

Conversion maps page content to Markdown text. An article heading and links may survive while interactive controls and layout disappear. Inspect a table and its footnotes before treating converted text as a faithful copy.

[RAG](#rag) · [WARC](#warc) · [CommonMark syntax](https://spec.commonmark.org/) · [Jina Reader profile](https://browsers.osintech.dev/#resource/jina-reader)

### WebView

A web content component embedded in a host application. An app can display a help page using its own navigation controls. Its settings and storage can differ from those of a standalone browser.

[Browser](#browser) · [Engine](#engine) · [Engine matrix](../browsers/engine-matrix.md)

## X

### XPath

XPath expressions navigate trees and can return nodes or scalar values. In XPath 1.0, `count(//article)` counts matching elements. A zero can mean that the input uses a different namespace or lacks the expected nodes.

[CSS selectors](#css-selectors) · [DOM](#dom) · [W3C XPath 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/) · [lxml profile](https://browsers.osintech.dev/#resource/lxml)
