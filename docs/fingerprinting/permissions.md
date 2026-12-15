# What does a page have permission to observe?

A web application sees a policy-dependent view of the environment. A successful API call does not establish the physical inventory of the machine.

| Interface | Interpretation boundary |
| --- | --- |
| [Device memory](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deviceMemory) | An approximate value where supported. Avoid treating it as installed RAM. |
| [Hardware concurrency](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/hardwareConcurrency) | A logical processor count exposed to the browser. The reported number can be reduced. |
| [Media devices](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/enumerateDevices) | The list depends on permissions, context and policy. Missing labels alone cannot demonstrate missing devices. |
| [WebRTC peer connections](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection) | A communication interface subject to network and privacy policies. See [address handling considerations](https://www.rfc-editor.org/rfc/rfc8828.html). |
| [Permissions API](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API) | A permission state for a supported feature in a given context. A grant does not establish that the feature was used. |
| [State partitioning](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning) | A storage boundary can depend on the top-level site. A missing preference alone cannot prove deletion. |

## A privacy-preserving review

A support ticket says a conference page showed no microphone names. Record whether it ran inside another page, whether the browser reported a permission decision and whether the feature was supported. Keep the list contents and device identifiers out of the ticket. A permission failure and a disconnected microphone require different follow-up evidence.

[Privacy designs](privacy-comparison.md) · [Web observations](web-observations.md)
