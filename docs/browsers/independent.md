# Independent engines and alternative implementations

What would another implementation add to a comparison? First decide whether the study requires a complete browser, an engine library or a text view.

| Project | Useful question | Evidence boundary |
| --- | --- | --- |
| [Ladybird](https://ladybird.org/) | Does a separate implementation reproduce a layout result? | Pin the development revision and list missing features. |
| [Servo](https://servo.org/) | Can an embedding application render the test document? | Record the shell or embedding host and enabled features. |
| [Goanna in Pale Moon](https://www.palemoon.org/) | Which behavior appears in this particular desktop release? | A different engine name alone cannot establish independent ancestry. |
| [NetSurf](https://www.netsurf-browser.org/) | Which content remains usable with a compact implementation? | Preserve the platform port and capabilities available in the build. |
| [Lynx](https://lynx.invisible-island.net/) | Is the source understandable as text? | A text view cannot settle a visual layout question. |

Open the [static article](../examples/article.html) and check the headline, visible date and two paragraphs separately. Then inspect the [scripted example](../examples/bookmarks.html). A host that cannot populate the second document should be recorded as unsupported for that task. Zero observed rows in such a run says nothing about the underlying collection.

[Family tree](family-tree.md) · [Content extraction](../extraction/content.md)
