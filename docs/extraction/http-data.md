# HTTP and data processing

Start with a known URL and a question about its response. Record the status, final URL, media type and time before interpreting the body. Preserve a copy of the response separately from the fields you derive.

See [HTTP requests and responses](../research/glossary.md#http-requests-and-responses) and [idempotency](../research/glossary.md#idempotency) before deciding when to retry.

## Choose a tool

| Tool | Input and result | Decision to record |
| --- | --- | --- |
| [Requests](https://requests.readthedocs.io/en/latest/user/quickstart/) | A synchronous Python client retrieves a response. | GET follows redirects automatically. Specify a timeout because none applies by default. |
| [HTTPX](https://www.python-httpx.org/) | A Python request returns a response through a synchronous or asynchronous client. | [Redirects](https://www.python-httpx.org/quickstart/) are opt-in. Record the redirect chain and distinguish [connect, read, write and pool timeouts](https://www.python-httpx.org/advanced/timeouts/). |
| [aiohttp](https://docs.aiohttp.org/en/stable/) | An asyncio client session reuses connections for multiple requests. | Choose a [session lifetime](https://docs.aiohttp.org/en/stable/client_quickstart.html) and set a [total deadline](https://docs.aiohttp.org/en/stable/client_reference.html) for each request. |
| [curl](https://curl.se/) | A command-line transfer can save response headers separately from the body. | Record the [options](https://curl.se/docs/manpage.html), HTTP status and exit code. A completed transfer can still have an HTTP error status. |
| [jq](https://jqlang.org/) | A [filter](https://jqlang.org/manual/) reads JSON values from a file or standard input and emits derived values. | Decide whether an absent key, explicit null and false mean different things. |

### Compare default GET requests

HTTPX and [curl](https://everything.curl.dev/http/redirects.html) stop at a redirect unless configured to follow it. Requests and aiohttp follow redirects on GET. Record the first response before comparing final URLs.

An idle connection and a slow transfer are different cases. HTTPX applies a five-second network inactivity timeout. The documented aiohttp session default is 300 seconds total with a 30-second socket connection timeout. For curl, [--max-time](https://everything.curl.dev/usingcurl/timeouts.html) limits each transfer attempt. These defaults describe the linked documentation. A wrapper or configuration file can change them.

## Try a local response

From the repository root, serve the examples on loopback in a separate terminal.

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory docs/examples
```

Run the following in an empty working directory with curl and jq installed. The [sample response](../examples/http-records.json) contains four invented observations. The command writes headers and body to separate files. Continue only after a successful transfer with status 200 and a JSON content type.

```sh
curl -q --noproxy '*' --fail --show-error --silent --max-time 10 \
  --dump-header headers.txt --output response.json \
  --write-out '%{http_code} %{content_type}\n' http://127.0.0.1:8765/http-records.json
```

## Preserve missing values

The same filter works on a downloaded copy of the sample saved as `response.json`. Keep one output row per input record.

```sh
jq -c '.records[] | {id, state: (if has("active") then (.active | tostring) else "missing" end)}' response.json
```

```jsonl
{"id":"a","state":"true"}
{"id":"b","state":"false"}
{"id":"c","state":"null"}
{"id":"d","state":"missing"}
```

Using `.active // "missing"` would merge false, null and absent keys. If a required field disappears, flag the affected records before aggregating. A parsing failure is a separate outcome from a valid empty list.

## When a page needs more work

- Read [MDN HTTP guides](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides) to interpret status codes, caching and redirects.
- For HTML, use [MDN CSS selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors) to identify repeated elements. Inspect the initial response before assuming a selector is wrong. For content added after interaction, try the [row coverage exercise](web-data.md#verify-row-coverage).
- Check authorization and site terms before collecting a set of pages. [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) defines how crawlers interpret robots.txt. It does not grant access.
- The [Scrapy tutorial](https://docs.scrapy.org/en/latest/intro/tutorial.html) covers linked pages and items. [Playwright for Python](https://playwright.dev/python/docs/intro) covers interactions with a rendered page.

[Web extraction workflows](ecosystem.md) · [Data formats](../preservation/formats.md) · [Evidence and reproducibility](../preservation/evidence.md)
