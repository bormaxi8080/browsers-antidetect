# How much can a saved page tell you about its software?

Use publisher statements and the artifacts already approved for the study. Separate the application that generated a document from the service that delivered it and the browser that displayed it.

| Evidence | What a reviewer may say | Limit |
| --- | --- | --- |
| Publisher's release record | The publisher attributes this edition to a named application. | Preserve the release date and scope. |
| [Generator metadata](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name) in saved HTML | The document declares a generator. | A copied template or later edit can preserve an obsolete label. |
| [Server field](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server) in an approved archived response | A component supplied a self-description. | A delivery intermediary can supply that field. It cannot establish the original authoring tool. |
| Visible styling and names | The page resembles a familiar design. | A visual resemblance is weak evidence of implementation. |

## An honest unknown

The [local article](../examples/article.html) contains a title, a date and inline CSS. It contains no generator declaration. There is no accompanying HTTP transaction. The defensible result is **generator unknown, server unobserved**. The title and two paragraphs are still suitable for a [content comparison](../extraction/content.md).

In a historical report, compare the original response with any changes made by the replay service. Document the origin of a label before treating it as evidence.

[Historical research](web-intelligence.md) · [Report template](report-template.md)
