# Browser ownership map

Who owns the company, who maintains the source and who provides a particular package? Use different relationships for each answer. This map is a selection of documented relationships reviewed on 15 December 2026.

```mermaid
flowchart LR
  Foundation[Mozilla Foundation] -->|owns| Corporation[Mozilla Corporation]
  Corporation -->|develops| Firefox
  Atlassian -->|acquired| BC[The Browser Company of New York]
  BC -->|product| Arc
  BC -->|product| Dia
  Tor[Tor Project] -->|collaboration| MB[Mullvad Browser]
  Mullvad -->|collaboration| MB
```

| Relationship | Evidence | Limit |
| --- | --- | --- |
| Foundation and subsidiary | [Mozilla governance](https://www.mozilla.org/en-US/about/governance/organizations/) identifies the Foundation and its wholly owned Corporation. | A Firefox derivative may have a separate distributor. |
| Acquisition | [Atlassian's annual filing](https://www.sec.gov/Archives/edgar/data/1650372/000165037226000036/team-20260630.htm) dates the purchase of all outstanding equity of The Browser Company of New York to 20 October 2025. [The Browser Company](https://www.thebrowser.company/) identifies its products. | Use the closing date for control. Preserve individual product support notices separately. |
| Collaboration | [Tor Project on Mullvad Browser](https://support.torproject.org/mullvad-browser/faqs/what-is-mullvad-browser/) describes a joint effort. | Collaboration alone establishes no transfer of equity. |
| Downstream packaging | [Fedora's IceCat package](https://packages.fedoraproject.org/pkgs/icecat/icecat/index.html) names a distributor and links upstream. | A package maintainer need not control the upstream project. |

For an acquisition, keep the legal names of both entities, announcement and closing dates, source passage and the affected product line. If a privacy notice identifies another data controller, record that separately with its effective date.

[Timeline](timeline.md) · [Supply chain](supply-chain.md)

## What the catalog flags mean

Open a profile to see the named organization, evidence type, source and review date. The [country filter](https://browsers.osintech.dev/#catalog?country=Norway) can be combined with the evidence type. [Vivaldi](https://vivaldi.com/contact/) identifies an Oslo headquarters. [Kameleo](https://kameleo.io/about-us) describes its founding in Budapest. [Waterfox](https://www.waterfox.com/docs/policies/company-information/) identifies its developer’s registered office.

An address does not establish where contributors live, where data is processed, which entity contracts with a particular customer or whether a product is safe. Retired products may show a publisher’s present address. Leave conflicting or multinational attributions open unless the relevant entity and role are clear.

## Reading historical addresses

The [Arc terms](https://start.arc.net/terms-of-use) and [Dia terms](https://www.diabrowser.com/termsofuse) identify a Brooklyn address for The Browser Company. The address field describes those agreements. The acquisition timeline answers a different question. For Netscape Navigator 9, the [2007 headquarters move](https://www.washingtonpost.com/archive/national/2007/09/18/aol-moving-executives-headquarters-to-new-york/696dd05d-3b93-4e3c-b6a9-0a256d47d573/) describes AOL during the product’s lifetime.

[Floorp](https://docs.floorp.app/docs/other/faq/) describes the main location of a community. [KDE e.V.](https://ev.kde.org/whatiskdeev/) describes a representative association. Its registration alone cannot establish a single developer country for every KDE browser.
