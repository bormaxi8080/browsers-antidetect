# Public catalog

## Local build

Use Python 3.12 with [the pinned documentation dependencies](requirements-docs.txt). Run from the repository root.

```sh
python scripts/catalog.py
python -m unittest discover -s tests
python -m zensical build --strict --clean
python -m scripts.portal
python -m http.server --bind 127.0.0.1 --directory dist 8000
```

Zensical renders the guide. The portal build reads its section index, checks every navigation target and prepares a clean `dist/` directory. Serve only this directory. The guide lives at [guide/](http://127.0.0.1:8000/guide/). Links are project-relative so the same files work under a GitHub Pages repository path.

## Public files

| File in the built site | Contents |
| --- | --- |
| `downloads/catalog.json` | Version, schema, group labels, release history, CSV columns and complete records. Each has a stable ID, a group and a relative guide path. |
| `downloads/catalog.csv` | One row per record. UTF-8 with BOM, quoted cells, blank unknowns, nested lists as compact JSON. Text starting with spreadsheet operators receives a protective apostrophe. |
| `downloads/statistics.json` | Counts by group and status, plus numbers with a linked repository or documented platform variants. Counts describe coverage. |
| `downloads/{group}.yaml` | Original [reviewed data](data/README.md) for each group. |
| `downloads/references.bib` | Citations generated from the publications dataset. |
| `sections.json` | Searchable guide sections with text, article titles and anchor links. Regenerated on each build. |

The [draft archive](drafts/README.md) and unreviewed items stay in the repository. They are excluded from site packaging. Generated pages and downloads are build artifacts. Change their sources and run the build again.

## Explore and test

Open [the local catalog](http://127.0.0.1:8000/). Use `/` to focus search. Try a product alias, an engine name or a phrase from a chapter. Library searches the indexed text and links directly to sections. Choose a category to narrow the catalog. Copy a record link or bookmark a filtered view. Saved IDs stay in this browser's local storage and are excluded from shared links.

Use Node.js 22 and run `npm test` after building the portal. These tests exercise the actual generated JSON. The interface uses native modules and [local assets](web/ASSETS.md).

For browser tests, run `npm ci`, `npx playwright install chromium` and `npm run test:browser`. Set `CHROME_CHANNEL=chrome` to use an installed Chrome. Tests start a loopback server on port 4173 under the Pages project path. Set `CAPTURE=1` to keep screenshots in the ignored screenshots directory.

## Filtering, comparison and export

Filters intersect. Platform, engine and JavaScript runtime must belong to one variant. A blank field does not match a selected value. A record can list several storage modes or channels across its product family. The release link is the publisher's source. Review dates are editorial dates.

Choose **Compare** on up to four cards and open **Compare** in the header. Comparison IDs travel in the URL. Remove a column with its close button. Use **Back to catalog** to preserve selections and filters. The export menu on the catalog downloads all matching records, including later pages. On the comparison page it downloads just the selected columns as records. Both use the same JSON envelope and CSV columns as the full dataset.

## Ecosystem

Family and ownership graphs use the labeled edges from the [family tree](docs/browsers/family-tree.md) and [ownership map](docs/browsers/ownership.md). The builder reads the simple Mermaid form `A[Optional label] -->|relationship| B`. It rejects unfamiliar edges. Select a node to see incoming and outgoing relationships, then follow the evidence link for limitations.

The [timeline](docs/browsers/timeline.md) is a three-column table. Keep one linked event per row and preserve date precision. The portal extracts these records into `ecosystem.json`. Category and status charts derive their counts from the published records. Each bar opens the matching catalog view.

## Accessibility and history

Use Tab to reach the skip link, `/` to focus search, Escape to close the filter dialog and Enter to follow a focused result. On phones, use the Menu button and category selector. Scroll wide comparisons horizontally. Records and diagrams use real links. The theme button starts from the system preference and remembers overrides on this device. The guide has its own theme control.

Downloads lists source snapshots by release. A tag preserves the corresponding documentation and data in GitHub. Historical builds can be regenerated from the release's own instructions when available. Older tags predate the web interface.

CI runs Chromium journeys under the repository prefix, checks phone layouts, and runs axe on the catalog in light and dark modes. These automated checks cover selected WCAG criteria. Manual review with screen readers and real devices remains useful.

The packaged guide keeps its repository links and omits the theme's live GitHub statistics widget. Browsing the tested catalog-to-guide journey requires only the static host. Outbound links still open their external destinations when selected.
