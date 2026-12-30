# Browser Intelligence Database migration

[Database](https://browsers.osintech.dev/#database) · [API v1](API.md) · [v2 manifest](https://browsers.osintech.dev/api/v2/index.json) · [Field mapping](https://browsers.osintech.dev/api/v2/mapping.json)

## Choose a contract

Existing clients can stay on `/api/v1/` and `/downloads/catalog.json`. Both retain schema 1. The project version and the API schema number change independently. CSV columns keep their order. Existing profile links, bookmarks and catalog IDs remain valid.

For new integrations, use `/api/v2/database.json`. Schema 2 replaces the ordered records array with a resource object keyed by catalog ID. Each value contains six groups and an optional evidence array. Code expecting a flat v1 record must migrate before changing endpoints. Company and release indexes remain available through v1.

## Identity and fields

The catalog slug identifies the same resource across releases. Treat it as opaque. Never derive it from a display name or domain, reassign a retired ID or merge two editions on the basis of their names. A rename keeps its ID. A distinct edition needs editorial review and a new ID. The namespaced key adds the literal prefix `resource:` to the slug. Use the bare slug for URLs, object keys and database joins.

| API v1 fields | API v2 location |
| --- | --- |
| id, name, aliases | identity |
| group, category, status | classification |
| website, github, profile, guide | links |
| engine, license, details, citation, profileFacts, alternatives | attributes |
| reviewed, quality, fieldSources | review |
| access, extensionPackages, automationConfigs | editions |
| privacyEvidence | evidence |

Nested values retain their v1 meanings. A missing optional key stays absent. Null represents an explicitly empty value. An empty array has zero entries. Use the [schema](https://browsers.osintech.dev/api/v2/schema.json) for the envelope and resource definition. Individual records use the same definition at `resources/{id}.json` relative to the v2 root.

## Migrate an importer

Download the [JSON database](https://browsers.osintech.dev/api/v2/database.json) and [mapping](https://browsers.osintech.dev/api/v2/mapping.json) from one publication. Check the manifest version, then verify both byte digests against [checksums](https://browsers.osintech.dev/api/v2/checksums.json). The manifest covers files relative to the v2 root except itself. Checksums detect inconsistent downloads. They do not authenticate the publisher.

```python
import json
from pathlib import Path

data = json.loads(Path("database.json").read_text())
assert data["schema"] == 2
for slug, item in data["resources"].items():
    assert item["identity"]["id"] == slug
    assert item["key"] == "resource:" + slug
    print(slug, item["identity"]["name"], item["links"]["profile"])
```

Run both importers against the same publication. Compare sets of IDs, then compare each record using `scripts.database.legacy`. Preserve unknown optional fields when storing the original. Switch readers after all joins match. To roll back, restore the v1 endpoint and the original array parser. No remote writes or account migration are needed.

## SQLite model

Open [catalog.sqlite](https://browsers.osintech.dev/api/v2/catalog.sqlite) read-only. SQLite user version 2 ships four tables.

| Table | Key | Meaning |
| --- | --- | --- |
| resources | id | Current name, group_id, website and complete v2 record_json |
| findings | resource_id, ordinal | Topic, basis, review date, source and finding_json. Ordinals are local to one snapshot |
| fields | resource_id, field | Current editorial verification state for each audited field |
| membership | version, resource_id | ID present in that release. Removed IDs can be absent from current resources |

```sql
SELECT r.id, r.name, count(*) AS evidence_count
FROM resources AS r JOIN findings AS f ON f.resource_id = r.id
WHERE f.topic = 'Signature'
GROUP BY r.id, r.name
ORDER BY evidence_count DESC, r.id;

SELECT resource_id FROM membership WHERE version = '1.99.0'
EXCEPT
SELECT resource_id FROM membership WHERE version = '1.98.0';
```

## History and audit

[Membership](https://browsers.osintech.dev/api/v2/membership.json) reconstructs ID sets by reversing reviewed changes down to v1.8.2. Display names in the comparison use current profiles. Membership does not recover historical prices, policies or other field values. Use the full product snapshots listed in the v2 manifest for those values or consult tagged repository versions. Product snapshots contain the public v1 catalog projection and omit live channel observations.

[Audit results](https://browsers.osintech.dev/api/v2/audit.json) cover every current product and each field in the [quality model](SITE.md#catalog-data-quality-20). The build verifies the frozen v1.99.0 schema, paths, CSV order, IDs, profile URLs, top-level field types, migration round trips, membership counts and SQLite integrity. A successful structural audit says nothing about the accuracy of a vendor claim or the current reachability of an external link.
