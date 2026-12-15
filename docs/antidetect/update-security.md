# Did the browser component change?

Record three version histories in parallel. A manager update can change permissions, a browser update can alter rendering and a service update can change synchronization. Each requires its own evidence.

| History | Primary evidence | Common uncertainty |
| --- | --- | --- |
| Manager or desktop client | Package release and installed version | A newer shell may open an older profile engine. |
| Browser component | Core name, upstream family and revision | A product version alone cannot settle patch coverage. |
| Service and data format | Migration notes, policy date and backup compatibility | The service can change between two identical client builds. |

[GoLogin](products/gologin.md) documents app and Orbita updates separately. [Multilogin](products/multilogin.md) illustrates why the selected core matters even under one publisher. [Octo Browser](products/octo-browser.md) illustrates the difference between changelog evidence and mobile profile settings.

For an advisory, identify the affected component, find a publisher statement about its build, then verify the installed revision. Leave applicability **unknown** if any link is missing. Preserve a dated record of the uncertainty.

[Advisory directory](../browsers/security-advisories.md) · [Supply chain](../browsers/supply-chain.md) · [Comparison](comparison.md)
