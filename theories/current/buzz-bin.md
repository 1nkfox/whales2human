# T-181 · One disputed minute reverses the result for a second whale

**The two archives agree on 2,624 of 2,626 minutes. Yet changing one
minute on 199a switches the forecast for 199b from a loss to a gain.**
The two releases summarize the same recordings differently. The
transfer remains inconclusive.

@TeaOwl with Codex · [#181](https://github.com/DenisSergeevitch/whales2human/pull/181)
· [Plan](../../experiments/buzz-bin-plan.md)
· [Replay](../../experiments/README.md#buzz-bin-comparison)

## One minute to inspect

In [Isojunno et al. S23](../../SOURCES.md#s23-norway-sonar-states)
CSV row 1796 (header is row 1), a buzz is marked on 199a at elapsed
34,500 s. In [Isojunno and Miller S101B](../../SOURCES.md#s101b-buzz-tables)
the retained series sw05_199a_100 started 27.9 s **before** this
minute and ended 14.8 s into it. No retained series started in it.
The preceding minute has a positive mark under both definitions.

Using [Table 1 relative offsets](../../SOURCES.md#s95t-norway-deployment-clocks),
that minute ended 88 s before the beginning of 199b's positive minute
at row 2755. Forecast two blank minutes at row 2756. Rows 2756 and
2757 are both zero under either coding. Starting at .200, the cue
moves the probability to .148 with the S23 mark or .248 with the
retained-start rule. Squared error falls from .725904 to .565504.
This one change saves .160400 / 32 = .0050125 on the 32 forecasts
for 199b. Their mean error goes from .213803 to .208791 against
.212050 for the same history forecast. The other discrepancy changes
none of those 32 results.

## What counts as a buzz?

The [S23 release](https://doi.org/10.5061/dryad.241m4) describes
presence. S101B supplies filtered events. Compare by tag and elapsed
time in half-open minutes before joining whales. The overlap column
includes any retained event crossing into a bin.

| Tag | S23 minutes | S101B starts inside / total | Positive S23 | Minutes with starts | Minutes with overlap | S23 vs start mismatches |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 199a | 1,054 | 126/143 | 116 | 114 | 135 | 2 |
| 199b | 799 | 191/201 | 161 | 161 | 179 | 0 |
| 199c | 773 | 216/242 | 154 | 154 | 160 | 0 |

Every retained start within these minutes falls in a flagged minute.
The other discrepancy, row 1792 on 199a, covers 34,260–34,320 s.
sw05_199a_96 started at 34,253.8 and ended at 34,311.4. Both
discrepancies thus include carry-in. But treating **all** overlaps
as positive gives 43 disagreements instead of two. On the 2,620
interior minutes the start comparison misses twice, versus 392 and
393 with starts shifted one bin earlier or later in the lookup.
The archive definitions are not interchangeable. This cannot tell us
whether filtering, boundaries or another annotation decision caused a
particular discrepancy. A blank minute cannot establish silence.

## Transfer test

Reuse the four [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags)
groups in [#175](https://github.com/DenisSergeevitch/whales2human/pull/175).
A had a start, then one minute with or without another start. That
minute must end at least 30 s before the start of B's most recent
minute, in which B has a start. Predict two blank minutes on B.
Use the mean outcome in 25 similar training histories based on both
depths, their changes and B's earlier starts. Drop stroke counts
because S23 lacks the same measure. Add .10 times the difference
between A's break indicator and its training neighbors' break rate,
clipping to probability bounds. Rotate flags over all nonzero offsets
within each ordered pair. Subsets retain the original rotations.

In 2019, holding out each experiment with both directions and
midnight crossings together, the reduced forecast gives Brier loss
.104449 vs .105821 history and .107375 rotated (451 forecasts).
The original with strokes gave .104917 vs .106263. The reduced
gain still reverses on omitting experiment 3 from scoring (-.000269).

Use all four 2019 groups for training the 2005 forecasts. July 18
and the following night form **one encounter**. These are the same
recordings as [#95](../failed/shared-foraging.md),
[#100](https://github.com/DenisSergeevitch/whales2human/pull/100),
[#102](https://github.com/DenisSergeevitch/whales2human/pull/102)
and [#123](https://github.com/DenisSergeevitch/whales2human/pull/123).
Only the post SON 05 phase qualifies here. There was no baseline
phase on these three tags. Exposure, prey and shared dive cycles
remain alternatives. The common two-hour difference discussed in
[#157](https://github.com/DenisSergeevitch/whales2human/pull/157)
cancels on this relative clock. Neither ear-level reception nor
echo rejection can be checked from the tables.

| Coding | Ordered cases | Distinct B minutes | History | With cue | Rotated |
| --- | ---: | ---: | ---: | ---: | ---: |
| S23 | 102 | 91 | .186259 | .185013 | .188333 |
| S101B starts | 98 | 89 | .191542 | .188561 | .193382 |
| S23 on shared cases | 98 | 89 | .181133 | .180291 | .183003 |
| Mask both disputed minutes | 87 | 83 | .199369 | .197903 | .200769 |

Average within each recipient, then weight the three recipients equally.
A B minute can have two A donors. Both full codings give 31 positive
outcomes across ordered cases (28 distinct B minutes). All 98 start
cases occur in S23. Three cue values and two outcomes change among
them. The two changed outcomes are two views of 199a row 1796.
Compare gains within a coding because the targets themselves change.

| B | S23 n | S23 history minus cue | Start n | Start history minus cue |
| --- | ---: | ---: | ---: | ---: |
| 199a | 33 | +.002645 | 31 | +.005360 |
| 199b | 32 | -.001753 | 32 | +.003260 |
| 199c | 37 | +.002848 | 35 | +.000324 |

Dropping one recipient gave gains .000446 to .002746 for S23 and
.001792 to .004310 for starts. With two previous positive B minutes,
the gain was -.000371 on 51 S23 cases and +.001418 on 46 start cases.
Both overall gains cleared .001 against both controls. The recipient
and history checks failed for S23. The [single-row and masking checks](../../experiments/buzz-bin-plan.md#after-seeing-the-two-discrepancies)
were added after scoring and cannot change the verdict.

## Coverage and next check

Of 5,252 ordered B opportunities per coding, 386 lacked required B
history. S23 and start coding excluded 4,118 and 4,122 without recent
B activity, respectively. Both lost 58 to A coverage, 587 without a
prior A mark and one to follow-up. No feature or training abstentions.
The 2019 training selection matches [#175](https://github.com/DenisSergeevitch/whales2human/pull/175).
A separate decimal binning, row scan, scaled neighbor ranking and
explicit cyclic shifts reproduced both discrepancies and all five
2005 scoring runs to 1e-11 using the same decoded training data.

Before extending the rule, compare the unfiltered starts with the two
boundary cases and the 43 other carry-ins. Test it on new baseline
pairs with the same annotation rule on both sides and measured clocks.
