# T03 · Which call actually comes next?

**Find the next annotation before removing views of the same exchange.**
In a reconstruction of [issue #173](https://github.com/DenisSergeevitch/whales2human/issues/173),
30 of 2,473 consecutive pairs skip at least one original same-label
annotation. For example, on `sw090b004_27614`, label 2, the call on
CSV line **2496** ends **2.9861 s** before line **2498** starts.
Removing lines 2498, 2499, 2500 and 2502 as possible second views
links 2496 directly to **2504**. That gives **20.9816 s**. All four
intervening annotations still matter for timing on this recorder.

The median interval ratio after a successful [W01 ending forecast](../discoveries/closing.md)
is **0.8732** on one intact tag per Dominica date, **0.9407** giving
each contributing date equal weight and **0.9647** without the busiest day.
The estimated size depends on how we weight calls, groups and dates.
The birth encounter gives a ratio close to one. Neither result can
establish acoustic silence or identify a listener.

@aumkara · 2026-12-20 · exploratory · [plan and amendments](ending-interval-audit-plan.md)
· [replay](ending_interval_audit.py) · [open question](../theories/current/endings.md).
The issue by @RenatBogdanov describes a package without a source link.
This is a fresh calculation from the two CSVs. Matching the printed
numbers cannot establish which code produced them.

## What goes into a ratio

A coda is a series of clicks. In an eligible fast opening W01 looks for
the first gap of at least 100 ms ending at click nine or later.
A **hit** means that at most two
more clicks follow in the annotation. We know this at the annotated
end. All remaining rows, including misses and abstentions, form the
comparison. This is a retrospective description of follow-up.

Within the same recording and local label, subtract the last click
time from the next annotated start. Exclude negative intervals and
leave final rows unscored. Divide each hit interval by the median
comparison interval in its group, requiring a positive median. A ratio
of one is the local baseline. The result below is the median of those
ratios. Groups are recording × label; dates include all groups recorded
on the same day. No resampling of individual calls or significance test.

| Selection | Rows | Eligible | Issued | Hits | Hit with successor | Ratios / groups | Pooled | Equal groups | Equal dates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S01 most rows per day, primary | 2,491 | 104 | 65 | 62 | 57 | 56 / 17 | 0.8732 | 0.9647 | 0.9407 |
| S01 first tag alphabetically | 2,442 | 104 | 65 | 62 | 57 | 56 / 17 | 0.8732 | 0.9647 | 0.9407 |
| S01 all views, inventory only | 3,030 | 124 | 75 | 72 | 66 | 64 / 21 | 0.8732 | 0.9647 | 0.9407 |
| S01 reconstructed #173 | 2,748 | 115 | 74 | 71 | 65 | 62 / 19 | 0.8623 | 0.9647 | 0.9407 |
| Same rows, original adjacencies only | 2,748 | 115 | 74 | 71 | 64 | 61 / 19 | 0.8528 | 0.9272 | 0.9407 |
| S05 all 17 segments together | 5,731 | 96 | 84 | 79 | 77 | 77 / 16 | 1.0189 | 1.2295 | 1.0189 |

Equal groups and equal dates take a median of the respective medians.
The rows reuse observations. The launch W01 benchmark, which handles
cross-tag duplicates for long calls only, reproduces 71/74 and 79/84.
The primary comparison keeps intact windows on one tag per date.

| Development date | S01 rows per tag | Primary ratios | Median | Pooled omitting date |
| --- | --- | ---: | ---: | ---: |
| 2014-04-16 | 106a 107, b 68 | 7 | 0.9407 | 0.8528 |
| 2014-04-24 | 114a 1, b 50 | 0 | — | 0.8732 |
| 2014-04-29 | 119a 95, b 94 | 0 | — | 0.8732 |
| 2015-03-02 | 061b 1,284 | 35 | 0.8503 | 0.9647 |
| 2015-03-19 | 078a 185, b 20, c 59 | 4 | 1.0270 | 0.8623 |
| 2015-03-26 | 085a 436 | 7 | 1.1906 | 0.8718 |
| 2015-03-31 | 090a 334, b 297 | 3 | 0.7185 | 0.8745 |

Two of five contributing dates go the other way. The sign survives the
planned checks, but one day supplies **35/56** ratios. Omitting it moves
the pooled estimate from 0.8732 to 0.9647. On the reconstructed sample
it supplies 35/62. These sensitivity ranges describe this collection;
they cannot support the per-hit confidence interval quoted in #173.
S05 has one date, 2023-07-08.

## Where 2,748 comes from

The first inventory disagreed with both totals quoted in the issue.
Before comparing gap patterns we specified a diagnostic in `b63954a`.
Keep the earlier surviving CSV row of equal length when every gap
differs by less than 2 ms. Apply this across different tags on a date,
then across different windows of each tag. The second step has no time
test. The plan keeps all such rows in the primary analysis.

| Shape check | Start | Cross-tag drops | Remaining | Cross-window drops | Remaining |
| --- | ---: | ---: | ---: | ---: | ---: |
| Require an actual gap | 3,030 | 270 | 2,760 | 9 | 2,751 |
| Let two empty gap lists match | 3,030 | 271 | 2,759 | 11 | 2,748 |

The latter reproduces the reported total. The nine pairs with a
measurable gap involve nine distinct later rows. Two of the 11 pairs are
single clicks with **no gap to compare** (lines 187/866 and 1667/1908).
Across all 11, the time from the end of one to the start of the other
is **254.049 to 21,642.696 s** on the same tag clock. Even the nearest
pair (416/484) starts 254.784 s apart. Restore these rows. The
reconstructed median remains **0.862314** with all 11 restored.

After seeing that result we checked direct adjacency (`5111753`).
The first stage alone creates 19 new adjacencies. Together the stages
create 30, including the example above, the single one touching a hit.
No new hit→hit pair is created. Keeping only original neighbors removes
the artificially long interval and reduces the number of ratios by one.

**2,381 remains unexplained.** It is 367 below 2,748. It cannot be the
count from keeping any one whole tag per development date: to get there
from the largest tags requires a reduction of 110. Switching 078a alone
costs at least 126. The other possible reductions are 39, 49, 1 and 37;
they sum to 126, and no subset can remove the excess 16. The original
selection log is needed. The issue's “18 checks” versus 16 fields also
requires the original verifier. Neither discrepancy is resolved by a
match to the medians.

## Disjoint transitions and short intervals

Among the 2,748 reconstructed rows, 275 recording-label groups leave
**2,473** transitions. They split into **40/65** hits after hits and
**26/2,408** after other calls. The overall 66/2,473 includes both;
2,747 would connect across groups. On the primary sample the same
counts are **37/57** and **23/2,225**. The longest hit run has eight
calls. On S05 the counts are **11/77** and **66/5,551**, with a
longest run of four. This is descriptive clustering. Adjacent transitions
share calls.

| Lag sample | Under 300 ms after hit / other | Under 600 ms after hit / other |
| --- | --- | --- |
| S01 primary | 0/57 · 0/2,225 | 3/57 · 8/2,225 |
| S01 reconstructed | 0/65 · 0/2,407 | 3/65 · 8/2,407 |
| S05 | 8/77 · 516/5,551 | 15/77 · 940/5,551 |

One S01 overlap (3514→3516) counts as a transition but has negative
lag. In the reconstruction, three of the 65 hit intervals have no
local baseline (starting lines 466, 1510 and 2461). Restricting to
the 62 with a baseline gives 0/62 and 3/62, as in #173. A **post hoc**
accounting check excludes W01 misses and calls with fewer than three
clicks from the controls. This gives exactly the other printed short
counts: S01 2,407 − 2 − 8 = 2,397, with 0 and 8 short intervals;
S05 5,551 − 5 − 0 = 5,546, with 516 and 939. Other filters might
give the same totals. We did not adopt this filter for the analysis.

**Audio-review candidates, S01 CSV lines counting the header as 1:**
400→401 (325.6 ms) and 401→402 (392.5 ms) share a middle call on
`sw061b002_14375`, label 1. Line 1362→1363 (502.8 ms) is on
`sw078a001_3209`, label 2. That is two stretches on two dates.
Blindly recounting the audio around these boundaries could test whether
the next clicks continue the previous train. The table alone cannot.

[#149](https://github.com/DenisSergeevitch/whales2human/pull/149)
reports 0/3,429 and 524/5,628 under 300 ms on its broader samples.
We also get 524/5,628 on S05. In #149's merged reading the S05
W01 score falls from 79/84 to 71/84. That sensitivity concerns the
declared ending itself. Here we retain the marked boundaries and compare
the subsequent intervals with a local median. We restrict S01 to the
development dates. See also the moved-boundary plans in
[#107](https://github.com/DenisSergeevitch/whales2human/pull/107)
and [#167](https://github.com/DenisSergeevitch/whales2human/pull/167).
[#159](https://github.com/DenisSergeevitch/whales2human/pull/159)
reconstructs the S05 labels from timing and row order. Labels here are
local annotation tracks. No independent caller, echo, arrival or
continuity test was possible. Keep T03 open.

## Replay

Use Python 3.11+ with the standard library, [S01](../SOURCES.md#s01-dominica-dialogues)
from Sharma et al., Project CETI and DSWP (2024), and the original
[S05](../SOURCES.md#s05-birth-encounter) Haifa annotations from Aluma
et al., Project CETI and DSWP. The source ledger gives versions, credits,
links and terms. The script checks the launch hashes and, as regression
checks added after counting, the selection and transition totals. No source rows
redistributed. Keep the optional `--details` output local.

```sh
python3 -I experiments/ending_interval_audit.py \
  "$D/S01/sperm-whale-dialogues.csv" "$D/S05/Haifa_annotations.csv"
```

`primary` is the largest tag per day. `empty-both` is the reconstruction;
`direct-both` retains its rows but refuses to bridge deletions. `edge`
gives sample, predecessor and successor lines, both states and interval
in nanoseconds. `drop` gives filter, stage, retained and removed lines.
`skip` gives sample, predecessor, actual next and substituted next line.
The agent checked the replay separately using fixed-point decisions,
SQL window functions and rational medians. Across ten overlapping
selections it matched all 27,704 transitions, 561 filter removals and
49 skipped-successor flags. These are counts of computational checks.
