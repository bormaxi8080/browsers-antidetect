# What does an isolated browser profile protect?

An isolated profile can keep one session’s cookies and storage separate from another’s. That property alone cannot establish how distinctive the browser looks to a website or who can recover a synchronized copy of the profile.

The term *antidetect browser* covers products with several independent features. Someone choosing a product for research should ask which data crosses which boundary, who controls it and how long it persists.

See the [antidetect browser and profile manager directory](directory.md) for Kameleo, CloakBrowser, AliasMode and other products. The comparison below focuses on one question about stored data.

## Follow one piece of state

Imagine a research team using a demonstration site that saves a fictitious preference, *compact view*. The team wants to know whether a second research session can see that preference.

```text
Demo site
    │ saves a preference
    ▼
Profile A on device 1 ── optional sync ──► Provider storage
    │                                        │
    │ separate local profile                 │ authorized restore
    ▼                                        ▼
Profile B on device 1                    Profile A on device 2
```

These arrows illustrate possible data flows. Actual behavior depends on the product, version, account and settings.

| Observer | Testable question | Evidence to collect |
| --- | --- | --- |
| Another profile on the same device | Does B inherit A’s preference? | A clean comparison on the same test origin |
| The same profile after restart | Does the setting persist? | Before and after values with a restart time |
| An embedded third party | Can it read the same state on two top-level sites? | The browser’s partitioning policy and a controlled test covering both sites |
| A second device or teammate | Can the preference be restored elsewhere? | Scope of synchronization, team roles and a test using invented data |
| The service operator | What server-side copies remain after deletion? | Retention terms, deletion records or an independent audit |

[Playwright contexts](https://playwright.dev/docs/browser-contexts) isolate test state within a browser. [Firefox storage partitioning](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning) addresses a different boundary by separating third-party state according to the top-level site. Neither observation can answer the provider-retention question.

## Four products and one specific question

**Where may a profile persist after the browser closes?** This table is a review of vendor documentation on 15 December 2026. The cited pages describe features. No product was installed or audited for this comparison.

| Product | Documented behavior | Still unknown from this source |
| --- | --- | --- |
| [Kameleo](https://help.kameleo.io/article/77-what-traces-does-kameleo-leave-is-the-data-online-or-offline) | Local profiles primarily use a workspace on the device. Cloud profiles use vendor servers. | Which metadata travels in each mode and how long deleted records remain in backups |
| [GoLogin](https://support.gologin.com/en/articles/14404855-profile-synchronization) | Cloud synchronization can include cookies, local storage and extensions. Normal closure uploads the latest profile state. | What survives a failed sync or a change in team access |
| [AdsPower](https://help.adspower.com/docs/global_settings) | Data Sync can share selected data in the cloud. Team members can have different rights to update it. | Which settings apply by default to a given plan, and whether former members retain copies |
| [Octo Browser mobile](https://docs.octobrowser.net/en/mobile/profiles/profiles-settings/) | Selected profile data syncs after a profile stops. Available categories differ between iOS and Android. | Whether a specific desktop release has equivalent settings |

A team with a local-storage requirement has a documented local mode to investigate in Kameleo. The other cited pages explain cloud functionality. The availability of a fully local workflow remains an open question for those entries. The table cannot establish any product’s anonymity or overall security.

## A small isolation test

On an owned test page, set a harmless display preference in A. Open the same page in a fresh B before signing in. Record the preference there, reopen A, then check A after a restart. Use a separate trial for any approved sync feature. Never use real credentials or research records for this exercise.

| Hypothetical result | Interpretation |
| --- | --- |
| A remembers compact view, B shows the default | Consistent with separation for this preference in the observed session |
| A and B both show compact view | Check how the test page stores its preference and whether a shared account supplied it |
| A forgets the preference after restart | There is no evidence of persistence across that restart |
| A second device receives the preference | Confirm which synchronization service or application account carried it |

Record the exact build, OS, profile type, settings and observation date. A conclusion about one preference should stay limited to the storage mechanism tested.

## Assessing a browser derivative

For a modified browser, record its upstream project, published build identifier, release date, update history and available independent reviews. Distinguish a browser distribution from a profile manager, its SDK and a synthetic-data library. A feature described by one component may be absent from another.

For example, [GoLogin’s Node.js SDK](https://github.com/gologinapp/gologin) documents an integration. Its existence cannot establish a retention period. Questions about whether two visits can be correlated require a different kind of evidence.

**Next reading** · [How to read a fingerprinting study](../fingerprinting/reading-a-study.md) · [Research library](../research/reading-list.md)
