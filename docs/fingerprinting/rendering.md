# What changes a rendered result?

The same source document can yield different output across engines or during a single load. Separate input differences, layout, rendering and presentation before attributing a difference to hardware.

| Surface | What it represents | Why observations may differ |
| --- | --- | --- |
| [Canvas](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API) | Drawing operations on a bitmap | Text rasterization, fonts and implementation choices can affect output. |
| [WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API) | A graphics context exposed to the page | Supported features and limits depend on the implementation and graphics path. |
| [WebGPU](https://www.w3.org/TR/webgpu/) | An adapter and device abstraction | Exposed features and limits are subject to browser and platform policy. |
| [Web Audio](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) | A graph of audio processing operations | Sample rate and processing decisions can influence results. Audio processing does not imply microphone access. |
| [Fonts](https://www.w3.org/TR/css-fonts-4/) | Face selection, loading and fallback | A late font load can change wrapping within the same visit. |
| [Screen](https://developer.mozilla.org/en-US/docs/Web/API/Screen), [layout viewport](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerWidth) and [visual viewport](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport) | Different view boundaries | Resizing, zoom and an on-screen keyboard can affect them differently. |

## Compare a layout without collecting identifiers

Open the [static article](../examples/article.html) in a wide and a narrow window. Write down whether the title, paragraph text and line breaks changed. The line count can vary while the extracted article stays identical. Preserve the source and a categorical result. A persistent device-level identifier would add no evidence to this check.

A rendering discrepancy supports a compatibility question. To estimate distinctiveness, define a population and a [measurement](measurement.md) first.
