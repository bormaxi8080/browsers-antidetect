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
