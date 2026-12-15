# What survives closing a tab?

A browser profile is a collection of state and preferences. A tab, an origin, a top-level site and a synchronized account each create a different boundary. Decide which one a question concerns before interpreting a result.

[Chromium’s user data overview](https://chromium.googlesource.com/chromium/src/+/main/docs/user_data_dir.md) and [Mozilla’s profile guide](https://support.mozilla.org/en-US/kb/profiles-where-firefox-stores-user-data) explain the application-level model. Web applications see narrower storage interfaces.

## Storage and lifecycle

| Mechanism | Typical purpose | Boundary and caveat |
| --- | --- | --- |
| [Cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) | Send eligible state with HTTP requests. | Domain, path, expiry and cookie policies determine applicability. Session restoration can affect lifetime. |
| [sessionStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage) | Keep a draft during one page session. | Scoped by origin and top-level browsing context. It normally survives reloads. A new window with an opener can begin with a copy. |
| [localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API) | Retain small preferences across visits. | Normally shared by same-origin documents in the same storage partition. Clearing data, private mode or policy can change persistence. |
| [IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API) | Store structured application records. | Transactions and object stores belong to the relevant storage key. Quotas and eviction can affect availability. |
| [Cache Storage](https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage) | Hold named collections of request and response pairs. | Applications control entries. This store is separate from the browser’s automatic HTTP cache. |
| [Service workers](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API) | Handle events and mediate fetches within a registration’s scope. | A registration can persist while the running worker stops. Its caches and registration have separate lifecycles. |

An origin includes scheme, host and port. [Storage partitioning](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning) can add the top-level site to the key for embedded content. This matters when an embedded component appears on two different sites.

## A controlled preference exercise

Use a disposable profile on a test origin that you own. Imagine a demo app that stores the text “compact” as a local preference and “draft” as a page-session note. Keep server-side sign-in and sync out of this trial. The following are expectations under ordinary first-party storage rules.

| Action | Local preference | Session note |
| --- | --- | --- |
| Reload the original tab | Present | Present |
| Open the URL independently in a new tab of the same profile | Present | Normally absent |
| Open the URL in a fresh, independent profile | Absent | Absent |

A duplicated tab can copy state. A restored session may also change the outcome. Record how you opened each window. Avoid relying on local file URLs for an origin-based comparison.

Now compare the [bookmark exercise](../examples/bookmarks.html). It keeps the expanded state in the current document. A fresh load shows ten entries because the page initializes that view. That result alone tells you nothing about whether cookies or other storage were cleared.

*References checked 15 December 2026.* [Profile boundaries](../antidetect/profile-boundaries.md) · [Managed browser architecture](../antidetect/architecture.md)
