# Website screenshots and rendering

Use a viewport image to show what was initially visible. Use a full-page image to include content below the fold. Neither action necessarily expands collapsed sections. A PDF can also change the layout through print styles and page breaks.

## Capture options

“Unverified” means the cited sources leave the feature open. It does not mean the service lacks it.

| Service | Full page | PDF output | Scheduling |
| --- | --- | --- | --- |
| [ApiFlash](https://apiflash.com/) · [Docs](https://apiflash.com/documentation) | `full_page` | Unverified | Unverified |
| [Screenshot Machine](https://www.screenshotmachine.com/) · [Docs](https://www.screenshotmachine.com/website-screenshot-api.php) | Width with `xfull` | [Separate API](https://www.screenshotmachine.com/website-to-pdf-api.php) | Unverified |
| [ScreenshotAPI.to](https://screenshotapi.to/) · [Docs](https://screenshotapi.to/docs) | Supported | [PDF generation](https://screenshotapi.to/use-cases/pdf-generation) | [Caller schedules requests](https://screenshotapi.to/use-cases/website-monitoring) |
| [Screenshotlayer](https://screenshotlayer.com/) · [Docs](https://docs.apilayer.com/screenshotlayer/docs/api-features) | `fullpage=1` | Unverified | Unverified |
| [ScreenshotOne](https://screenshotone.com/) · [Docs](https://screenshotone.com/docs/guides/full-page-screenshots/) | Can scroll to load content | [Print or screen styles](https://screenshotone.com/docs/options/) | [External scheduler](https://screenshotone.com/) |
| [ScreenshotAPI.net](https://www.screenshotapi.net/) · [Docs](https://www.screenshotapi.net/docs/getStarted) | Supported | [Tall or paginated PDF](https://www.screenshotapi.net/docs/renderScreenshot/file-type-and-quality) | [Built-in on eligible plans](https://www.screenshotapi.net/docs/scheduleScreenshots) |

## From capture to monitoring

ScreenshotAPI.to describes a workflow where the caller schedules captures, compares images and sends alerts. ScreenshotAPI.net offers [scheduled jobs and capture history](https://www.screenshotapi.net/schedule-website-screenshot). A completion email tells you that a job ran. To report a change, identify the baseline and [compare the results](monitoring.md).

Check cache settings before repeating a capture. [ApiFlash](https://apiflash.com/documentation) offers a fresh capture option. [Screenshotlayer](https://docs.apilayer.com/screenshotlayer/docs/api-features) documents a 30-day default cache lifetime. Cache expiry tells you little about retention of logs or backups.

## Local capture control

1. Open the [bookmark exercise](../examples/bookmarks.html) at 800 × 480 CSS pixels. Save a viewport screenshot.
2. Take a full-page screenshot with the list collapsed. Select **Show 97 more** and repeat. Check the last entry in each image. Only the expanded page should include the additional links.
3. Record the viewport, scale, interaction, capture time and cache policy. Keep the original files and [record their hashes](evidence.md).

Use synthetic public URLs for hosted tests. Keep private links, tokens and session cookies out of requests. For replay, save the page resources separately and [test the archive](archiving.md). Choose a [data format](formats.md) that preserves the evidence you need.
