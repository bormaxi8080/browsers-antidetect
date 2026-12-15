# How to read a fingerprinting study

A fingerprint is a set of observations about a browser and its environment. A uniqueness percentage describes how those observations separate members of a particular sample. To interpret it, first identify the sample, the measurement method and the time span.

The [W3C guidance](https://www.w3.org/TR/fingerprinting-guidance/) distinguishes information available during ordinary communication from information a site obtains by actively querying the browser. [WebKit’s policy](https://webkit.org/tracking-prevention-policy/) also distinguishes tracking through stored state from techniques that rely on observable characteristics. Clearing saved data addresses only part of the problem.

Before comparing measurements, decide whether the observer sees [browser APIs and storage](browser-signals.md) or [network fingerprints such as JA3 and JA4](ja3-ja4.md). The denominator might be browser instances, connections or individual requests.

## Four measurements that often get confused

| Measurement | Question | Minimum evidence |
| --- | --- | --- |
| Uniqueness | How many browser instances have an observation seen only once in this sample? | A specified population and grouping rule |
| Stability | Does the same browser produce the same observation over time? | Repeated measurements and an interval |
| Linkability | Can observations from different visits be associated with the same browser? | Known relationships between visits and a method for checking false matches |
| Classification error | How often does a decision disagree with known labels? | A defined task, reference labels and error rates for each class |

A person can use several browsers. A device can be shared by several people. Keep the unit of analysis consistent from the sample description through the conclusion.

## Work through a five-browser example

The following labels are invented. Each row is a known browser instance measured twice. A repeated letter means that the recorded values were identical under this toy measurement.

| Instance | Monday | Friday |
| --- | --- | --- |
| A | blue | blue |
| B | blue | green |
| C | red | red |
| D | gold | red |
| E | grey | grey |

**Monday.** The group sizes are 2, 1, 1 and 1. Three of five instances are unique, or 60%. There are four distinct labels. Counting labels would give the wrong numerator.

**Friday.** The labels blue, green and grey are unique. Red is shared. The unique share is still 60%, even though two instances changed labels.

**Across visits.** A, C and E kept their labels, so exact stability is 3/5. Friday’s red label could refer to two instances. A method that matched both to Monday’s C would make at least one mistake. The unchanged uniqueness rate conceals that ambiguity.

There are no human or bot labels in this example. No classification accuracy can be calculated from it.

## Read an actual result

In [Mozilla’s study of almost 25 million Firefox release users](https://fingerprinting.study/), the estimated share of unique users under the Fingerprint Pro model fell from 75.7% to 46.8% with the protections studied for Firefox 143. That is a difference of **28.9 percentage points**. The same chart shows different values for the other modeled systems.

A defensible summary names the browser population, release and model. Treating the result as a universal probability that an individual can be recognized leaves out all three. See [Mozilla’s publication notes](https://blog.mozilla.org/security/2026/11/10/open-research-stronger-privacy-making-firefox-users-harder-to-fingerprint/) for the research context.

A second caution comes from [Assessing Web Fingerprinting Risk](https://research.google/pubs/assessing-web-fingerprinting-risk/). Measurements can be correlated. Two observations that always change together carry less combined information than two independent observations. Adding their separate entropy estimates may exaggerate risk.

## Compare goals before comparing browsers

- [Tor Browser](https://support.torproject.org/tor-browser/features/fingerprinting-protections/) describes grouping users into common configurations. Ask how large the relevant group is.
- [Brave’s design note](https://brave.com/privacy-updates/4-fingerprinting-defenses-2.0/) describes randomization scoped to sites and sessions. Ask which visits a comparison covers and whether the current build follows the documented design.
- [FP-Scanner](https://www.usenix.org/conference/usenixsecurity18/presentation/vastel) studied how privacy modifications can create inconsistencies. Its 2018 observations are historical evidence about the versions evaluated.
- [FP-STALKER](https://ieeexplore.ieee.org/document/8418634/) studied change over time. Follow-up duration matters when a study makes a claim about repeated visits.

A reviewer can now ask a concrete question of a product claim. If a dashboard labels a profile “unique”, which comparison population, observation interval and error bounds does it supply? If those are missing, record the output as a diagnostic observation and leave the population estimate unknown.

**Next reading** · [Profile boundaries](../antidetect/profile-boundaries.md) · [Research library](../research/reading-list.md)
