# T-373 · Does a whale time its next dive by another whale's dive rhythm?

[T01](dive-intention.md) · @ildarshidullin-png · [#373](https://github.com/DenisSergeevitch/whales2human/pull/373) · inconclusive

**Nothing showed one whale adjusting its dive timing to another's, and
the main test was too weak to rule it out.** On 137 dive cycles from
seven dates, knowing where a whale stood in the other whale's cycle did
not improve the forecast of its next cycle length (skill −0.0037,
p = .33). It moved the forecast farther from the truth in 84 cases and
closer in 53. But a planted pull of 12 minutes per cycle was found in
only 71% of trials, so by the rule fixed in advance the answer is
inconclusive.

A simpler check listed in advance is more informative. In the three
minutes after the other whale started a dive, the listener started its
own in 11 of 207 minutes at the surface (5.3%), against 202 of 3,222
otherwise (6.3%). A control added afterwards found a planted 30% follow
rate in 91% of trials and caps following at **20% of the other whale's
dive starts**.

[Plan and decision log](../../experiments/dive-phase-plan.md) ·
[replay](../../experiments/README.md#dive-rhythm) ·
[scorer](../../experiments/dive_phase.py) ·
[independent recount](../../experiments/dive_phase_check.py)

## What was asked

Sperm whales feed in long dives with a short rest at the surface between
them. T-339 ([#339](https://github.com/DenisSergeevitch/whales2human/pull/339))
noticed that some pairs of separately tagged whales off northern Norway
dived in step for hours and one pair stayed half a cycle apart. Two
explanations fit that.

- **Independent clocks.** Each whale keeps its own cycle. Two cycles of
  similar length stay in step for a while and then drift. How far ahead
  or behind a whale is tells nothing about its next cycle.
- **Coupling.** A whale shortens or lengthens its next cycle according to
  where it stands relative to the other, so the gap is held.

The test asks which one the recordings favor. A **dive** is at least ten
consecutive minutes at 20 m or deeper. A **cycle** runs from one dive
start to the next. At each dive start of whale B, take its own clock (the
median of its last three cycle lengths) and the **phase**: the time since
whale A last began a dive, as a fraction of A's own recent cycle. Fit how
B's next cycle departs from its own clock as a smooth function of phase on
six dates and predict the seventh. **Skill** is the share of squared error
removed by adding phase. Zero means A's timing adds nothing.

Depth comes from the [2005 and 2017 minute tables](../../SOURCES.md#s148m-norwegian-minute-records)
and the [2019 minute table](../../SOURCES.md#s160w-norway-2019-paired-tags).
Only baseline periods count. No sound is measured at the listener. On the
2005 and 2017 tags regular clicking was under way in the start minute or
the next for 129 of 137 dives, so a dive start could in principle be
heard. Whether any whale heard it is unknown.

## The cases

A cycle of B counts once for each A. There are 22 ordered pairs and 428
such cycles. The table gives the first check each one failed.

| Date | Fewer than two earlier cycles | A not recording | A has no dive yet | A's period unknown | A off its rhythm | Not baseline | Eligible |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2005-07-18 | 12 | 29 | 3 | 5 | 12 | 0 | 59 |
| 2017-07-01 | 4 | 10 | 0 | 0 | 7 | 16 | 11 |
| 2017-07-05 | 4 | 6 | 0 | 1 | 0 | 17 | 6 |
| 2019-08-29 | 4 | 0 | 0 | 1 | 2 | 18 | 24 |
| 2019-09-02 | 4 | 20 | 0 | 1 | 1 | 15 | 4 |
| 2019-09-12 | 12 | 54 | 1 | 3 | 0 | 2 | 28 |
| 2019-09-16 | 4 | 21 | 0 | 1 | 1 | 0 | 5 |
| All | 44 | 140 | 4 | 12 | 23 | 68 | **137** |

No depth value was missing. "Off its rhythm" means A's last dive began
more than one and a half of its periods ago.

## The frozen score

| Date | Cases | Error with own clock, min | Error with phase added, min | Closer / farther | Skill |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2005-07-18 | 59 | 47.66 | 47.65 | 24 / 35 | +0.0005 |
| 2017-07-01 | 11 | 6.34 | 6.41 | 5 / 6 | −0.0196 |
| 2017-07-05 | 6 | 7.61 | 7.91 | 2 / 4 | −0.0817 |
| 2019-08-29 | 24 | 9.11 | 9.69 | 7 / 17 | −0.1308 |
| 2019-09-02 | 4 | 14.00 | 14.03 | 2 / 2 | −0.0034 |
| 2019-09-12 | 28 | 5.63 | 6.57 | 9 / 19 | −0.3615 |
| 2019-09-16 | 5 | 8.23 | 7.69 | 4 / 1 | +0.1281 |
| All | 137 | 31.83 | 31.89 | 53 / 84 | **−0.0037** |

Errors are root mean squares. Mean absolute error went from 13.38 to
13.78 minutes.

| Comparison | Skill |
| --- | ---: |
| Whales tagged on other dates, same time of day (198 pairs, 1,134 cases) | −0.0001 |
| Same day, A's record rotated by at least 30 minutes (2,000 draws) | −0.0141, SD 0.0215, 95th percentile +0.0145 |
| Same day, true timing | −0.0037, p = .33 |

A useless predictor fitted on other dates costs a little, which is why
the rotated days average below zero. Four dates reach the floor of eight
cases and one of them has positive skill. With each of those dates left
out in turn the skill is −0.0629, −0.0049, +0.0010 and −0.0030, never
with p below .16.

## Why the main test could not decide

The [plan](../../experiments/dive-phase-plan.md#comparisons) required a
positive control. Rotate A so that it carries no information, then
rebuild B's dives with a pull toward diving together of up to `k` minutes
per cycle, and score that.

| Planted pull, minutes | Mean skill | Detected |
| ---: | ---: | ---: |
| 0 | −0.0154 | 3.4% |
| 1 | −0.0136 | 3.8% |
| 2 | −0.0139 | 4.0% |
| 3 | −0.0112 | 9.8% |
| 5 | −0.0047 | 18.8% |
| 8 | +0.0079 | 44.6% |
| 12 | +0.0332 | 71.2% |

No value reaches the 80% the rule needs, so nothing can be refuted and
the verdict is **inconclusive**.

The reason was found after scoring. The cycle length differs from the
whale's own clock by a median of 2 to 6 minutes on every date. But in
2005 the whales sometimes stopped diving for hours, and there the 90th
percentile is 97 minutes and the largest value 164. With squared error
pooled over cases, **that one date carries 96.5% of the score**. I did
not foresee this when freezing the plan. Two repairs, both post hoc:

| Variant | Skill | Null mean | p | Detected at 3 / 5 / 8 / 12 min | Upper bound |
| --- | ---: | ---: | ---: | --- | --- |
| Each scoring date weighted equally | −0.128 | −0.328 | .35 | 12% / 29% / 50% / 74% | Above the grid |
| Without 2005 (78 cases; subset listed in advance) | −0.063 | −0.072 | .50 | 21% / 45% / 76% / 93% | 12 min |

Even on the six regular dates the records can only exclude a pull above
about 12 minutes per cycle, on cycles of roughly 30 to 65 minutes. Detection
grows roughly with the square of the pull times the number of cases. On
that rough scaling a 3-minute pull would need on the order of 1,200 clean
baseline cycles. All public paired records together gave 137.

## Does a whale dive right after the other does?

This check was listed in advance and never part of the verdict. Take
every minute in which B is at the surface between two dives. Compare the
minutes in which A began a dive within the last three minutes with all
other minutes, at the same time since B surfaced.

| Cue | B dived in the next minute | Otherwise | Difference | p |
| --- | ---: | ---: | ---: | ---: |
| A began a dive in the last 3 minutes | 11 of 207 (5.3%) | 202 of 3,222 (6.3%) | +0.0004 | .49 |
| A's next dive begins in the 3 minutes after | 9 of 176 (5.1%) | 203 of 3,254 (6.2%) | +0.0065 | .32 |

The second row is a cue B cannot have followed. Neither differs from
rotated days.

After scoring I added a planted control for this check. Surface minutes
were removed so that B dived one to three minutes after a rotated A's
dive start with a chosen probability.

| Planted follow probability | Mean difference | Detected |
| ---: | ---: | ---: |
| 0 | +0.0001 | 3.0% |
| 5% | +0.0093 | 13.8% |
| 10% | +0.0167 | 28.8% |
| 20% | +0.0368 | 68.8% |
| 30% | +0.0570 | 90.6% |
| 50% | +0.1057 | 100% |

The observed difference lies below the 5th percentile for 20% and above.
So if these whales followed each other's dive starts within three
minutes, they did so for **at most one start in five**.

## Other checks listed before scoring

| Variant | Cases | Skill | p |
| --- | ---: | ---: | ---: |
| All rows, sonar periods included | 205 | −0.0169 | .71 |
| At surfacing, wait until the next dive | 144 | −0.0083 | .50 |
| Own clock = last cycle | 137 | +0.0111 | .10 |

Fitted on all cases at once, the largest shift is 2.0 minutes and the
cycle is shortest at a phase of 305°. Attraction to diving together would
put it near 90°, a quarter cycle after the other whale.

## Staying in step is not coupling

The plan also listed how tightly the phases cluster for each ordered
pair, from 0 (spread evenly) to 1 (always the same).

| Date | Ordered pairs with four or more cases | Clustering | Shared-day tail |
| --- | ---: | --- | --- |
| 2005-07-18 | 6 | 0.20 to 0.47 | .25 to .78 |
| 2017-07-01 | 2 | 0.35, 0.49 | .24, .31 |
| 2017-07-05 | 1 | 0.18 | .79 |
| 2019-08-29 | 2 | 0.70, 0.32 | .018, .54 |
| 2019-09-12 | 5 | 0.90 to 0.99 | .016 to .13 |
| 2019-09-16 | 1 | 0.83 | 1.00 |

On 12 September 2019 three whales held nearly fixed phase relations for
four to six dives. That date also has the worst skill, −0.36. The last
row shows why clustering alone proves little: a clustering of 0.83 was
matched or beaten by every rotation of that caller's record, because both
whales' cycles ran close to an hour. Two clocks of equal length look
locked at any offset until they drift.

## Counterexamples

- Phase made the forecast worse in 84 of 137 cases.
- Two dates have positive skill: +0.0005 on 2005 and +0.1281 on five
  cases from 16 September 2019, which is below the count floor.
- After A began a dive, B did not dive in the next minute in 196 of 207
  minutes.

## What this does not show

- No new encounter. All seven dates were scored for other forecasts, and
  T-339 had already shown me the gaps between dive starts for three of
  the pairs.
- The frozen test is inconclusive. It is not evidence that whales ignore
  each other's dive timing. A pull below about 12 minutes per cycle, or
  one that works only at some distances, would have passed unseen.
- The 20% cap on following comes from a control added after scoring and
  covers one behavior: diving one to three minutes after the other whale.
- Both bounds and the equal-date and six-date variants are post hoc.
- One row per minute. Dive starts are known to the minute.
- Distance and hearing were not measured. T-339 found one of these pairs
  more than 22 km apart at the moments it could bound.
- The source teams presume these whales were adult males on a
  high-latitude feeding ground. Nothing here concerns codas or family
  units.

## What would settle it

1. **More baseline cycles.** Roughly ten times the present number, or
   pairs recorded for several days without sonar sessions.
2. **Positions for both whales.** Coupling should depend on distance.
   Independent clocks should not.
3. **A score that survives rest periods.** Fix in advance how to treat a
   whale that stops diving, for example by forecasting only while both
   whales are in a run of regular dives, or by scoring each date
   separately. Pooled squared error let one date decide this test.
