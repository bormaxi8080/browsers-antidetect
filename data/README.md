# Resource catalog

The eight YAML files describe resources discussed in the [field guide](../docs/index.md). Each file is a list. A project gets one stable identifier even when it appears under several bookmarks or has changed names. The article supplies the explanation and evidence. The structured record supplies the lookup fields.

| Field | Meaning |
| --- | --- |
| `id` | Unique lowercase identifier with hyphens. Preserve it across renames. |
| `name`, `category` | Display name and principal role in the linked article |
| `aliases` | Optional list of other names that a reader might search for |
| `website` | HTTPS source cited in the article. This can be a specific manual, a paper, a store listing or the project's repository. |
| `github` | Optional repository URL for the project or a relevant component, such as a test suite |
| `license` | License identifier reported for that repository by GitHub at review time. Check the actual license files for the revision and component you use. This field does not describe a hosted service's terms. |
| `engine` | Rendering family or port for the indicated build or platform, where documented |
| `status` | `listed` means the guide covers the resource. `archived` refers to a repository marked archived. `in-development`, `preview` and `retirement-announced` describe a dated project or product state. |
| `reviewed` | Quoted ISO calendar date of the editorial review. This date says nothing about installation, support or performance. |
| `article` | Path from the repository root to the relevant Markdown page |
| `inventory` | List of original bookmark IDs that directly correspond to this entry. An empty list is valid for a supplementary source. |

Use `null` for an unrecorded or inapplicable repository, license or rendering engine. A missing license field value makes no statement about reuse rights. Avoid generalizing a desktop engine to every mobile distribution.

## Provenance

The [dated inventory](../drafts/2026-12-15/osintech-source-inventory.md) counts bookmark occurrences. For example, the `isbot` record lists both B053 and P009. A reference to a related fork or management application can leave the original question open. [Review decisions](../drafts/review.yaml) keep those partial matches separate from direct matches and document exclusions. An unassigned occurrence stays pending with its original editorial note.
