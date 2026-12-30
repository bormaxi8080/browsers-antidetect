# HTML recovery comparison

The [fixture](sample.txt) is a synthetic UTF-8 document with invalid table content, omitted closing tags and crossed formatting elements. SHA-256 `f566aad26c6bb7b0ede3b7da6139bc98543cd99b550ccad625b7a199c99ad702`. The probes read only this local input. No browser session, remote target or crawler is required.

Each line prints three selector counts followed by the first cell's text. See the [observations](../../docs/extraction/parsers.md#recovering-malformed-html). These are optional reproduction tools outside the site's build dependencies.

## Reproduce

Run from this directory. Use a disposable environment with Python 3.12, Ruby with Nokogiri 1.13.8, JDK 17 and Go 1.27.5. Set JSOUP_JAR to the absolute path of the [jsoup 1.24.1 jar](https://jsoup.org/packages/jsoup-1.24.1.jar) after checking its [SHA-256](https://repo.maven.apache.org/maven2/org/jsoup/jsoup/1.24.1/jsoup-1.24.1.jar.sha256).

```sh
python3 -m venv /tmp/recovery-python
/tmp/recovery-python/bin/python -m pip install selectolax==1.0.2 parsel==1.12.1 lxml==6.2.1 cssselect==1.6.0
/tmp/recovery-python/bin/python probe.py
ruby probe.rb
java -cp "$JSOUP_JAR" Probe.java
work=$(mktemp -d)
cp probe.go "$work/"
go -C "$work" mod init example.org/recovery
go -C "$work" get github.com/PuerkitoBio/goquery@v1.14.0 github.com/andybalholm/cascadia@v1.3.5 golang.org/x/net@v0.62.0
go -C "$work" run probe.go < sample.txt
```

The observed Nokogiri installation used system libxml2 2.9.13. The lxml wheel used libxml2 2.14.6. Record native library versions when comparing environments. CI checks the fixture, published table and a browser DOMParser control without installing the optional libraries.
