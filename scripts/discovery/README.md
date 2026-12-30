# CrawlRoute discovery

[Directory](https://crawlroute.com/) · [Disclosure](https://crawlroute.com/disclosure/) · [Review queue](../../reports/discovery/crawlroute.md)

Run from the repository root with the catalog dependencies installed. CI compares the checked-in files offline.

1. Review [robots.txt](https://crawlroute.com/robots.txt), site terms and reuse permissions before each manual refresh.
2. Run `python -m scripts.discovery.crawlroute` with curl available. This is the network step for a manual refresh. It reads the English directory, sitemap and English product pages sequentially, waits at least two seconds and stops on HTTP errors including 429. Respect any longer retry window before another run. Reconcile missing IDs manually before accepting a smaller snapshot.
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

## Scheduled review

[Discovery runs](https://github.com/bormaxi8080/browsers-antidetect/actions/workflows/discovery.yml) use standard Ubuntu runners on public main only. The job has read-only repository access and no publisher credentials. It never follows outbound citations, downloads assets, opens a pull request or deploys. A workflow change on main runs the daily check. Manual dispatch accepts any of the three scopes.

| Scope | UTC schedule | Comparison |
| --- | --- | --- |
| Daily | 03:23 | Compare update IDs, product IDs, reported dates and citation URLs with the reviewed inventory. |
| Weekly | Tuesday 07:31 | Also check directory fields and English tool paths. Read new and changed detail pages, including those without a last modification date. |
| Monthly | First day 08:47 | Repeat all comparisons and reread every English detail page, including pages with unchanged timestamps. |

The summary reports counts. Download the seven-day JSON artifact for IDs. Compare added, missing and changed entries against the checked-in inventory. The optional sinceLastFeed and sinceLastSurvey sections compare successive successful observations. Missing IDs can reflect archive rotation. A changed citation requires a fresh review. A text-only edit outside the compared fields may go undetected.

Check the original source and the publisher before proposing edits. Repeat the manual review above and record unresolved leads in [TODO](../../TODO.md). No scan changes editorial decisions, source files or review dates.

The cache holds IDs, fingerprints and a retry timestamp. A cold cache repeats all detail requests on the next survey. An HTTP error stops collection and preserves the previous snapshot. Wait at least one hour or the longer Retry-After interval. Check the last failure before a manual retry if the cache was evicted. A deferred run has no report. Failures, malformed pages and robots exclusions require inspection.

For a local read-only comparison run `python -m scripts.discovery.watch daily --cache reports/generated/watch --report reports/generated/discovery.json` after creating the reports/generated directory. Replace daily with weekly or monthly to expand the scope. Review access rules first.

## External directories

Edit selected decisions in `data/discovery/directories.json` after reading each directory's current terms, attribution, operator and commercial disclosures. Use the direct upstream site for product facts. Compare publisher, repository and edition before assigning an existing ID. Keep unsupported leads in TODO. Run `python -m scripts.discovery.directories --write` to refresh the report and omit the flag to verify it. This offline process has no feed, paid API or scheduled requests.
