# Catalog field coverage

The [quality page](https://browsers.osintech.dev/#quality) measures field presence. It makes no assessment of safety, suitability, completeness of a vendor disclosure or accuracy of an individual claim. The date on a record is its editorial review date. A build or link check never refreshes it. Reviews become due after 180 days.

## Export contract

Schema 1 retains existing fields, nulls and CSV column order. The additional final column `quality` is a JSON object in CSV and an object in JSON. Each key maps to one of four states. [Group totals](https://browsers.osintech.dev/downloads/quality.json) omit zero counts. Divide Documented by the sum of Documented, Unknown and Not reviewed. A zero denominator displays a dash.

- **Documented** means the field has a recorded value. Notes on engines can be historical. Editions count once regardless of how many platforms are documented.
- **Unknown** means a recorded review did not establish a value. This includes a missing license identifier with a license note or open follow-up and unresolved channels for The Hound.
- **Not reviewed** means the field is in scope and no value or explicit decision is recorded.
- **Not applicable** puts the field outside the current reporting scope. This does not claim a feature is absent.

## Applicability

Recorded values always count. For missing values the following rules apply.

| Key | In scope |
| --- | --- |
| publisher, website | Every record. Website is the primary source, which can be documentation. |
| model | All groups except publications and the reference categories below. |
| engine, variants, storage | Browsers, managed profiles, cloud browsers, and automation entries classified as AI browser, headless runtime or shared browser. |
| channels | Browsers, managed profiles, cloud browsers, extensions, automation and scraping. Exclude retired or archived records and the reference categories below. |
| license | Records with a linked repository. The field concerns that repository alone. See repository scope and license notes before reuse. |

Reference categories are Protocol, Discovery directory, Example collection, Articles & practitioner guides, Release reference, Research directory and Engine documentation. The [implementation](scripts/quality.py) defines exact matches. Optional evidence beyond the group scope counts when present.

Use the Field coverage filter to find gaps. Complete means all applicable fields in this report have a value. It does not mean that every platform, dependency or version has been reviewed.
