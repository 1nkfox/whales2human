# Plan: inside one whale unit, do bigger whales click more slowly?

Owner @yesetsissenov. Claude Code (Opus 5.6) wrote the plan, the scorer and the power runs. Track `[NEW]`.
**Not scored. Exploratory:** the recordings are widely read, and no unread ones remain.
Pace and pulse interval have not been set side by side by us, apart from the first three rows of each sheet, seen while checking the columns. We did look at each alone before fixing the rule: typical trains have pulse intervals of 2.3 to 3.4 ms and gaps of 0.41 to 0.64 s (5th to 95th percentile), and the scatter of log pace within a date is 0.137.

## Why
Long-term listening uses click pace as a stand-in for body size. The support comes from mixed populations: in 176 trains from the Gulf of Mexico, pulse interval in ms = 0.004 × click gap in ms + 0.9, R² = 0.5 ([Solsona-Berga et al. 2022](https://doi.org/10.1002/rse2.278)). Those trains run from about 7 to 15 m, so grown males may carry the link. We found no paper that asks it inside a female unit. The search was mostly over abstracts, so one may exist.

## What the data hold
[S120](../../SOURCES.md#s120-dominica-pulse-intervals), Mevorach et al. 2025: arrival time and three pulse-interval estimates per click, seven units, 2015 to 2023. No licence for the workbook is stated: link only, no rows published.
- **Size** = pulse interval, the spacing of pulses inside one click. It grows with body length. It is in the table. There are no measured lengths, names, ages or sexes.
- **Pace** = gap between ordinary clicks. The table marks no codas, so coda tempo and gaps between codas cannot be asked here.

## Who has read these recordings
- **Click times and pulse intervals:** T-120 (does another click's pulse interval shift the next return; it used a train's own pace), T-632, T-812, T-821, T-822, T-839, T-957 (estimators against each other), T-772 (copies between the two samples), T-773 (sampling), T-924 (does the gap flag disagreement of estimators: no).
- **Times, names or dates only, to place other recordings:** T-126 (also its #598), T-579, T-582, T-983, T-986, T-991, T-1022, T-1033, T-1056, T-1168; open #220, #301, #1561, #1563, #1592.
- **Another file of the same release (unit presence):** T-1093, T-1115.

By their pages and log rows, none compares pace between large and small whales. T-403 did ask about size, on other data: whether a bigger caller gets a faster reply. T-773 and T-924 come nearest here: they set gaps against *disagreement* of the estimates, not against size.

## Rule
1. Systematic recordings. Drop a name that appears under two dates or units. Drop a click within 20 ms of the one before.
2. **Train:** 10 or more clicks, gaps of 0.3 to 2 s, each within 25% of the one before.
3. **Size of a train:** per click, the mean of the two closest estimates if they agree within 0.10 ms and lie in 1.8 to 5 ms. At least 8 such clicks. Take their most common value. Keep the train if 70% lie within 0.15 ms of it, so that trains mixed from two whales mostly fall out.
4. **Pace:** log of the median gap.
5. Trains of one unit, date and 0.1 ms size bin make one cell, so a whale with many trains does not count many times. Compare cells only within a unit and date. Each date weighs the same.
6. **Slope** = change of log gap per ms of pulse interval. The published line gives about +0.25 at a gap of 0.51 s.
7. **Chance:** flip the sign of each whole unit's sum, all 2⁷ ways. Units are the independent cases, not dates: the same whales return. Swapping sizes between bins looked natural and was dropped before scoring, because it raised false alarms in 10 to 34% of made-up runs with no link, wherever whales have a pace of their own.

**Main test:** one-sided p ≤ .05, all sizes. No other p decides anything.

## Reading, fixed now
| Result | We say |
| --- | --- |
| p ≤ .05, positive without each unit in turn, **and** slope from 2.7 ms up is at least +0.10 with p ≤ .05 | In these units bigger whales clicked more slowly, also among the larger animals. A lead for new recordings. |
| p ≤ .05, but the part from 2.7 ms up fails | Slower with size, but young animals may carry it. Age and size are not told apart. |
| p ≤ .05, negative without some unit | Rests on one unit. Not a result. |
| p > .05 | **Not shown.** Not "no link": see power. |
| p > .05, and slope + 2 jackknife standard errors is below +0.10 | The published slope did not carry over at a useful size to these trains. |
| p for "faster" ≤ .05 | Opposite sign. Reported as unexpected, not as a finding. |

Reported beside it, without a verdict: the first-click sample (partly the same dates and whales) and pairs within one recording, which share place and hour. If either has the opposite sign, that goes in the first paragraph.

## Can it be seen?
387 trains, 40 unit-dates with two or more sizes, seven units; 305 trains and 35 unit-dates from 2.7 ms up. [Output](power.txt), 400 made-up runs a line. Share found at the published slope of 0.25:

| | size read exactly | size blurred by 0.12 ms, whales placed at random |
| --- | ---: | ---: |
| All sizes | 94 to 100% | 57 to 83% |
| 2.7 ms and up | 76 to 92% | 31 to 53% |

False alarms: 2 to 6%. The truth lies between the columns, because one whale's pulse interval varies by about 0.2 ms ([Bøttcher et al. 2018](https://doi.org/10.1121/1.5047657), abstract read). So a positive result can be read, a miss mostly cannot, and the test among larger animals is weak.

## What it cannot rule out
- **Age and sex** ride with size. The 2.7 ms line is ours and rough, not a measure of maturity.
- **Dive phase and depth** change pace, and the table has neither. Whales diving at different times blur the slope. If big and small whales are recorded at different phases, they bend it.
- **Loudness:** a detector that misses every second click makes a whale look slow. Faint small whales would push against our direction, faint big ones for it. The table has no level.
- **Angle** to the whale changes the pulse estimate. Agreement of two estimators does not prove it right.
- About seven groups of animals. Nothing here speaks for other clans, for adult males or for meaning.

## Replay
`python size_pace.py IPI_dataset.xlsx` prints counts and power. `--rehearse` runs the scoring path with pace dealt at random ([output](rehearsal.txt), not a result). `--score` is run once, after this plan is public, and a second scorer written from this page alone recounts it. Any change after that is listed as such.
