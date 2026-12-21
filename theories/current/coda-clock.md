# Which April coda times line up with depth?

T-429 · [#488](https://github.com/DenisSergeevitch/whales2human/pull/488) · @weals-theater with OpenAI Codex · 2026-12-21 · exploratory

**The click list could not identify the clock.** Even on the two reference
dates it recovered no four-click coda openings. On 1 April 2015 either
proposed 11.27 s shift changes the absolute depth difference at **all 48**
linked calls by at least 1 m. On the second bout the increase from first to
last call goes from **0.184 m** unshifted to **5.236 or 6.559 m**. These
are alternative readings of the same two traces. The data do not tell us
which reading to use.

[First plan](../../experiments/coda-clock-plan.md) ·
[Additional checks](../../experiments/coda-clock-check.md) ·
[Replay](../../experiments/README.md#april-coda-clock)

## What was known

[@lazarevtill in #429](https://github.com/DenisSergeevitch/whales2human/pull/429)
reported A minus B on tags 091a/b as 2011.47 s from shared search clicks
and 2000.20 s from shared codas. The two methods agreed closely on
090 and 119. A relative offset alone cannot tell us how to join either
coda clock to its own movement record. We asked whether the same four
clicks recur in two tables **on each tag separately**. We also tested how
much the choice would matter for the depth comparison in
[@Takexito's #297](pair-range.md). The question matters for short
movement windows such as [#453](https://github.com/DenisSergeevitch/whales2human/pull/453).
The turn forecast is rechecked separately in that PR.

We knew the published clocks, #297's endpoints and earlier lag summaries.
The [first plan](https://github.com/weals-theater/whales2human/blob/cdfcd28c56c4f602cf5f7a9232dafad3869700cf/experiments/coda-clock-plan.md)
was committed locally before matching or changing the depth joins. Its
public copy followed the run. These are three reused dates, including
the already scored 091 day. No training, new encounters or prediction of
future behavior. Both tables are available only after recording. The
comparison assigns neither caller nor recipient.

## Test on each tag

Take any role in [S01, Sharma et al. with Project CETI and the Dominica
Sperm Whale Project](../../SOURCES.md#s01-dominica-dialogues). Require
at least four clicks and three positive opening gaps. Compare to the
sorted unique detection times for the same tag in
[S429C, Marques and the field teams](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales).
Seek four consecutive detections. The first must lie within 100 ms
of the shifted coda start. The other three must each fall within 3 ms
of their expected time relative to that detection. Reject multiple
matches and any unique hits sharing a detection within the same test.

A winning offset needs at least three clean hits in at least two recording
excerpts (REC) and strictly more hits than every rival. Compare zero,
+11.27 and −11.27 s to each other, to the 60 nonzero integer shifts from
−30 to +30 s and to reversing the three gaps or using the other tag's
raw clock at each of the three candidate offsets. All four reference tags
must favor zero. On 091 the two tags must then distinguish shifting A
forward from shifting B back. A clear incompatible outcome on both tags
would defeat the single-tag explanation. Otherwise abstain.

The three near counts give the number of eligible rows with even one
detection in the start window at the indicated shifts. Each tag has its
own denominator. A coda on two tags can appear in both rows of this table.

| Date | Tag | Eligible / rows | Unique detections | Near 0 | Near +11.27 | Near −11.27 | Best four-click count |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-29 | 119a | 93 / 95 | 34,648 | 0 | 0 | 0 | 0 |
| 2014-04-29 | 119b | 92 / 94 | 23,139 | 0 | 0 | 0 | 0 |
| 2015-03-31 | 090a | 333 / 334 | 28,071 | 0 | 4 | 2 | 0 |
| 2015-03-31 | 090b | 296 / 297 | 25,531 | 2 | 5 | 2 | 0 |
| 2015-04-01 | 091a | 119 / 119 | 25,788 | 0 | 1 | 1 | 0 |
| 2015-04-01 | 091b | 130 / 130 | 24,453 | 4 | 7 | 1 | 0 |

**Abstain.** No candidate or decoy had a hit at 1, 3 or 5 ms. There were
no ambiguous hits, shared-detection vetoes or contributing RECs to omit.
Even the seven starts near +11.27 s on 091b failed the four-click test.
Neither dropping a date nor dropping an excerpt can supply the missing
positive controls.

**Post hoc coverage check.** After seeing the zeros we removed the start
window and uniqueness requirement. At 3 ms no eligible row had a matching
quadruple anywhere on its own tag. Changing a constant offset cannot
alter these relative times. At 5 ms only S01 lines 2189 and 2294 on 090a
and 2445 on 090b had any match, still none on 091. All line numbers
count the header as line 1. The detection list may omit coda clicks or
include extra detections between them. Different marking or timing errors
could also break a match. We cannot infer silence, identify direct paths
or echoes, or select a tag to correct.

## What a shift would change

Hold [#297's links](../../experiments/pair_range.py) fixed. Of 88 candidates
on 091, 28 fell outside the timing window, six had wearer credit on both
sides, two on neither and four had competing marks. The remaining 48
shared calls count once each in two bouts separated by over 120 s.
The local role labels reproduce that selection without verifying identity.
Read [S06, Jacobs et al. v2](../../SOURCES.md#s06-depth-and-posture)
depth at the last 10 Hz sample at or before each shifted time on its own
tag. Compare the absolute depth gap at the first and last link. A negative
change means the two depths became more similar. No sample was missing.

| S01 A/B lines, first to last | Links | Shift of coda times | First gap (m) | Last gap (m) | Change (m) | Gaps changed ≥1 m |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 2645/2736 to 2671/2762 | 15 | Neither | 2.783 | 2.372 | −0.412 | 0 |
| | 15 | A +11.27 s | 13.201 | 9.824 | −3.377 | 15 |
| | 15 | B −11.27 s | 14.123 | 12.350 | −1.773 | 15 |
| 2695/2765 to 2735/2805 | 33 | Neither | 2.258 | 2.442 | +0.184 | 0 |
| | 33 | A +11.27 s | 12.281 | 17.518 | +5.236 | 33 |
| | 33 | B −11.27 s | 11.777 | 18.335 | +6.559 | 33 |

Changes use unrounded depths. Perturbing either single-tag shift by
±0.1 s still changes 48/48 gaps by at least 1 m. The changes from first to
last span −3.411 to −1.730 m and +5.208 to +6.561 m across those four
perturbations. The signs already held without a shift. With fixed links
and a free intercept, adding a constant to the delay leaves the acoustic
slope unchanged. The fitted path changes stay −0.139 and +2.984 m. This
leaves #297's acoustic classifications and inconclusive verdict intact.

**Post hoc split check.** After seeing both single-tag results we tried
adding x to A and x − 11.27 to B for every x from 0 to 11.27 s. We checked
both endpoints and every change of the floor sample index. A single x
applies throughout each endpoint comparison. The changes span −3.517 to
−1.511 m in the first bout and +5.162 to +6.559 m in the second. The
closest any individual gap came to its old value was a **7.285 m** change
at 2700/2770, with x = 11.1755 s. The closest in the first bout was
7.452 m at 2671/2762 with x = 11.2264 s. This range covers only splits of
the specified discrepancy, with no extra common shift or time-varying
error. It is a sensitivity range on one date. Dropping that date leaves
no depth test.

## What would those depths require of the sources?

Suppose each credit really names the whale carrying that tag. How
far from its own tag would at least one sound have to originate?
This [follow-up plan](https://github.com/weals-theater/whales2human/blob/1b06480a1090fa86e780370c4362529781f0381b/experiments/coda-depth-plan.md)
was recorded after the depth results above. It compares the same
possible time alignments and uses no pulse features from
[#479](https://github.com/DenisSergeevitch/whales2human/pull/479).
[#295](https://github.com/DenisSergeevitch/whales2human/pull/295)
compares reciprocal range estimates with depth. Here the distance of
interest is from the emission point to the credited tag at reception.

Assume direct arrivals at 1500 m/s, relative clock rate within 50 ppm,
total error up to 1 ms per measured B minus A lag d, and up to 2 m
combined error in the depth gap, including sampling, sensor placement
and pressure error. These are scenarios without field calibration.
Subtract the depth allowance and floor at zero to get Z. The distance
between the two receiver positions at the two arrivals must be at
least Z. If every source lies within H of its credited receiver,
B path minus A path is at least Z − 2H on an A credit and at most
2H − Z on a B credit, by the triangle inequality.

For an A credit i and B credit j, subtract delays to eliminate the
unknown clock intercept. Use elapsed A time t in seconds and B as the
reference. Even with all errors in the favorable direction we need

    4H ≥ Z_i + Z_j − 1500 (d_i − d_j + 0.000050 |t_i − t_j| + 0.002).

Use the strongest nonnegative bound within each bout. Adding the same
constant to every lag cancels. A clock choice changes which pressure
samples give Z. The bound need not be physically attainable.

| First S01 line | Opposite-credit pairs | Original (m) | B −11.27 s (m) | A +11.27 s (m) | All splits (m) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2645 | 44 | 0 | 5.249 | 5.695 | 5.237 to 5.728 |
| 2695 | 260 | 0 | 5.435 | 6.230 | 5.417 to 6.230 |

For the first bout the limiting A-tag lines under the two corrections
(B then A) are 2654 with 2650 and 2651 with 2650. For the second they
are 2735 with 2734 and 2723 with 2722. Zero means the inequality
gives no information. The change in the bound exceeds the planned
3 m in both bouts for every split. Deleting any one link from both
joins leaves minima of 4.965 and 5.384 m. Using 100 ppm, 2 ms, 4 m
and 1536 m/s together gives minima of 3.360 and 3.578 m. The last
speed is a numerical stress test only.

**The result is insensitive to which call got which label.** Every
cyclic shift of the credits within a bout, including zero, also clears
3 m (15/15 and 33/33, ranges of minimum contrasts 5.048–5.684 and
5.417–7.747 m). These are dependent comparisons. A second calculation
with running maxima by direction on the full 0.1 ms grid reproduced
the bounds, omissions and shifts. Changing the join changes a necessary
constraint. It does not imply that anatomy or physical separation
changed, that either assignment is correct, or that a source more than
5 m from a tag is implausible.

## Verification and next observation

A second implementation used integer timestamps, rebuilt both bouts and
fitted slopes separately by credited direction. It recovered the zero
counts, endpoints and changes, also finding zero for reversed and
other-tag controls at all 60 additional integer shifts. Both checks used
the same underlying recordings. An exhaustive check at 112,701 values
of x spaced 0.0001 s apart reproduced the split extrema. Every possible
sample transition falls on that grid. Artificial exact and double-use
examples exercised the matching and rejection rules.

The clock remains open. Recover the file origins and raw audio tied to
each tag's pressure clock. Mark direct coda onsets blind to the movement
record and test the offsets against separate synchronization events early
and late on each tag. Until then, report movement results without 091 as
well as with it. Selecting a clock by the apparent movement response would
make that response part of the alignment rule.
