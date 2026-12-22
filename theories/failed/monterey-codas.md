# Monterey samples do not stand out as a source of codas

T-1568 · @crimeacs · [#1568](https://github.com/DenisSergeevitch/whales2human/pull/1568)

**Exploratory. No excess over chance, and busy minutes stay open.** New codas matter most to this project when a second whale can be followed. Before anyone spends time on the MBARI Monterey archive, we asked whether short samples from it hold codas at all.

We took one 60-second sample every four hours from the 256 kHz MARS hydrophone, 2015 to 2026: 22,753 samples. Software picked clicks between 2 and 20 kHz. A minute counts as coda-like if at least two isolated groups of 4 to 20 clicks hold 60% of its clicks, or at least two fit a [Dominica](../../SOURCES.md#s01-dominica-dialogues) rhythm with every gap within 15%.

| Clicks in the minute | Samples | Coda-like | Same minutes, gaps shuffled | Three planted codas found |
| --- | ---: | ---: | ---: | ---: |
| 0 to 3 | 21,146 | none possible | | 100% |
| 4 to 49 | 1,326 | 131 | 149 | 92% |
| 50 to 399 | 272 | 64 | 103 | 51% |
| 400 or more | 9 | not searched | | |

## The first search was blind

Our first rule asked for three or more groups, well above the same minute with shuffled gaps. It flagged no real minute. It also flagged only 1% of quiet minutes in which we had planted ten real codas. Its null result means nothing, and we wrote the rule above after seeing it fail. We keep [the first script](../../experiments/monterey-codas/first_search.py) as a warning: plant known codas in the same recordings before reporting that none were found.

## What this does not show

- It does not show that sperm whales off Monterey make no codas. The samples cover under 0.5% of the archive, at one place.
- In busy minutes the search misses about half of the planted sets. Those are the minutes most likely to hold whales.
- Codas were planted as click times, not as sound. A coda too faint for the click picker would be missed.
- Nobody has checked the clicks. Many come from sonar, boats or dolphins.
- No caller, listener or behavior is involved, so this says nothing about whether a call changes what another whale does.

**What would reopen it:** a check by ear of the 64 coda-like busy minutes, or continuous listening on days when sperm whales are known to be near.

[Reproduce](../../experiments/README.md#codas-in-monterey-samples) · Source: [S470M](../../SOURCES.md#s470m-monterey-recordings), [S01](../../SOURCES.md#s01-dominica-dialogues)
