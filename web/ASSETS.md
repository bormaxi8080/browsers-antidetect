# Site assets

- DM Sans variable Latin from [Fontsource](https://github.com/fontsource/fontsource), package `@fontsource-variable/dm-sans` 5.3.1. [SIL Open Font License](assets/dm-sans-LICENSE.txt).
- The SVG sprite contains icons from [Lucide](https://github.com/lucide-icons/lucide), `lucide-static` 1.92.0. [Licenses](assets/lucide-LICENSE.txt).
- Product icons identify their respective software. See [the icon registry](../data/icons.yaml) for the source, review date, format and SHA-256 of each mark. Each trademark belongs to its owner. Display here does not imply endorsement or grant a right to redistribute a brand.
- The project mark and globe illustration are original SVGs. Topics use the local Lucide sprite.
- The README, catalog and field guide use the local [OSINTech Yellow badge](assets/buy-me-a-coffee.svg) from OSINTech 1.17.0.

All assets are served locally. The catalog requires no external font provider or icon API.

## How to add a logo

1. Verify the exact product and edition on the publisher's site or in its source tree. Prefer the official symbol. Check the brand guidelines, preserve the original colors and record any special conditions in `note`. Do not substitute a corporate parent, unrelated app or hosting platform.
2. Store the original file at `web/assets/marks/<group>/<id>.<format>`. Prefer a square SVG or a transparent PNG at 128 pixels or larger. Preserve a smaller original when that is the only reliable source.
3. Add the catalog ID under `logos` in [data/icons.yaml](../data/icons.yaml). Use an HTTPS source, a quoted ISO review date and `usage: identification`. Compute the SHA-256 over the actual local file. Set `plate` to `light` or `dark` only when contrast requires a backing.
4. Build and run the [site tests](../SITE.md). Check the light and dark renderings, particularly thin strokes, internal lettering and white shapes. File changes require a new review.

A record without a verified logo uses a topic symbol from the same local sprite as the navigation. The sprite also supplies the fallback if a file cannot load. All four views use the same renderer. Featured order has no effect on icon selection.

## Browser sources

The browser collection includes [Browser Logos](https://github.com/alrra/browser-logos), manufacturer sites, project repositories and named distribution or testing projects where the upstream icon was unavailable. The registry identifies the precise source of each file. Some historic products have only a small site icon. A logo has no bearing on the maintenance status of a product.

SVG files retain their artwork and any included notices. Whitespace at line endings is normalized. Where a vendor embeds a PNG in an SVG wrapper, the registry notes the use of the original PNG bytes. A contrast backing is CSS applied outside the original artwork.

## Tools and references

The linked sources include official project repositories, publisher brand kits and product listings. A store icon can depict a specific platform. A related edition or service is labeled in the registry when used to identify the project. A generic code-hosting logo, a sponsor image or a documentation theme mascot is insufficient evidence of a project identity.

## Papers, standards and historical references

Use the `topics` mapping to identify the subject of a document, dataset, protocol or collection. A calendar marks a schedule, an archive marks historical materials and a paper or book marks research. These illustrations convey subject matter. The visual label is decorative because each link includes the resource name.

For discontinued products, keep the original name and artwork. Arc and Bromite use their own publisher icons. For an archived integration without a standalone mark, retain the archive or history symbol. Do not borrow the identity of a successor or of a supported browser. Track uncertain matches in [TODO](../TODO.md).

## Blood Browser

The [official website](https://bloodbrowser.context.dev/) uses the [Context.dev app icon](https://github.com/context-dot-dev/blood-browser/blob/122090ecb96fc79dd2f4f1afed855645023bce49/apps/web/public/brand/context-dev-app-icon.svg) as its [favicon](https://github.com/context-dot-dev/blood-browser/blob/122090ecb96fc79dd2f4f1afed855645023bce49/apps/web/app/layout.tsx). The local SVG is unchanged and identifies this entry. Context.dev owns the artwork and [excludes its brand assets from the MIT license](https://github.com/context-dot-dev/blood-browser/blob/122090ecb96fc79dd2f4f1afed855645023bce49/THIRD-PARTY.md).
