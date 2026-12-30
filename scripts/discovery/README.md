# CrawlRoute discovery

[Directory](https://crawlroute.com/) · [Disclosure](https://crawlroute.com/disclosure/) · [Review queue](../../reports/discovery/crawlroute.md)

Run from the repository root with the catalog dependencies installed. CI compares the checked-in files offline.

1. Review [robots.txt](https://crawlroute.com/robots.txt), site terms and reuse permissions before each manual refresh.
2. Run `python -m scripts.discovery.crawlroute` with curl available. This is the only network step. It reads the English directory, sitemap and English product pages sequentially, waits at least two seconds and stops on HTTP errors including 429. Respect any longer retry window before another run. Reconcile missing IDs manually before accepting a smaller snapshot.
3. Inspect the diff in [source metadata](../../data/discovery/crawlroute.json). Verify scope, changed domains and editorial exceptions. The observation date is local to the collector. References are unverified outbound citations. The display domain and open-source flag are source claims. No redirects, images, descriptions or ranking are imported.
4. Run `python -m scripts.discovery.review --write` after a snapshot or catalog change. Run without the flag to verify [decisions](../../data/discovery/candidates.json) and the report offline.
5. Run `python -m unittest discover -s tests -p test_discovery.py`. Review the Git diff before committing.

## Decisions

Each source ID gets one decision. Compare normalized names or IDs, exact display hosts after removing www, and GitHub owner/repository pairs from references. Generic shared hosts cannot identify a product. Two signals pointing to one record give a likely duplicate. A single signal or conflicting records require review. The RELATED table in review.py records editorial distinctions between services, libraries, examples and documentation. Revisit these exceptions when adding a standalone product. Remaining entries are unmatched candidates.

No decision publishes or merges a resource. Confirm the official site, repository, license, publisher and product scope independently. Record unresolved evidence in TODO. Source order is editorial and AdsCrawl shares the directory's operator. The report is a review queue with no quality or security ratings.

Reviewed coverage records a decision to reuse an existing entry within its documented scope. The Selenium entry covers WebDriver, while Mozilla Readability identifies the library. A changed name, domain or target URL triggers a fresh comparison. Counts in the dated 1.75.0 guide remain historical.

Field guide references have status `guide` and no product targets. Check the source ID, name, domain and learning category together. The report links to the relevant [guide section](../../docs/extraction/http-data.md#when-a-page-needs-more-work). Documentation for existing products can still use `related` with the product ID.

## Product updates

The [update inventory](../../data/discovery/updates.json) contains only source metadata and hold decisions. Keep previously observed IDs stable. Read the linked release section, confirm the product and package, and compare visible dates with publisher metadata. Record partial dates without inventing a day. Record the earliest package upload separately if a changelog lacks a date.

Add one [reviewed event](../../data/release-events.json) per accepted lead. A held item needs a reason and a [review queue](../../reports/discovery/updates.md) entry instead. Keep the original discovery date during later reviews. Use the event kinds in scripts/release_events.py, including repository, license and acquisition only when the publisher explicitly supports that classification. No network requests run in this build step.

Run `python -m unittest discover -s tests -p test_release_events.py` and rebuild the portal. Review the download and the API index together.
