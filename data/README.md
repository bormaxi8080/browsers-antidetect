# Resource catalog

The eight catalog YAML files describe resources discussed in the [field guide](../docs/index.md). Each file is a list. A project gets one stable identifier even when it appears under several bookmarks or has changed names. The article supplies the explanation and evidence. The structured record supplies the lookup fields.

| Field | Meaning |
| --- | --- |
| `id` | Unique lowercase identifier with hyphens. Preserve it across renames. |
| `name`, `category` | Display name and principal role in the linked article |
| `aliases` | Optional list of other names that a reader might search for |
| `website` | HTTPS source cited in the article. This can be a specific manual, a paper, a store listing or the project's repository. |
| `github` | Optional repository URL for the project or a relevant component, such as a test suite |
| `license` | License identifier reported for that repository by GitHub at review time. Check the actual license files for the revision and component you use. This field does not describe a hosted service's terms. |
| `engine` | Rendering family or port for the indicated build or platform, where documented |
| `status` | `listed` means the guide covers the resource. `archived` refers to a repository marked archived. `in-development`, `preview`, `retirement-announced` and `retired` describe a dated project or product state. |
| `reviewed` | Quoted ISO calendar date of the editorial review. This date says nothing about installation, support or performance. |
| `article` | Path from the repository root to the relevant Markdown page |
| `inventory` | List of original bookmark IDs that directly correspond to this entry. An empty list is valid for a supplementary source. |

Use `null` for an unrecorded or inapplicable repository, license or rendering engine. A missing license field value makes no statement about reuse rights. Avoid generalizing a desktop engine to every mobile distribution.

## Provenance

The [dated inventory](../drafts/2026-12-15/osintech-source-inventory.md) counts bookmark occurrences. For example, the `isbot` record lists both B053 and P009. A reference to a related fork or management application can leave the original question open. [Review decisions](../drafts/review.yaml) keep those partial matches separate from direct matches and document exclusions. An unassigned occurrence stays pending with its original editorial note.

## Rebuild and check

After installing [the documentation dependencies](../README.md#read-locally), run the following commands from the repository root.

```sh
.venv/bin/python scripts/catalog.py --write
.venv/bin/python scripts/catalog.py
.venv/bin/python -m unittest discover -s tests
.venv/bin/python -m zensical build --strict --clean
```

The first command regenerates the [reader catalog](../docs/research/catalog.md), [draft tracker](../drafts/STATUS.md), [bibliography](../docs/research/bibliography.md) and [BibTeX](../docs/research/references.bib). Review and commit them with their source changes. The second command reads the files without modifying them. It checks field types, dates, unique IDs and source URLs, article citations, navigation, bookmark assignments, generated content, the example digest and version references.

The commands above run offline after installation. [Scheduled source checks](../reports/README.md) also inspect public links, release feeds and GitHub metadata. Open the sources during review to check availability, ownership, renames and whether the content still supports a claim. For a renamed project, keep its identifier, add the old name to `aliases` and update the article, URLs and review date together.

## Publication records

The publications file adds a required `citation` block. Keep title, author list in publication order (editors for guidance), year, venue, topics, finding and limitation together. Use `website` for the paper or companion site and nullable `doi`, `code` and `dataset` fields for corroborated identifiers and artifacts. A null DOI indicates no verified value in this catalog. Confirm the bibliographic record with the publisher before export. The export keys are the stable catalog IDs.

## Optional details

The `details` mapping supplements the original fields. Keep the stable `id` and cited primary URL when adding product details. Record the browser target for tools that control a separate browser. Editorial dates follow Asia/Almaty.

| Field | Interpretation |
| --- | --- |
| `summary`, `publisher` | Short editorial description and the project or organization that distributes it |
| `model` | Distribution model for the named product. A public component repository alone cannot determine this value. |
| `variants` | Each entry binds a list of platforms to one engine and JavaScript runtime. A null component means the version or implementation is unresolved. |
| `homepage` | Optional project, distribution or documentation landing page when the cited source is more specific. |
| `repositoryScope` | What the GitHub link covers, especially when it contains an SDK, a mirror, a single edition or historical code. |
| `licenseNote` | Additional licensing evidence for repositories with multiple terms, exceptions or no single GitHub license identifier. |
| `channels`, `storage` | Documented release lines and profile storage modes. Check each platform and service plan before drawing a conclusion. |
| `releases`, `sources` | Release reference and supplementary evidence URLs. Use HTTPS and retain the primary citation in the guide. |

An omitted field means unrecorded or inapplicable. Filters must match operating system, renderer and script engine within the same variant. For example, the DuckDuckGo record ties Android to its WebView and macOS to WebKit. Matching a field from each of those rows would invent an unsupported combination.

## Editorial coverage

Release and Pre-release indicate published builds and preview builds. GitHub release labels refer to the linked repository. Their presence does not imply ongoing support. Local storage can coexist with optional synchronization. The storage field describes profile or browser state, independent of logging and telemetry. A missing field can mean that no evidence has been reviewed or the property does not apply.

Every published item has a short English summary. The linked article supplies context and limitations. For records with platform evidence, inspect the additional primary sources in `details.sources`. The publisher field may identify a project or brand. It does not establish beneficial ownership. A model describes the product distribution, while a license may apply to one named repository only.

A platform records an environment documented for a named edition. A controller may run on one system and manage a browser elsewhere. Leave its engine blank if the deployment relationship is unclear. Storage labels describe available modes across the product, with plan and component limitations in the linked review. Review dates track editorial review, independently of automated availability checks.

## Web artwork

[icons.yaml](icons.yaml) is a separate presentation registry. Each catalog ID can point to one product mark or one topical pictogram. When neither is assigned, the group default applies. The public JSON includes the local path and contrast backing for product artwork, and the fallback symbol for every entry. CSV columns are unchanged. See the [asset review procedure](../web/ASSETS.md).
