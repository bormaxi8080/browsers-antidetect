# Choosing an automation framework

Start with the assertion you want to repeat. If it concerns a shipped browser, establish the product and platform first. If it concerns extraction, check whether the [original HTML already contains the record](../extraction/html-or-browser.md).

## Compare the layers

| Project | Useful starting point | Evidence to keep |
| --- | --- | --- |
| [Playwright](https://playwright.dev/docs/browsers) | Run the same assertions across its Chromium, Firefox and WebKit targets. [Contexts](https://playwright.dev/docs/browser-contexts) separate test state. | Package version, actual executable, runtime revision and context options |
| [Puppeteer](https://pptr.dev/faq) | Control Chrome or Firefox from JavaScript. Its default protocol depends on the target. | Package, [browser pairing](https://pptr.dev/supported-browsers) and actual protocol |
| [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/) | Drive a supported browser locally or through a remote WebDriver service. | Binding, browser, driver and whether a remote node executed the test |
| [SeleniumBase](https://seleniumbase.io/) | Organize Python browser tests with assertions, runners and reports. | Test runner, browser backend, report settings and the exact failed assertion |
| [Pydoll](https://github.com/autoscrape-labs/pydoll) | A Python option for asynchronous control of Chromium-based browsers through CDP. | Runtime, browser build and event that marked the end of the operation |

Reviewed 15 December 2026. These are supported use cases from project documentation. No speed or accuracy benchmark was run. [Selenium Wire](https://github.com/wkeeling/selenium-wire) is archived and belongs in the history of older tests.

## Use the same acceptance criteria

The [bookmark fixture](../examples/bookmarks.html) supplies a known input. Download it from GitHub if necessary. Use the same file revision and a fresh test profile for each run.

| Checkpoint | Expected result | What a mismatch suggests |
| --- | --- | --- |
| First render | 10 browser references and 3 reading items | Check whether scripts ran and whether the test inspected the intended list. |
| After expansion | 107 browser references, ending with Reference 107 | A button click alone does not establish that rendering finished. |
| Across both lists | 110 occurrences and 109 distinct destinations | Grouping too early can silently lose the second occurrence of item 007. |
| After collapse | 10 references and the same 3 reading items | A count covering both lists can conceal an unrelated mutation. |

For the exercise, a test passes when it reaches the displayed state and checks the actual links. Record the last successful checkpoint on failure. If a target was unavailable, mark it *not run*. Report the [actual product under test](webkit-and-safari.md) and save only the synthetic output needed to reproduce the failure.

[Protocol map](protocols.md) · [Remote execution](remote-browsers.md) · [Full example](../research/dashboard-coverage.md)

## Task-specific automation for LinkedIn

[Linked Helper](https://www.linkedhelper.com/) is a desktop application for LinkedIn outreach. It combines invitations and follow-ups with [contact management](https://www.linkedhelper.com/features/contact-management-crm) and [CSV export](https://www.linkedhelper.com/features/data-export). The [Linked Helper 2 downloads](https://www.linkedhelper.com/downloads) cover Windows, macOS and Linux, including Ubuntu.

When reviewing an authorized export, distinguish fields supplied by LinkedIn from notes and tags added in the CRM. Record the export date and field selection. Use synthetic contacts in shared examples.

## Additional integration choices

These rows cover selected documented configurations. Verify the exact client version, provider and deployment before comparing results.

| Product | Compatibility | Interface | Deployment |
| --- | --- | --- | --- |
| [Cypress](https://github.com/cypress-io/cypress) | Chrome, Edge and Firefox | JavaScript | Local |
| [WebdriverIO](https://github.com/webdriverio/webdriverio) | WebDriver browsers | WebDriver | Local |
| [Nightwatch.js](https://github.com/nightwatchjs/nightwatch) | WebDriver browsers | WebDriver | Local |
| [TestCafe](https://github.com/DevExpress/testcafe) | Desktop browsers | JavaScript | Local |
| [CodeceptJS](https://github.com/codeceptjs/CodeceptJS) | Playwright and Puppeteer helpers | JavaScript | Local |
| [Appium](https://github.com/appium/appium) | Driver-specific mobile web contexts | WebDriver | Self-hosted |
| [Selenide](https://github.com/selenide/selenide) | Selenium WebDriver | Java | Local |
| [Watir](https://github.com/watir/watir) | Chrome, Edge and Firefox via Selenium | Ruby | Local |
| [Robot Framework Browser](https://github.com/MarketSquare/robotframework-browser) | Playwright | Robot Framework | Local |
| [Taiko](https://github.com/getgauge/taiko) | Chromium browsers | JavaScript | Local |
| [chromedp](https://github.com/chromedp/chromedp) | Chrome | Go, CDP | Local |
| [Rod](https://github.com/go-rod/rod) | CDP endpoints | Go, CDP | Local |
| [Playwright for Python](https://github.com/microsoft/playwright-python) | Chromium, Firefox and WebKit | Python, Playwright | Local |
| [PuppeteerSharp](https://github.com/hardkoded/puppeteer-sharp) | Chrome | .NET | Local |
| [Vitest Browser Mode](https://vitest.dev/guide/browser/) | Playwright and WebdriverIO providers | JavaScript | Local |

## Choosing an execution model

Start with a browser target and a documented client. For example, [Playwright for Python](https://github.com/microsoft/playwright-python) is a binding. [BrowserCat](https://www.browsercat.com/docs) supplies managed sessions. [Moon](https://aerokube.com/moon/latest/) runs on a cluster managed by the operator. Their release schedules and support boundaries differ.

[Compare all three](https://browsers.osintech.dev/#compare?ids=playwright-python,browsercat,moon). For repeatable results record the client and browser versions, endpoint type, session lifetime and artifact policy. An open source client license says nothing about hosted service terms.
