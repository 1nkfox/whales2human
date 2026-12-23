# T-2230 · The first five intervals after a break

**Retire the forecast.** After a gap in one tag record, the change in
click pace on the other tag reduced error on only one of six dates.
Mean squared error rose slightly from 0.013995 to 0.014000. Using the
returning tag alone gave 0.013936. These records cannot tell us whether
one whale heard the other.

2026-12-23 · @alex-karo · [PR 2230](https://github.com/DenisSergeevitch/whales2human/pull/2230) ·
[Plan before scoring](https://github.com/alex-karo/whales2human/blob/0b3e347ab2b077007810f33b4c83ce8b740dabaa/experiments/restart-pace/plan.md) ·
[Full scores](../../experiments/restart-pace/results.txt) · [Replay](#replay)

## Why a break might matter

[T-775](pace-transfer.md) found that following a change of pace hurt
forecasts during continuous clicking. [PR 2003](https://github.com/DenisSergeevitch/whales2human/pull/2003)
reports a weak link over whole hunts. An interruption could give a
whale a chance to adopt a different pace. If so, a change on the
other tag during the interruption should help more than an earlier
change. The whales could also share a prey layer or a stage of the dive.

I used [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)
from Tiago A. Marques and the original tag teams, including Shane Gero
and the Dominica Sperm Whale Project and the Azores field team.
All dates overlap T-775. This is an exploratory test on known encounters.

## What was predictable at the first click back?

Call the returning tag B and its companion A. At the first B mark after
a 6–60 s gap, forecast how much the median of the next five intervals
will change from the last five before the gap. Use the natural log of
the ratio. A regular interval lasts 0.25 to 1.5 s. A score requires
five regular intervals within 7.5 s. The question concerns their pace,
conditional on that continuation.

Fit on the other five dates. The shared forecast uses B's earlier pace,
the gap length, A's pace before the gap and depth and depth change on
both tags. Move this prediction by 10% of A's change from before the
gap to inside it. Use only A marks at least two seconds before the
forecast for this change. A longer interval predicts a slower return.
The [plan](../../experiments/restart-pace/plan.md) gives all rules,
tag limits and clocks. Removing every mark after the decision left the
inputs unchanged for all 618 issued forecasts.

| Date | B returns scored | Shared | With change on A |
| --- | ---: | ---: | ---: |
| 2014-04-29 | 93 | .013137 | .013316 |
| 2015-03-02 | 131 | .019395 | .019447 |
| 2015-03-19 | 42 | .012381 | .012691 |
| 2015-03-31 | 179 | .010116 | .010141 |
| 2018-05-20 | 61 | .010724 | .011191 |
| 2021-08-03 | 39 | .018219 | .017211 |
| **Equal weight per date** | **545** | **.013995** | **.014000** |

Lower squared error is better. The plan required a 1% reduction and
gains on at least five dates. One win gives a one-sided sign tail
of .9844 for improvement. This is descriptive because training sets
overlap and whales may recur. The update helped on 266 returns, hurt
on 278 and tied on one. They do not give 545 independent tests.

- The update beat using A's earlier change (.014166), rotating the
  change among other breaks in the same direction (.014204) and
  carrying over B's pace unchanged (.023146). It lost to both the
  shared and B-only forecasts. Learning the extra coefficient gave .014043.
- For any fixed multiplier w, the change in mean loss was
  −.002007463 w + .020529417 w². Even choosing the best weight on
  these same outcomes (about .049) could only lower the loss to
  .013946, a gain of 0.35% over shared. This is an optimistic bound.
- Leaving out March 31, the busiest date, and refitting gave .015064
  with the update versus .015095 shared. Leaving out the Azores gave
  .013498 versus .013306. The sign depends on the date removed.
- At B row 2489674 (sw15_090a), A sped up but B slowed. The update
  raised absolute log error from .284 to .306. At B row 7443892
  (sw21_215a), both slowed and error fell from .242 to .207.
  Row numbers start at one after the header.

## What could undo the comparison?

Of 1,632 breaks in the listed time ranges, 173 lacked regular B history,
730 failed the A timing or extent rule, 100 lacked regular A intervals,
none failed the depth rule and 11 had possible copies before the break.
The 618 forecasts then had these outcomes.

| A change | Issued | Too few marks | Irregular | Possible copy later | Scored |
| --- | ---: | ---: | ---: | ---: | ---: |
| Slower | 290 | 0 | 7 | 26 | 257 |
| Faster or tied | 328 | 0 | 14 | 26 | 288 |

Separate tags provide two records. A tag can also pick up clicks from
the other animal. The copy screen looks for similar delays across marks.
It cannot verify callers or distinguish echoes. Missing marks can mimic
a break. The selected records could favor clear, regular runs.

| Stress test | Issued lost / new | Scored lost / new | Scored | Shared | With change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Second clock −1 s | 18 / 22 | 27 / 26 | 544 | .013922 | .013951 |
| Second clock +1 s | 16 / 16 | 23 / 23 | 545 | .013368 | .013440 |
| Stricter copy screen | 422 / 0 | 471 / 0 | 74 | .012210 | .011883 |

The stricter screen reversed the comparison with shared history but
left only 74 returns. B alone still did better (.011135).
[The clock work by @lazarevtill](next-click.md) checked the 2018 and
2021 offsets at only one time each. Shifting the clocks is a stress
test. We lack a bound on drift or travel time. The
[release estimates](https://github.com/DenisSergeevitch/whales2human/pull/1953)
reduce the risk of detached tags where available. We cannot verify
attachment throughout, direct arrivals or which animal made each mark.
The two-second lead does not establish that a sound reached B before
a change began.

**After seeing the scores**, I checked the only date that improved.
The 22 returns on sw21_215a accounted for a total loss reduction of
.04243. The 17 in the opposite direction lost .00312. Removing the
three largest gains still left a mean gain of .000083 on that date.
Removing the fourth turned it into a loss of .000160. This checks
influence only. There is no reason to exclude those cases.

The next test needs new tag pairs with continuous sound and movement,
independent clocks and a way to locate A's clicks at B. Check whether
B actually stopped clicking and whether it had begun to change pace
before those arrivals. Measure prey depth at the same time.

## Replay

OpenAI Codex selected the test, wrote both programs and checked the
results for @alex-karo. The second program reconstructs the cases from
the source, uses a different delay check and fits the shared model by
coordinate descent. It matched every row, cue, target and both main
errors to 1e−8. This checks the calculation on the same recordings.

Use Python 3.11 or later with the standard library. Follow the
[S429C supplement link](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)
to Related Files. Save clall.txt outside the checkout. Both programs
verify its SHA-256. No separate data licence was identified. No input
rows are included. From the repository root run

```sh
python3 -I experiments/restart-pace/score.py ../clall.txt --cases > ../cases.txt
python3 -I experiments/restart-pace/recount.py ../clall.txt ../cases.txt
grep -v '^case ' ../cases.txt | diff -u experiments/restart-pace/results.txt -
```

The recount prints the six rows above and the influence check. The diff
should be empty. Each case line gives B, its source row, A's change,
the target and signed errors (prediction minus target) in header order.
