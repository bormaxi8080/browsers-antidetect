# Which Firefox branch is the baseline?

[Mozilla's history](https://www.mozilla.org/en-US/about/history/) traces the project back to the release of Netscape source code. For today's comparison, begin with [Gecko](https://firefox-source-docs.mozilla.org/overview/gecko.html), [SpiderMonkey](https://spidermonkey.dev/docs/) and a named release branch.

| Target | Distinction to preserve |
| --- | --- |
| [Firefox and ESR](https://www.firefox.com/en-US/releases/) | Select the appropriate release line before comparing maintenance versions. |
| [LibreWolf](https://librewolf.net/docs/faq/) | Identify distributor defaults, extension set and package source. |
| [GNU IceCat in Fedora](https://packages.fedoraproject.org/pkgs/icecat/icecat/index.html) | The package describes an ESR base and additional extensions. Package revision and upstream version answer different questions. |
| [GeckoView](https://mozilla.github.io/geckoview/) | An Android host integrates a rendering component. Record the host and library versions. |

## A reproducibility trap

A current release build renders a page that fails in an ESR derivative. Test the corresponding upstream ESR release next. If both ESR builds fail, document the branch difference before investigating distributor preferences. If the ESR base cannot be established, leave the attribution open.

[Product directory](directory.md) · [Maintenance evidence](update-maintenance.md)
