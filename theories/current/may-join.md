# T-PRNUM · Joining at the onset on the May 2018 tags

**Status: inconclusive (exploratory transfer check).** @OWNER · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · [frozen plan](../../experiments/may-join-plan.md) · [scorer](../../experiments/may_join.py) · [independent check](../../experiments/may_join_check.py)

## The question in plain words

A tagged sperm whale (the *wearer*) starts a coda, a short pattern of clicks.
Does another whale start its own coda in the next second more often
than chance? On the 2014–2016 Dominica tags this happens more often than
expected. [#104](https://github.com/DenisSergeevitch/whales2human/pull/104)
reported a 1.77× overlap excess there. Our own unsubmitted S19A run, which
controlled for the other voices' own calling cycle, found 1.78× in the first
second after a wearer onset. Every one of those estimates comes from the
same 2014–2016 deployments, and one tag dominates them.

Here the **same rule, unchanged**, is applied to different whales on
different days, annotated by a different team. These are the May 2018
worksheets of Gubnitsky et al. ([S04](../../SOURCES.md#s04-may-recordings)):
sw140a and sw140b on 20 May 2018, and sw143a on 23 May 2018.

## What was counted

- **Cue (case):** the first click of a wearer coda (`Focal` = 1) at time *s*.
- **Outcome (event):** the first click of a non-wearer coda (`Focal` = 0)
  in (*s*, *s* + 1 s]. The worksheets do not separate non-wearer voices.
- **Comparison:** within each worksheet (clip), all non-wearer onsets are
  rotated together around the clip's annotated span while the wearer
  stays fixed. This keeps the non-wearer stream's own rhythm and the clip's
  coverage. The expectation and the p value are exact (no random draws).
- **Local placebo:** the same count with every wearer onset shifted by
  ±2, ±3, ±4 or ±5 s. This compares the cue with nearby moments of similar
  activity.
- **Screens:** cross-view duplicate wearer codas (same day, other tag,
  equal click count, every gap within 2 ms) block their window. Non-wearer
  rows that share clicks with a wearer coda or copy it as a possible echo
  are removed. Sheets without role labels are excluded.

## Result

| | Onsets in window (O) | Expected (E) | O / E | Exact p (O or more) |
| --- | ---: | ---: | ---: | ---: |
| **Pooled, 15 informative clips** | **45** | **32.74** | **1.37** | **0.027** |
| 20 May 2018 (sw140a + sw140b) | 38 | 23.58 | 1.61 | 0.005 |
| 23 May 2018 (sw143a) | 7 | 9.16 | **0.76** | 0.80 |
| sw140a | 13 | 4.56 | 2.85 | 0.003 |
| sw140b (most non-wearer rows, 137 of 241) | 25 | 19.02 | 1.31 | 0.106 |
| Without sw140b | 20 | 13.72 | 1.46 | 0.078 |
| Local placebo mean (8 shifts) | 31.75 | | 1.42 (O / placebo) | |
| Inside the wearer coda (secondary, #104 style) | 39 | 33.52 | 1.16 | 0.200 |
| Possible wearer rows removed by IPI (secondary) | 28 | 18.89 | 1.48 | 0.028 |

Power to reach p ≤ 0.05 if the true ratio were the S19A value of 1.78×
was **0.99**. The frozen gates needed O/E ≥ 1.25, p ≤ 0.05, O/E > 1 on
**each** date, O/E > 1 without the dominant tag and O/E above the
local placebo. The pooled size and p passed. 23 May went the other way
(0.76), so the gate failed. A deficit that small is not significant
(p for 7 or fewer = 0.31), so the failure rule was not met either. **Verdict:
inconclusive.**

### Post hoc diagnostics (added after the verdict; not gates)

- Two of the eight placebo shifts reached the real 45: +3 s gave **51** and
  −5 s gave **46**. The others gave 17–42. A window 3 s after a wearer onset often
  lands near the wearer's next onset, so this placebo is contaminated by
  real windows. Even so, the observed count is not clearly above nearby
  moments. That pattern is **consistent with** shared calling activity
  explaining part of the excess. It does not identify a cause.
- If the true ratio were 1.78×, only **2.9%** of planted draws gave 45 or
  fewer. The May excess is therefore smaller than the S19A estimate.
- 23 May alone had power 0.58 at 1.78×. That date is too small to show
  a reversal on its own.

### Correction during the check

The first scored run gave placebo counts [44, 31, 18, 21, 17, 51, 42, 26],
E_local 31.25 and R_local 1.440. The independent checker counted four more.
The scorer had clipped shifted placebo windows at the clip's first click
with a half-open edge, which dropped an onset lying exactly there. After
the fix (separate commit, with a self-test that fails on the old code), the
counts are [46, 31, 19, 22, 17, 51, 42, 26], E_local 31.75 and R_local 1.417.
No gate or verdict changed.

## Accounting

27 worksheets: 8 have blank role labels (all sw140b: 7, 8, 28, 30, 31, 33,
36, 38) and are excluded. That leaves 19 sheets with 515 rows (243 rows
fell in the excluded sheets; 758 total). No row had a click-count
mismatch. 274 wearer onsets (cases): 274 used, **0 removed by the
cross-view duplicate rule** (no sw140a wearer coda matched an sw140b wearer
coda). The closest equal-count pair differs by at most 2.167 ms per gap
(found by the checker, printed by `--posthoc`), just over the 2 ms limit, so this count depends on the
threshold. sw143a has no partner tag that day. 241 non-wearer rows: 0 removed
as shared clicks and 0 as echo copies, so 241 were kept. Four clips have no non-wearer rows
and contribute nothing (sw140b 14, sw143a 1, 6, 9). Totals reconcile in
the scorer output. Of the 45 cue-window onsets, **38 come from 20 May**
and 25 from the single tag sw140b. Cases are not animals. sw140a and sw140b
were on the same day and may record some of the same non-wearer codas.

## Independent check

A separate agent wrote [may_join_check.py](../../experiments/may_join_check.py)
from the frozen plan alone, without reading the scorer. It has its own
worksheet reader and its own screens. For the exact rotation distribution it
uses brute-force midpoint evaluation between all breakpoints instead of the
scorer's event sweep, with the same estimand and the same exact Fractions.
It reproduces every accounting count and every per-clip N, |W|, L, O and E.
It also reproduces the per-tag, per-date and pooled O, E, R and exact p
(identical rational values, printed to six decimals), the dominant-tag drop,
the power (0.991, same seed and draw order), both secondaries and the
verdict. The only disagreement was the placebo edge bug above, now fixed in
the scorer. The checker does not repeat the S19A date-convention check or
the planted join and avoidance self-tests, which only the scorer runs. This
checks the calculation on the same data, not the biology.

## What this can and cannot say

- The worksheets are annotated excerpts. An empty window means *no
  annotated onset*, not silence. The rotation holds each clip's coverage
  fixed, but it cannot correct for coverage that changes within a clip.
- Non-wearer voices are not separated. The S19A own-cycle control
  therefore cannot be repeated here. The rotation keeps the pooled
  non-wearer rhythm instead.
- `Focal` is the annotators' wearer assignment. The IPI secondary removes
  non-wearer rows close in pulse interval to the wearer and leaves 1.48×.
  IPI scatter within a whale is large, so this does not prove separate
  callers.
- No model is fitted, so dropping the dominant tag means recomputing O, E
  and the exact null without it.
- Two dates are one more than none, but they are not enough to separate a
  general pattern from date-to-date variation.

## Next decisive test

Score the unchanged 1 s rule on a third independent set of encounters with
voice-separated annotation. On each date, compare it with the
non-wearer voices' own calling cycle and with a placebo that avoids other
wearer onsets. Freeze the rule before opening the data.

## Reproduce

See [experiments/README.md](../../experiments/README.md#may-onset-join).

## Sources

[S04](../../SOURCES.md#s04-may-recordings) worksheets (Gubnitsky, Mevorach,
Gero, Gruber and Diamant 2025) and [S19A](../../SOURCES.md#s19a-retagged-deployment)
`Tag` and `Date` columns (Assayag et al.), used only to check the date
convention. No rows are redistributed.
