# Browsers & Antidetect
## A field guide to browser privacy, automation and web extraction

**Concept for [bormaxi8080/browsers-antidetect](https://github.com/bormaxi8080/browsers-antidetect)** · 15 December 2026 · English only · [Dashboard source inventory](osintech-source-inventory.md)

> What can a website observe about a browser? What can a browser observe about a website? How much of either observation can we trust?

Keep the GitHub name. Make those three questions the organizing principle. The first gives antidetect research a clear purpose. The second brings in browser engines, automation, crawling and parsing. The third gives OSINT researchers, privacy engineers and QA teams a reason to use the same guide.

The editorial unit is **one answer to a real question**, backed by a source, a small example and a statement of what remains unknown. A tool index helps readers find those answers. The first release can live entirely in GitHub Markdown.

## 1. Open with a result from the dashboard

### Why did three views of one list yield zero, ten and 107 links?

During this review, a public text reader returned the title of the [OSINTech Dashboard](https://start.me/p/nRz81L/osintech-dashboard) and no readable body lines. In DuckDuckGo, the collapsed *Browsers & Browsing Automation* widget exposed ten links and a control offering another 97. After expansion the accessibility tree exposed 107 links.

| Observation | What it establishes | What remains unknown |
| --- | --- | --- |
| Public reader returned no body text | That reader produced no usable list | What the original HTTP response contained or why the reader returned no text |
| Collapsed widget exposed 10 links | A browser could read the preview | Whether the preview covered the collection |
| Expanded widget exposed 107 links | The visible count reconciled with 10 + 97 | Whether another session, date or access level would produce the same list |

A parser that correctly read every preview item would have captured **9.3%** of the expanded widget. It could return valid URLs without a single parsing error. The important test was whether the collection was complete.

Use this as the opening article. Publish a small synthetic page with the same counts, invented titles and a deliberate duplicate across widgets. Keep the live board out of the test suite. A reader should be able to distinguish three separate failures by inspection.

- **Acquisition** failed if the chosen representation contains no usable list.
- **Coverage** failed if all ten preview records were read and the remaining 97 were missed.
- **Normalization** failed if two occurrences of the same project became two distinct products or if the second occurrence lost its provenance.

This is a real observation from one session. I did not record the original response bytes, measure page timing or run a cross-browser benchmark. The proposed synthetic example would make the lesson repeatable without publishing anyone’s live browsing state.

## 2. Give readers three starting points

| Reader question | First destination | What the reader takes away |
| --- | --- | --- |
| Can I trust a browser privacy or antidetect claim? | Profiles, fingerprinting and product evidence | A comparison of claims, observers, dates, independent evidence and gaps |
| Which browser and automation tool should I use? | Engines, shipped products and control protocols | A decision based on required features and the exact build under test |
| Did I collect the document I meant to collect? | Acquisition, parsing, coverage and replay | A record of where each field came from and a way to check what was missed |

A first-time reader should reach a useful answer from the README in one click. An experienced reader should be able to look up a project by current name, former name or source widget and find the same article.

## 3. Make antidetect claims the central research topic

The word *antidetect* appears on products with different goals. Start each review by naming the observer, the data and the time span. A site, an embedded third party, a teammate and a profile-hosting service can see different things.

| Question | Evidence that can answer it | Common mistake |
| --- | --- | --- |
| Do two browsing contexts share saved state? | A controlled test of specific storage types on an owned page | Inferring that separated cookies make two visits unlinkable |
| How unusual is a browser in a group? | A defined population, observation date and measurement model | Treating a diagnostic score as a population estimate |
| Can observations be linked over time? | Repeated observations with a documented comparison method | Equating a changed value with an unrelated visit |
| Who else can access a profile? | Data-flow documentation, sharing rules and independent review | Assuming local execution means local storage |
| Does a detector classify a session correctly? | Labeled data, clear scope and error rates for both classes | Treating a single positive or negative result as proof of identity |

[W3C fingerprinting guidance](https://www.w3.org/TR/fingerprinting-guidance/) distinguishes passive and active observation. [WebKit’s tracking policy](https://webkit.org/tracking-prevention-policy/) explains the role of stored state. [Firefox state partitioning](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning) describes how an embedded origin’s storage can be scoped by the top-level site. These are three different explanations a reader may need before interpreting any product comparison.

### Four design choices worth comparing

- **Standardization.** [Tor Browser](https://support.torproject.org/tor-browser/features/fingerprinting-protections/) describes grouping users into common observable configurations. Ask which population benefits and which features have compatibility costs.
- **Scoped variation.** [Brave’s design note](https://brave.com/privacy-updates/4-fingerprinting-defenses-2.0/) describes randomization scoped to a site and session. Label the note by date and verify current behavior before making a release-specific claim.
- **State separation.** [Playwright browser contexts](https://playwright.dev/docs/browser-contexts) give tests independent cookies and storage. That property answers a narrower question than population uniqueness.
- **Managed profiles.** A product can preserve state deliberately across devices and teams. The relevant questions include who controls access, what travels with the profile and when that data is deleted.

### A publishable comparison of four products from the board

**Where can a saved profile persist after the browser closes?** The following is a documentation review. No vendor software was installed and no vendor claim was independently audited.

| Product and source | What the publisher documents | What a reviewer still needs |
| --- | --- | --- |
| [Kameleo](https://help.kameleo.io/article/77-what-traces-does-kameleo-leave-is-the-data-online-or-offline) | Local profiles live in a workspace, while cloud profiles are stored on vendor servers. | Which metadata leaves the machine in each mode? What is retained after deletion? |
| [GoLogin](https://support.gologin.com/en/articles/14404855-profile-synchronization) | Cloud synchronization includes cookies, local storage and extensions. Closing a profile normally uploads its state. | What remains after an interrupted sync or revoked team membership? |
| [AdsPower](https://help.adspower.com/docs/global_settings) | Optional synchronization can share selected data with team members. Update permissions can differ. | Which choices are defaults for a new workspace? What can former members still access? |
| [Octo Browser mobile](https://docs.octobrowser.net/en/mobile/profiles/profiles-settings/) | The mobile guide describes selectable categories for cloud storage, with different options on iOS and Android. | Which conclusions apply to each mobile OS? Desktop needs separate evidence. |

**What the comparison tells a team.** A team that requires local storage has a specific mode to investigate in Kameleo. For the other entries, the documentation cited here establishes how cloud sync works and leaves the availability of a fully local mode unresolved. To turn it into a product assessment, add version, platform, default settings, update lag, export controls, retention policy and independent findings. Keep unverified cells marked *unknown*. A claim about storage cannot establish anonymity or predict how another service will classify a visit.

For derivative browsers and modified automation projects on the board, apply the same discipline to source availability, upstream lineage, update history and evidence quality. A library that generates synthetic data, a browser fork and a profile manager need different records. Keep the scope on privacy, authorized testing and independent evaluation. Exclude bypass tutorials, live-target tests, credential collection and rankings based on defeating a service.

## 4. What the research changes about the guide

| Research | Result worth carrying forward | Editorial consequence |
| --- | --- | --- |
| [FP-STALKER, 2018](https://ieeexplore.ieee.org/document/8418634/) | The authors studied 98,598 observations from 1,905 browser instances and examined how fingerprints evolve. | Split one-time uniqueness from longitudinal linkability. Record the observation interval. |
| [FP-Scanner, USENIX Security 2018](https://www.usenix.org/conference/usenixsecurity18/presentation/vastel) and [Taming the Shape Shifter, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7338203/) | Altered browser characteristics can introduce distinctive inconsistencies. The latter paper evaluated four browsers of its era. | Document privacy side effects and bind historical conclusions to the evaluated builds. These papers cannot rank today’s products. |
| [Assessing Web Fingerprinting Risk, WWW 2024](https://research.google/pubs/assessing-web-fingerprinting-risk/) | Chrome telemetry from tens of millions of browsers showed why correlated API observations require joint analysis. | Avoid adding entropy estimates from separate APIs. Describe the population and dependencies. |
| [State of the Krawlers, USENIX Security 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/stafeev) | Different workloads and resources changed which crawl strategy performed best. The paper measured link, code and JavaScript source coverage. | State the coverage objective before comparing tools. Record budget and stopping conditions. |
| [Beyond the Crawl, WWW 2025](https://research.google/pubs/beyond-the-crawl-unmasking-browser-fingerprinting-in-real-user-interactions/) | In a 30-person study, comparable automated crawls missed nearly half the sites where the researchers observed fingerprinting during real browsing. | Describe the interaction path. Avoid estimating web-wide prevalence from that small sample. |
| [Mozilla’s 2026 study](https://fingerprinting.study/) and [release context](https://blog.mozilla.org/security/2026/11/10/open-research-stronger-privacy-making-firefox-users-harder-to-fingerprint/) | In telemetry from almost 25 million Firefox release users, the Fingerprint Pro model’s estimated unique share fell from 75.7% to 46.8% with the studied Firefox 143 protections. Other models produced different estimates. | Name the model, population and release beside the number. A uniqueness estimate cannot be read as a detection or fraud rate. |

The two collection studies and the dashboard example support one practical rule. Whenever an article says *we found nothing*, it should also say which page states and representations the study covered.

## 5. Explain the browser stack through decisions

### Which browser did the test actually cover?

Record the product, engine or port, channel, exact binary, OS, automation library and control protocol separately. A Playwright WebKit result is evidence for the tested WebKit build. A Safari compatibility claim needs a Safari run. [Playwright documents the distinction](https://playwright.dev/docs/browsers).

A second example is headless Chrome. Chrome unified headless and visible browser code in version 112. The old implementation moved to a separate shell from Chrome 132. Older comparisons deserve their original version context. [Chrome’s headless history](https://developer.chrome.com/docs/automation-and-testing/headless) gives the relevant milestones.

| Decision | Starting point | Check before publishing |
| --- | --- | --- |
| Compare behavior across engine families | [Playwright](https://playwright.dev/docs/browsers) | Record bundled versus branded builds. Use [web-platform-tests](https://github.com/web-platform-tests/wpt) to find a narrow test and [MDN compatibility data](https://github.com/mdn/browser-compat-data) for reported support. |
| Understand Chrome and Firefox control | [Puppeteer FAQ](https://pptr.dev/faq) | Document the actual protocol. Its current defaults are CDP for Chrome and WebDriver BiDi for Firefox. |
| Compare WebDriver features | [Selenium BiDi](https://www.selenium.dev/documentation/webdriver/bidi/) and the [W3C draft](https://www.w3.org/TR/webdriver-bidi/) | Separate the draft from the commands supported by each driver and language binding. |
| Study web privacy at scale | [OpenWPM](https://github.com/openwpm/OpenWPM) and [PrivacyTests](https://github.com/privacytests/privacytests) | OpenWPM describes a Firefox and Selenium stack. PrivacyTests warns about correct operation. Document instrumentation and avoid reprinting unexplained scores. |
| Explore agents or independent runtimes | [Playwright MCP](https://github.com/microsoft/playwright-mcp), [Lightpanda](https://github.com/lightpanda-io/browser) and [ROM](https://github.com/rxflex/rom) | Describe what each tool can observe. An accessibility snapshot, browser runtime and screenshot offer different evidence. Verify task coverage before quoting speed claims. |

### When does a parser need a browser?

1. **Define the record.** Write down the fields, expected population, allowed source, observation date and acceptable omissions. For the board example the record is a bookmark occurrence with a title, destination, parent widget and position.
2. **Choose a permitted representation.** Prefer a documented export, API or feed if it preserves the required fields. Static documents can use an HTTP client and HTML parser. [Scrapy’s dynamic content guide](https://docs.scrapy.org/en/latest/topics/dynamic-content.html) explains why a browser view may differ from the downloaded document.
3. **Render when the task requires it.** [Crawlee](https://crawlee.dev/js/docs/quick-start) illustrates the difference between parsing response HTML and running a browser. Document the interaction needed to expose the intended state. If access is refused, stop. Honor published crawler rules and rate limits. [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) distinguishes crawler preferences from authorization, and [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html#section-4) describes rate limiting.
4. **Extract and evaluate.** Compare [Readability](https://github.com/mozilla/readability) and [Trafilatura](https://github.com/adbar/trafilatura) on article text. For a list or table, check missing records, field accuracy, ordering and duplicate handling. An article extractor may correctly discard the very list a researcher needs.
5. **Preserve enough to review.** Keep a redacted input sample, extraction date, tool versions and expected output. [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) provides a range of preservation formats. [WACZ](https://specs.webrecorder.net/wacz/1.2.0/) packages archive data. [Browsertrix QA](https://crawler.docs.browsertrix.com/user-guide/qa/) compares the live capture with replay. A valid archive can still miss the expanded state.

For extension-based research, [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer) makes a useful case. Its input depends on what a person encounters while browsing. A study should publish its sampling rule, the extension version and the [permissions requested](https://developer.chrome.com/docs/extensions/develop/concepts/permission-warnings). Never include session secrets, raw account data or unrestricted browsing histories in examples.

### How to evaluate extraction without a misleading leaderboard

[WebMainBench](https://github.com/opendatalab/WebMainBench) describes 7,809 annotated pages in 46 languages and a smaller 545-sample set for detailed Markdown evaluation. Specify the subset when citing a number. [Trafilatura’s evaluation notes](https://github.com/adbar/trafilatura/blob/master/docs/evaluation.rst) document a further complication. Some tools handle byte decoding themselves and others receive text that has already been decoded. [Scrapinghub’s archived benchmark](https://github.com/scrapinghub/article-extraction-benchmark) remains helpful for historical methods.

For the guide, compare tools on the same frozen input and name each metric. Article prose needs text precision and recall. A bookmark widget needs occurrence counts and correct field values. An archive needs a replay check. Publish failure examples alongside successful ones.

## 6. Turn the board into maintainable documentation

[HeadlessBrowsers](https://github.com/dhamaniasad/HeadlessBrowsers) is useful when a reader wants to discover a runtime. [Awesome Web Scraping](https://github.com/lorien/awesome-web-scraping) groups libraries by ecosystem, and [Awesome Browser Extensions for OSINT](https://github.com/osinttoolsio/Awesome-Browser-Extensions-for-OSINT) collects extensions by use. Link to those projects for discovery. This guide earns its place by answering questions that cross their categories.

A reader looking up *FireCrawl* on the board should discover that the link goes to [Firecrawl Simple](https://github.com/devflowinc/firecrawl-simple), learn which features the maintainer removed, and get a separate reference to [upstream Firecrawl](https://github.com/firecrawl/firecrawl). A reader looking up *isbot* should find one [project](https://github.com/omrilotan/isbot) with two board references and a clear statement that it classifies user-agent strings. A reader finding [Selenium Wire](https://github.com/wkeeling/selenium-wire) should see its archived status before considering it for new work.

### A small editorial contract

Every page opens with an answer. Every material claim carries a source and a scope. Separate sources by the question each can answer.

| Evidence label | Appropriate use |
| --- | --- |
| Specification or draft | Intended behavior and terminology, with publication status |
| Implementation documentation | What a maintainer supports in a named version |
| Vendor statement | What a publisher claims, including the applicable plan and platform |
| Independent study | A measured result, sample, date, method and limitations |
| Local observation | A result tied to an environment, input and repeatable steps |
| Unresolved | A missing check, conflicting source or unsupported assertion |

When two sources disagree, first check the release, platform, profile mode, input and population. Keep both dated claims if the difference remains unexplained. Review product pages after important releases. A successful link check establishes that a URL responds. A human review establishes whether the cited passage still supports the claim.

### A specimen entry

**Does Playwright WebKit prove Safari compatibility?**

**Answer.** A passing test establishes that the tested Playwright WebKit build passed that test. For a Safari release claim, repeat the relevant case in the named Safari version on the target OS.

| Field | Entry |
| --- | --- |
| Category | Browser compatibility |
| Evidence | [Playwright’s browser documentation](https://playwright.dev/docs/browsers#webkit), reviewed 15 December 2026 |
| Board references | B079 Playwright and B087 Safari |
| Claim limit | No Safari binary was tested in this review |
| Related pages | Browser products and engines, protocol support, reproducible observations |
| Review trigger | A change to Playwright’s WebKit distribution or support policy |

### Proposed GitHub layout

```text
README.md
CONTRIBUTING.md
docs/
  browsers/            Products, engines, builds and compatibility
  fingerprinting/      Observers, privacy defenses and measurement studies
  antidetect/          Profile governance, vendor claims and independent reviews
  automation/          Drivers, protocols, remote browsers and agents
  extraction/          Data sources, rendering, parsing and quality
  preservation/        Extensions, captures, provenance and replay
  research/            Methods, evidence notes and dated case studies
  index.md             Products, former names, categories and article links
```

Create a directory only when its first useful article is ready. Keep examples inside Markdown at first. If the source list later needs several views, maintain a single structured catalog containing name, aliases, canonical URL, source widget, scope, evidence, review date, project status and related articles. Introduce a generator only when duplicated tables become a maintenance problem.

## 7. First release and migration

The [reviewed main snapshot](https://github.com/bormaxi8080/browsers-antidetect/tree/6da121edecbd9b259dd32453ff43866d0d525e37) contains a short [README](https://github.com/bormaxi8080/browsers-antidetect/blob/6da121edecbd9b259dd32453ff43866d0d525e37/README.md), a Git ignore file and an [empty Puppeteer placeholder](https://github.com/bormaxi8080/browsers-antidetect/blob/6da121edecbd9b259dd32453ff43866d0d525e37/ru-RU/puppeteer-antidetect.md). The README points to a missing `ru-Ru.md`. There is no substantive translation backlog in that tree.

**Proposed GitHub description**

> An English field guide to browser fingerprinting, antidetect claims, automation and reliable web extraction. Includes research notes, product comparisons and reproducible examples.

**Proposed first six articles**

| Order | Article | What makes it ready to publish |
| ---: | --- | --- |
| 1 | Why three views of one list yielded 0, 10 and 107 links | An English synthetic example with expected counts and one duplicate across groups |
| 2 | What an isolated browser profile protects | A diagram of site, profile, device, team and cloud boundaries, with the four vendor references above |
| 3 | How to read a fingerprinting study | A worked example separating uniqueness, stability, linkability and classification error |
| 4 | What a WebKit test says about Safari | A matrix of products, engines, protocols and exact evidence limits |
| 5 | When HTML parsing is enough | One static article and one dynamic list, each with expected fields and a completeness check |
| 6 | Can another researcher verify the capture? | A sanitized example comparing extracted text, a visual capture and archive replay |

**After approval**, replace the README opening and GitHub description, remove the broken language link and the empty placeholder under `ru-RU/`, and keep English as the root language. No English locale folder is needed. Explain source requirements in CONTRIBUTING. Leave unrelated files alone. Do not create empty placeholders for future chapters.

**Release criterion.** Each of the three README questions leads to an answer, each comparison distinguishes reported behavior from observed results, and each example states what a reader can verify. The first release is complete when those conditions hold, even if most bookmarks remain in the research inventory.

This is a proposal. The repository and dashboard were left unchanged.
