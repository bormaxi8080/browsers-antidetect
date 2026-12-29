# Contributing to Browsers & Antidetect

Write in English. Begin with a question a reader can actually answer, then give the answer and its limits. A correction to a citation or an example of a failed test can be as useful as a new chapter.

## Submitting a change

1. Find the closest entry in the [index](docs/index.md). Search by the former name or repository owner as well as the product name.
2. Edit the relevant article or add one under `docs/`. Link it from the index and include new pages in `mkdocs.yml`. Use relative Markdown links with the file extension so the same pages work on GitHub.
3. Cite the primary source next to the claim. Give the platform, review date, build or paper version when they affect the answer. Old studies should retain their historical context.
4. Describe what changed, what you checked and what is still unknown in the pull request. Disclose any affiliation with a featured product.

## Match the evidence to the claim

| Evidence | Include |
| --- | --- |
| Standard or draft | Document status and the relevant section |
| Maintainer documentation | Supported feature, version and platform |
| Vendor statement | Exact product or plan, what the vendor says and any unresolved questions |
| Study | Population, sampling method, measurement, time span and limitations |
| Local observation | Input, browser build, OS, interaction, expected result, actual result and date |

Preserve contrary evidence. If two sources disagree, compare versions, defaults, account type and sample first. Mark a missing check as **unknown**. Reserve **archived** for a repository its owner has actually archived.

## Maintaining the reference guides

Add a product to the [browser directory](docs/browsers/directory.md) or [profile manager directory](docs/antidetect/directory.md) according to its primary role. Link the publisher, describe a specific capability and name any platform limitation. Keep former names findable. Mark a retirement or change of ownership with its source and date.

Use the [release directory](docs/browsers/releases.md) for live version sources. Avoid a manually maintained list of “latest” build numbers. When changing a reference, verify its destination and date the review of that entry. For diagnostics, name the observer and the unit being counted.

## Keeping the catalog current

Update the relevant [YAML file](data/README.md) when you add or revise a resource. Keep the same identifier after a rename. Use the original bookmark ID for a direct match. For partial coverage or exclusions, record a reason in [review.yaml](drafts/review.yaml). Leave the dated inventory intact.

Run `.venv/bin/python scripts/catalog.py --write` after changing the inputs. Check the [catalog](docs/research/catalog.md) and [tracker](drafts/STATUS.md) before committing. Run `.venv/bin/python scripts/catalog.py` and `.venv/bin/python -m unittest discover -s tests` to check the results. Review external links separately.

The [Guide checks workflow](.github/workflows/guide.yml) runs the same validation, tests and strict site build for pull requests and pushes to main. It has read-only repository access and does not deploy the site.

## Examples and review

Use synthetic data, owned sites or explicitly authorized test environments. Keep examples small enough for someone else to inspect. Never commit real session exports, tokens, personal records or raw browsing histories. Avoid bypass recipes, target-specific evasion tests and unsupported product rankings.

Install the documentation dependencies as described in the [README](README.md). Run `.venv/bin/python -m zensical build --strict`, inspect the changed pages, and follow their source links. A successful build checks internal references. Review external sources separately to confirm that they still support the text.

If the sample pages change, check both states of the [dashboard exercise](docs/research/dashboard-coverage.md) and the [static article](docs/extraction/html-or-browser.md). Update expected results alongside the examples. Keep generated site files out of commits.

## Reviewing sources

Run `.venv/bin/python -m scripts.maintenance` for local reports. Read [the maintenance guide](reports/README.md) for the network review schedule, outputs and interpretation rules. A scheduled result is a lead. Keep the last human review date until a reader has checked the source and the associated claim. Add new articles to the [README](README.md) and navigation in the same change.

## Releases

[VERSION](VERSION) holds the most recent published version. We adapt [semantic versioning](https://semver.org/) to the guide. The public interface consists of article paths, stable catalog identifiers and the meaning of data fields.

- A patch corrects wording, citations, broken links or data without changing that interface.
- A minor release adds compatible chapters, records or optional fields. During the initial 0.x series, document any breaking change and its migration under a new minor version.
- Version 1.0.0 marks the first stable interface. After that, removing paths or changing required data incompatibly calls for a major version.

Add reader-facing changes under **Unreleased** in the [changelog](CHANGELOG.md). For a release, move those notes to a dated section, update VERSION and the README version link, then run the checks above. Commit the tested tree and create an annotated Git tag using the version prefixed with `v`. Publish the commit and tag together. If a published version needs a correction, make a new release and leave the existing tag in place.

For site changes, follow the [public build, browser tests and compatibility policy](SITE.md). Confirm that Guide checks and Pages has completed its public verification step after pushing a release.

### Catalog history

After updating VERSION and before tagging, compare with the previous local annotated tag. For example, the 1.9.0 snapshot uses `python -m scripts.release_diff v1.8.2 2026-12-29`. Inspect the new file in reports, regenerate icon coverage, and run the tests. Preserve earlier snapshots. The comparison uses local Git objects and the working YAML files. No network is needed once the tag is available.

Record a specific field citation in `data/evidence.json` only when the source appears on the same record and supports the field. Include platform or edition limitations in the guide. CI checks each documented field against the 1.9.0 baseline. Review a legitimate removal explicitly and document its reason before updating the regression test.
