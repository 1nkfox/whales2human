# T-1459 · Do calls slow down as an encounter goes on?

**No, and on the way we found a catalogue that is not in time order.** Within a day the same type of call keeps its length from the first call to the last, to within about 2% on average. A huge effect did appear off Dominica: 23% more clicks by the end of a day. It is an artifact. **In `DominicaCodas.csv` the calls of 2005 to 2010 are sorted by number of clicks inside a recording.**

2026-12-22 · exploratory · @boris-timofeenko · [#1459](https://github.com/DenisSergeevitch/whales2human/pull/1459) · [Plan](../../experiments/session-trend/plan.md) frozen in [127b6f9](https://github.com/boris-timofeenko/whales2human/commit/127b6f99f261df755ccd1c737d1195061bbc3150) before any call was compared with its place in the day · [Output](../../experiments/session-trend/results/)

## Warning for anyone who uses the order of rows

Calls in time order go to a call with fewer clicks about as often as shuffled calls do. A list sorted by clicks almost never does.

| Catalogue and years | Days | Steps to fewer clicks, against shuffled | Days with under half |
| --- | ---: | ---: | ---: |
| S19A by tag time, order known | 21 | 0.87 | 0 |
| S02 Pacific | 168 | 0.85 | 4 |
| S782M Mediterranean | 64 | 0.76 | 6 |
| **S01 `DominicaCodas` 2005 to 2010** | 57 | **0.14** | **55** |
| S01 `DominicaCodas` 2011 to 2016 | 21 | 0.60 to 0.83 | 4 |
| **S28V `FULL` 2005 to 2010**, the same recordings | 51 | **0.15** | **49** |
| S28V `FULL`, other years | 90 | 0.56 to 0.80 | 13 |

One day of 2010 begins 5, 5, 5, 7, 7, 8, 8, 8, 8, 9, 9 and then starts again at 4, 5, 5. So **the order across different numbers of clicks is not time** in 2005 to 2010, and "early or late in the day" cannot be read from it. Counts, shapes and dates are not affected.

**Within one number of clicks the order is unverified, and it is not random.** In 297 groups of one date, unit, recording, type and number of clicks, neighbors differ in length by 48 ms and shuffled calls by 63 ms (p = .005). @DenisSergeevitch [found this in review](https://github.com/DenisSergeevitch/whales2human/pull/1459) with his own grouping (279 groups, 52.6 against 79.1 ms). It could be time order, or calls of one whale listed together. The first version of this page said that two calls in a row mean nothing there. That was too strong.

Two merged studies score neighboring keys of these years. Both say that the key is no clock.

- [T-815](../current/coda-815.md) names sorting as a possible cause. It uses five-click calls only, so the sorting by number of clicks cannot have made its result. What its neighbors share, time or a caller, stays open.
- [T-764](../current/anonymous-rhythm.md) also uses five-click calls only and scores runs of identified calls. The same holds. Neighbors in its list may have had other calls between them in time.

My own [T-1388](../current/last-gap.md) used catalogue order in the Pacific and the Mediterranean only.

## The question itself

People slow down when they tire. If whales did, the place of a call in an encounter would matter for every comparison of speed. We took the length of a call against others of the same place, day, clan, type and number of clicks, and its slope from the first call of the day to the last. Each day counts once.

| Length of calls, first to last | Planned score | Without days out of order |
| --- | --- | --- |
| Pacific, first test | −1.1% (−3.2 to +1.1), p = .34, 132 days | −1.0% (−3.2 to +1.2), 129 days |
| Mediterranean | +5.0% (−0.4 to +10.7), p = .07, 55 days | +4.5% (−1.2 to +10.6), 50 days |
| Dominica | −0.3% (−4.2 to +3.7), p = .86, 66 days | −1.4% (−7.2 to +4.7), 15 days |
| All three | +0.4% (−1.5 to +2.3), p = .68 | +0.3% (−1.8 to +2.5), p = .75, 194 days |

| Number of clicks, first to last | Planned score | Without days out of order |
| --- | --- | --- |
| Pacific | +0.5%, p = .82 | −0.1%, p = .96 |
| Mediterranean | −0.0%, p = .99 | −0.0%, p = 1.0 |
| Dominica | **+23.1%, p < .0001** | −0.7%, p = .83 |

T1 failed and the pooled interval lies within ±5%, so by the plan there is **no trend worth knowing** in the length of calls. A second program compares the last third of a day with the first and agrees (Pacific p = .29, Mediterranean p = .09, Dominica p = .97).

## What to preserve

- Check that an order is an order before you use it. The share of steps down takes one line.
- The plan's check of order was made on 2014 to 2016 and applied to 2005 to 2010. That was the mistake.
- Speed needs no correction for the place in the day.

**Next decisive test.** Clock times. A rank hides pauses, so a slowdown inside a single exchange of a few minutes is not excluded.

## Limits

The planted test finds a change of 2% in 85% of shuffled sets, but real calls in a row are alike, so the true sensitivity is lower. A day can hold several groups. The Mediterranean leans to longer calls late in the day, which may be worth a look with clock times. All catalogues have served other questions here.
