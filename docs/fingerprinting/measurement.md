# Four questions for one small sample

Suppose eight fictional browser instances yield labels A, A, A, A, B, B, C and D. The labels have no relationship to real browsers. The [study guide](reading-a-study.md) explains why the population and sampling interval matter.

## How many are unique?

There are four distinct labels. Two instances have a label seen only once. The **singleton share is 2/8 or 25%**. Dividing four labels by eight observations answers a different question.

## How uneven is the distribution?

The empirical probabilities are 1/2, 1/4, 1/8 and 1/8. Calculate Shannon entropy in bits by adding each probability multiplied by the base-two logarithm of its reciprocal.

| Label | Probability | Contribution in bits |
| --- | ---: | ---: |
| A | 0.5 | 0.5 |
| B | 0.25 | 0.5 |
| C | 0.125 | 0.375 |
| D | 0.125 | 0.375 |
| Total | 1 | 1.75 |

For an early application to browsers, see [Eckersley’s 2010 study](https://coveryourtracks.eff.org/static/browser-uniqueness.pdf). Its historical sample cannot supply current prevalence estimates.

Four equally frequent labels would give two bits. Adding a second field that simply copies the first leaves the joint distribution unchanged. Summing their individual entropies would double-count the information.

## How stable are observations?

At the second observation one A changes to B and D is missing. Six of seven returning instances retain their label. Report stability as **6/7 among returners**, with one missing follow-up. Do not count a missing visit as a change.

## Can visits be linked correctly?

If a decision rule proposes ten pairs and eight are correct, precision is 8/10. If twelve true pairs existed in that separate evaluation, recall is 8/12. These questions require known pair identities. The original eight labels alone cannot establish either rate.

[Recalculate from synthetic records](../examples/measurements.json) · [Assessing Web Fingerprinting Risk](https://research.google/pubs/assessing-web-fingerprinting-risk/) · [Research library](../research/reading-list.md)

## Exercise 2 · Who was observable?

Suppose 100 volunteers arrive from a privacy forum. A browser setting is readable for 80, permission-restricted for 12 and unavailable for eight. Among the 80 readable observations, 20 have the setting enabled.

- The observed proportion is 20/80, or 25%. The approximate 95% Wilson interval is 16.8% to 35.5%, assuming independent observations from a common population.
- Across all 100 volunteers the possible range is 20% to 40% if the setting is binary for everyone. These bounds address missing outcomes. They answer a different question from the confidence interval.
- Recruitment on a forum can select for people interested in privacy. Even a very narrow interval would leave that selection bias unresolved.

Recalculate the interval with the [offline example](../examples/interval.py). Change the two missing counts independently. If an unavailable setting does not exist on a given platform, define the eligible population before quoting a percentage.
