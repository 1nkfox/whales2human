# Was the other whale already climbing?

**On all four warnings, B had already risen between 8.6 and 52.7 m in the previous minute.** The only time B reached water shallower than 100 m within the next ten minutes, B's last listed click was already 32.5 seconds past. A clock shift of five seconds leaves one warning without a prior rise. We needed at least two. **Inconclusive.**

T-2509 · [#2509](https://github.com/DenisSergeevitch/whales2human/pull/2509) · @Shalimov04 with OpenAI Codex · 24 December 2026. [First plan](https://github.com/Shalimov04/whales2human/blob/ae9767874903c1fa9cd08dcfcdf936aa1c643a4c/experiments/known-ascent-plan.md) · [First calculation](https://github.com/Shalimov04/whales2human/blob/613682905c664de553d89f8b8578ec77abfe3089/experiments/known_ascent.py) · [Full method](../../experiments/known-ascent-plan.md) · [Replay](../../experiments/README.md#the-first-minute-after-a-known-stop).

## The five cases and the four warnings

[@Danikanik's #2501](https://github.com/DenisSergeevitch/whales2human/pull/2501) reports five cases with starts 3 to 15 minutes apart. We recovered all five and the mean **2.57 minutes shorter** than B's other hunts that lasted at least as long as B had been hunting at A's last mark. This verifies the descriptive comparison only. The original includes a ten-minute advance control of similar size. We already knew the click outcomes.

As in [T-1799](../failed/known-stop.md), the full gap is known eight minutes after A's last mark. Four B endings were still ahead then. We allowed ten more seconds for clock uncertainty and looked once per minute from B's first mark. In the running test, B only needed a mark in the past minute, with no requirement to continue clicking. We observed future movement by pressure on B. A recent rise means >5 m over either the preceding one or two minutes.

| B and original hunt | Seconds left to B's last mark at scheduled time | B rise in past minute, m | Probability with motion → with gap | B shallower than 100 m in next ten minutes |
| --- | ---: | ---: | ---: | --- |
| 106a, 2 | 561.43 | 24.85 | .250 → .350 | No |
| 106a, 3 | −75.47 | — | — | No forecast. Last mark too old |
| 114b, 2 | 505.69 | 8.58 | .275 → .375 | No |
| 100a, 2 | 320.39 | 19.79 | .175 → .275 | No |
| 100a, 3 | −32.51 | 52.74 | .300 → .400 | Yes |

At all four updates the other tag A already read within 0.21 m of zero depth. A shared schedule or a prey layer could explain both movements. A rise over a minute need not be the start of the final ascent.

## Does the gap improve a forecast from both tracks?

From 2,382 scheduled minutes, 1,174 lacked a sufficiently recent B mark, 369 lacked covered history, 313 lacked a recent A run, 274 failed the timing limits and five failed the depth or activity requirements, in that order. No remaining windows failed the shared-mark screen. All 247 eligible minutes had complete follow-up. These cover ten B runs and **three dates**, with 42 positive minutes. Minutes of the same run share outcomes.

Use the 40 nearest eligible histories on the other two dates. Start with B's depth, rises, hunt age and recent click count. Context adds A's depth, rises and age. Increase the context probability by .10 when the eight-minute gap first becomes known. Rotate updates by half the eligible rows within each direction and date as a control. Average squared probability errors over minutes within a B run, runs within date, then dates equally. Lower is better.

| Sample | Minutes | B | Context | With gap | Rotated |
| --- | ---: | ---: | ---: | ---: | ---: |
| 16 Apr 2014 | 109 | .12521 | .12884 | .12936 | .12774 |
| 24 Apr 2014 | 54 | .07706 | .10129 | .10233 | .10185 |
| 10 Apr 2015 | 84 | .13834 | .14985 | .14913 | .14874 |
| All | 247 | .11354 | .12666 | .12694 | .12611 |
| Updates | 4 | .09510 | .13281 | .16031 | .13281 |
| No prior rise | 95 | .06583 | .06568 | .06568 | .06585 |

On updates the gain over context was **−.02750** against the required +.005. Dropping any one date with predictions fixed gives −.06250 to −.00875 on updates and −.00078 to +.00010 overall. After excluding prior rises there was **no update to test**. With A shifted −5 s there were 248 minutes, four updates, none without a prior rise, gain −.02333 on updates. With +5 s, 247 minutes, four updates, one without a prior rise, gain −.02000. This last change moved the first 106a decision one minute later. These counts miss the planned support requirement at every offset. No formal test.

## Dependence on the minute boundary

[Added after the scores](https://github.com/Shalimov04/whales2human/blob/3424f5c63fcbf5e71bb2a65a42ddad465c881b58/experiments/known-ascent-plan.md). At each possible whole-second wait from 0 to 59 after the ten-second buffer, was B still short of its last mark and without a prior rise? Ignoring all other requirements gives an upper bound. The five rows in order gave **10, 0, 6, 0, 0** of 60 on the original clock, **5, 0, 1, 0, 0** at −5 s and **15, 0, 11, 0, 0** at +5 s. All samples were covered. A was already shallower than 100 m on every reading. No case meets the two conditions throughout. These are different readings of five cases.

## Checks and limits

Codex derived these results from the original [S429C marks](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) and [S06 pressure](../../SOURCES.md#s06-depth-and-posture) with [S1821W wear estimates](../../SOURCES.md#s1821w-wear-estimates) and the [camera check](dive-order.md#camera-clocks-for-ten-tag-days). A separate local implementation used integer nanoseconds, binary searches and separately sorted neighbours. It recovered each run, update, rise flag, pressure outcome and all four probabilities for every minute at all three offsets. It also matched the timing check.

Truncating both records at the decision exposed a rounding error on 100a hunt 2. Subtraction made 28 full minutes look just short of 28, dropping one of four updates in the truncated replay at each offset. Comparing the scheduled time directly to the limit restores all four. Every full-record result is unchanged. The [scorer](../../experiments/known_ascent.py) now repeats the truncation check.

These deployments have been studied before. Tag attachment is estimated. Paired pressure is independent of the click detector, but a mark on one tag need not come from its wearer. Shared sound paths, masking and missed detections remain possible. The camera comparison gives approximate relative timing. No travel time or reception is established. A shorter interruption could still provide useful warning. On new encounters, locate the callers independently, record both pressure traces continuously and compare interruptions while B is still level, before any rise by either animal.
