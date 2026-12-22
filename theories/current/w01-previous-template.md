# [NEW] · Does the call before tell when a rapid call ends, beyond counting?

@aklto with Claude Code (Claude Opus 5.5) · 22 December 2026 · exploratory reanalysis of reused recordings · PR number pending

[Plan](../../experiments/w01-previous-template-plan.md) (committed before any fit) · [Replay](../../experiments/README.md#w01-previous-coda-template-against-the-counting-rival) · [Scorer](../../experiments/w01_previous_template.py) · [Independent recount](../../experiments/w01_previous_template_check.py) · [Post hoc diagnostics](../../experiments/w01_previous_template_diag.py)

**No stable gain over the counting rival: inconclusive, and what gain there is rests on one year.** At each click from nine
onward of a rapid coda, we forecast whether at most two clicks remain. The
rival is [T-1177](../failed/w01-count-clock.md)'s R2. It counts clicks and
tracks elapsed time, the current gap and recent tempo. We added what the
**previous coda in the same recording** says: whether its opening rhythm
matches this one, and if so whether its length puts the end within two
clicks or already behind. On average this saved 0.114 bits per coda
(fitted on Caribbean development dates, tested on the Pacific) and 0.143
(fitted on other Pacific years), but it lost on more dates than it won
(26/30 and 25/31) and both whole-year 95% intervals include zero. Under the plan, that is **INCONCLUSIVE**. Most of
the gain comes from **1989** (five dates). Without it, the gain is about
−0.02 in split A and +0.03 in split B. The Pattern stage's "settled" check
**does not pass**.

## Question and rule

- **Unit**: an annotated coda selected by [W01](../../discoveries/closing.md)'s
  opening screen. There are 115 Dominica codas on 5 development dates and 354
  Pacific codas on 56 dates in 14 years. Opportunities are clicks 9 up to W01's
  first 100 ms trigger, or the last click when it never fires. That gives 970
  Pacific opportunities, the same set as T-1177.
- **Previous coda**: in [S01](../../SOURCES.md#s01-dominica-dialogues), the
  latest earlier row of the same `REC` by `TsTo`, from any whale. In
  [S02](../../SOURCES.md#s02-pacific-codas), the row directly above on the
  same date. S02 has no times, so file order stands in for recording order
  (see limits). 103 of 115 and 341 of 354 codas have one.
- **P** = R2 + `match` (the previous coda has ≥ 9 clicks, and the median
  |log ratio| of shared gaps is ≤ 0.20) + `match × ahead` (previous length
  in j..j+2) + `match × exceeded` (previous length < j). Logistic, ridge 1,
  fitted on training codas only.
- **Score**: log loss in bits, summed per coda, codas averaged within date and
  dates weighted equally. Gain = R2 − P.

What the previous coda says, in the Pacific test set (opportunities ending
within two clicks / all):

| Previous coda state | Dominica (train A) | Pacific |
| --- | ---: | ---: |
| matched, its length within j..j+2 | 41/55 | 138/155 |
| matched, its length already passed | 6/6 | 28/35 |
| matched, longer than j+2 | 8/169 | 22/143 |
| not matched | 124/574 | 378/578 |
| no previous coda | 20/42 | 25/59 |

## Result

| Split | R2 | P | Gain R2−P | 95% whole-year bootstrap | Omit one year | Dates won/lost | Without Gal 2013 / Oga 2007–08 |
| --- | ---: | ---: | ---: | --- | --- | ---: | --- |
| A. S01 dev → S02 | 3.00358 | 2.89003 | **+0.11355** (3.78%) | −0.17102 to +0.53163 | −0.02347 to +0.23811 | 26/30 | +0.14711 / +0.20184 |
| B. S02 leave one year out | 2.59794 | 2.45512 | **+0.14282** (5.50%) | −0.00955 to +0.44503 | +0.02587 to +0.19765 | 25/31 | +0.18968 / +0.20686 |

PASS needed a positive gain with an interval above zero in both splits. A
also fails the omit-one-year rule. The independent recount uses its own
selection, its own linkage and a SciPy fit. It reproduces every loss and
gain of R2 and P, the bootstrap ranges, block removals and placebo for R2
against P, and returns INCONCLUSIVE. (After review, its `--extra` option
also recomputes the secondaries, the state table, dates won and lost, and
the 1989 split below; all agree.)

**Secondary (planned).** All values are R2-side gains in bits per coda,
first split A and then B.

- Without the rhythm gate (P0): +0.016 and +0.083.
- W01's trigger added to R2: −0.050 and +0.026, which reproduces T-1177.
- The trigger added to P: −0.005 and +0.031. **W01 adds nothing stable
  beyond the template either.**
- With a richer counter (R3: R2 plus log gap, log gap × click and log
  gap²), the template still gains +0.154 and +0.173 (intervals
  −0.061 to +0.512 and −0.008 to +0.487). R3 itself scores worse than R2
  on held-out data (3.33503 and 2.65893).

**Placebo (planned).** We replaced the previous coda with a random earlier
coda of the same recording and refitted, 200 times. The mean gains were
+0.032 (A) and +0.080 (B). The observed gain was reached by 3.5% of draws
in A and 16.5% in B. Part of the gain is about the call immediately before.
In B, much of it could come from the date's repertoire.

## Post hoc diagnostics (after the frozen verdict)

- **One year.** 1989 (five Galápagos dates) contributes +0.135 of A's
  +0.114 and +0.119 of B's +0.143. Its best dates, 1989-05-03 and
  1989-05-02, gain 3–4 bits each. In A, 2007 contributes −0.086. That
  comes mainly from 2007-02-09 (−3.29) and 2007-10-15 (−2.45). In B, 2007
  contributes +0.009, because 2007-03-31 gains +4.45. **The headline
  numbers come from a handful of dates.**
- **Coda weighting** gives +0.153 (A) and +0.189 (B).
- **Where the gain sits.** In B, +0.127 of +0.143 comes from the 333
  rhythm-matched opportunities. In A, the gain is split evenly between
  matched and other opportunities (+0.056 each). The A model shifts its
  intercept for the "not matched" state as well.

## After the blind review (post hoc)

A reviewer subagent that did not see our reasoning reran every command and
found no verdict-changing problem. Its points, and what we did:

- **Wording.** The first version led with the average gain. It now leads
  with "no stable gain", and the record lines were reworded to match.
- **Half of split A's gain is not template information.** In A, +0.057 of
  +0.114 sits at the 637 opportunities where all three template features
  are zero. Fitting P jointly moves R2's other coefficients and its
  intercept. With only 115 Dominica codas, that is partly recalibration.
  The random-earlier placebo carries the same columns and averages +0.032
  in A, so at most about +0.08 of A's gain could be about the call
  before. No recalibration-only control was run, because it would need
  Pacific data to set the intercept.
- **The placebo explains more than half of B.** Its mean of +0.080 is 56%
  of B's +0.143. The placebo pool includes the true previous coda, which
  slightly inflates the placebo.
- **R3 is not a stronger counter.** It scores worse than R2 on held-out
  data, so P3's gain over R3 partly repairs R3's overfit. It is not
  evidence against a richer counter.
- **The planned block checks missed the dominant year.** The plan named
  Galápagos 2013 and Ogasawara 2007–08, and removing either raises the
  gain. The year that carries the gain is 1989. Only A's omit-one-year
  rule caught it. B's omit-one-year range stays positive (+0.026 to
  +0.198), because removing 1989 still leaves +0.026. The 1989 dates
  include consecutive days (1989-05-02 and 05-03, the two best dates),
  so they are probably one group's sequence. The year bootstrap treats
  1989 as one cluster.
- **S02 dates are not single recordings.** The plan's "23,284 of 23,980"
  counts consecutive same-date rows in file order, reading the digits of
  the 3,113 non-numeric `coda_number` values (such as `TON0001`). The
  scorer never parses `coda_number`, so the parsing issue corrected in
  [#1599](https://github.com/DenisSergeevitch/whales2human/pull/1599)
  does not affect it. A "previous coda" on the same date can still come
  from another recording or group, and nothing here separates that.
- **Recount scope.** The recount originally covered only R2, P and the
  verdict. It now has an `--extra` option for the secondaries and
  diagnostics. The recount uses the same file-order rule and linkage
  definition as the scorer, so it checks the arithmetic, not those
  assumptions.

## What this says and does not say

- In the Pacific, a matching previous coda is a strong cue: 138/155 end
  within two clicks when its length says so, and 22/143 when it says more
  is to come. But R2 already captures much of that, and what is left is not
  stable across years.
- A **counting rival is not ruled out**. A different forecast, the call before,
  gives a positive but year-dependent gain. The settled check for Pattern
  stays at 3 of 4.
- No caller, listener, meaning or intention is implied. The previous coda can
  come from another whale. The target is the annotated boundary.

## Limits

- **S02 order is assumed.** In the file, 97% of within-date steps advance
  `coda_number` by one, and coda types interleave (16,323 runs for 4,162
  date-type pairs). That is consistent with recording order, but it is
  not shown. If rows were grouped by analyst batch, "the previous coda"
  would carry information no listener had. The placebo cannot fully
  separate this.
- **Annotation habit** (the T03 rival). One annotator cutting a session
  consistently would make neighbouring codas end alike. Not separable here.
- All recordings and W01 outcomes were seen before. Split A trains on only
  115 codas on five dates. Dates stand in for encounters, and the same
  animals can recur across dates.
- The 0.20 match threshold and the two-click window were fixed in the plan
  and not tuned. Other choices could give other gains.

## Next test

Freeze P (code and threshold) and R2, both fitted on all of S01 development and
S02. Score them once on a collection with time-stamped codas and recording
order outside S01–S05, with codas of 13 or more clicks. Score the same
opportunities and use the whole-encounter bootstrap. A positive interval there,
with a sequence-specific gain above the random-earlier placebo, would pass the
settled check for a forecast beyond counting.

Related: [#1591](https://github.com/DenisSergeevitch/whales2human/pull/1591) (rhythm-matched other-year peers for W01, inconclusive; there the information is the coda's own prefix matched across years, here it is the call before in the same recording), [T-1177](../failed/w01-count-clock.md) (the rival), [T-1530](../failed/call-memory.md), [#422](https://github.com/DenisSergeevitch/whales2human/pull/422), [#1111](https://github.com/DenisSergeevitch/whales2human/pull/1111), [#593](https://github.com/DenisSergeevitch/whales2human/pull/593), [#1170](https://github.com/DenisSergeevitch/whales2human/pull/1170) (forecasting the next coda's kind or count at its start on S01/S19A; none asks whether that history adds to an in-call stopping model, and none uses S02), [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) (W01 length ceiling). Added after review: [#206](https://github.com/DenisSergeevitch/whales2human/pull/206) (does the W01 slowdown track annotation batch or clan; bears on the annotation-habit rival here), [#1291](https://github.com/DenisSergeevitch/whales2human/pull/1291) (opening tempo and Pacific closing slowdown by clan) and [#1404](https://github.com/DenisSergeevitch/whales2human/pull/1404) (another whale's call does not change a call's ending). None uses the previous coda as a feature.
