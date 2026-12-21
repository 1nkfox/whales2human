# T-426 · Does another whale's coda delay the listener's next tail stroke?

**Inconclusive.** When another whale's coda ended at the tag of a whale
swimming steadily at depth, the listener's next tail stroke was late by
more than half a cycle in **14 of 91 cue cases** (coda ends, not
animals: 51 of the 91 cases and 11 of the 14 delays come from one tag
wearer, `sw061b`). At comparable moments with
no annotated coda it was late in **825 of 12,890** (6.4%). One recording
date carries the difference. Without it, codas were followed by a late
stroke in **3 of 40** cases (7.5%) against 6.4%. Dropping that date and
refitting made the forecast slightly worse. The pattern fits a pause in
swimming while listening. It fits shared ascent behaviour on one whale
equally well.

[Plan before scoring](../../experiments/stroke-pause-plan.md) ·
[Code](../../experiments/stroke_pause.py) ·
[Independent check](../../experiments/stroke_pause_check.py) ·
[Replay](../../experiments/README.md#stroke-pause-after-a-coda) ·
[#426](https://github.com/DenisSergeevitch/whales2human/pull/426) · @Takexito
with Claude Opus 5.5 (Claude Code)

## The prediction

A swimming sperm whale beats its tail at a steady rate. We accepted
rhythms of 3–10 s per stroke. Each stroke tilts the body slightly,
so the stroke rhythm shows up as a small oscillation in the
[S06](../../SOURCES.md#s06-depth-and-posture) pitch record. The tag also
records the codas the wearer hears. A whale that pauses to listen should
skip or delay its next stroke right after a coda. This test looks at a
single stroke, measured against the listener's own ongoing rhythm.
Earlier stroking tests ([#171](https://github.com/DenisSergeevitch/whales2human/pull/171),
[#106](https://github.com/DenisSergeevitch/whales2human/pull/106))
counted strokes over 30 s, mostly near the surface. A brief pause can
leave such a count unchanged. A pause also need not produce the jerk tested in
[#286](https://github.com/DenisSergeevitch/whales2human/pull/286).

- **Cue.** The end of a coda that [S19A](../../SOURCES.md#s19a-retagged-deployment)
  marks as not from the wearer (`Focal` = 0), on the wearer's own tag.
- **Listener state.** At least 20 m deep, four or more stroke marks in the
  previous 30 s with median period 3–10 s, variation (CV) at most 0.25 and
  amplitude at least 1°, and the latest stroke no more than 1.5 cycles
  old. The wearer was not itself calling.
- **Forecast.** From the last stroke and the median period, project the
  next stroke after the cue (F). **Delayed** means no stroke by F + half a
  period. An early stroke counts as not delayed.
- **Comparison.** Moments on a 10 s grid on the same tags that meet the
  same state rules, with no annotated coda in progress and none ended in
  the last 10 s. These are "no annotated coda" moments, not silence.
- **Baseline forecast.** Depth, depth rate, mean pitch, period, CV,
  amplitude, phase in the cycle and annotated codas in the last 30 s. A
  ridge logistic model is fitted on the other development dates and
  scored on the held-out date. The cue model adds "a coda just ended".
- **Rival.** Dive phase. Whales call in particular parts of a dive, and
  they also stop stroking (glide) in particular parts of a dive.

Every feature uses only sensor samples at or before the cue
(`floor(t × fs)`) and only codas that had finished. The stroke filter is
causal (it runs forward only). A built-in test overwrites every sample
after the moment and adds a later coda, then checks that no feature or
eligibility decision changes. It covers cues and controls on 133 moments.

## What happened

Development dates (dates from the S01 `Date` column of each tag's codas):

| Date | Tags | Cues delayed | Controls delayed | Brier gain from the cue | Excess delays at cues |
| --- | --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 106a, 106b | 0/5 | 96/1905 | −0.000024657 | −0.060 |
| 2014-04-24 | 114b | 0/9 | 78/1239 | −0.000161758 | −0.162 |
| 2014-04-29 | 119a, 119b | 1/3 | 176/2898 | +0.000002855 | +0.255 |
| 2015-03-02 | 061b | **11/51** | 59/858 | **+0.000435840** | **+0.172** |
| 2015-03-19 | 078a, 078b, 078c | 0/0 | 242/2774 | (no cue) | — |
| 2015-03-26 | 085a | 0/4 | 43/793 | −0.000119946 | −0.044 |
| 2015-03-31 | 090a, 090b | 2/19 | 131/2423 | +0.000087982 | −0.020 |
| **All** | 12 tags | **14/91** | **825/12,890** | **+0.0000367195** (3/6 positive) | |

"Excess delays" is the held-out cues' observed delay rate minus the
baseline forecast for them.

| Verdict gate (predicted direction: more delays after codas) | Result | Passed |
| --- | --- | --- |
| Mean held-out Brier gain > 0 | +0.0000367 | yes |
| Gain > 0 on a majority of dates | 3 of 6 | **no** |
| Cue coefficient > 0 in every fold | 6 of 6 | yes |
| Tag-stratified risk difference > 0 | +0.089 (date bootstrap 95% −0.032 to +0.138) | yes |
| Permutation p ≤ 0.05 (cue labels shuffled within tag, 1000 refits) | 0.053 | **no** |
| Drop 2015-03-02 from training and testing, refit: gain > 0 | −0.0000248, coefficient negative on 2015-03-31 | **no** |

Each gate checks the predicted direction. A synthetic set in which codas
make strokes earlier is classified "fails". A synthetic set in which
they make strokes later is classified "supported".

**Later dates** (already spent, scored once with the development fit,
not part of the verdict): mean gain +0.000349, positive on 1 of 7 dates,
risk difference +0.004. The only positive date is 2016-04-24 (`sw115b`):
3/7 cues delayed against 15/128 controls. Its tag has only 128 eligible
control moments. 2016-04-12 (`sw103a`) had 1 delay in 16 cues against
79/1,091 controls (gain −0.000459). The other five later dates had 0
delays in 24 cues. *Earlier version* (without `sw103a`): mean gain
+0.000484, positive on 1 of 6 dates, risk difference +0.011. See
[adding sw103a](#correction-adding-sw103a-to-the-later-dates).

### Counterexamples and the dominant date

On `sw061b` (2015-03-02) the 51 retained cues fall into 11 calling
episodes (separated by more than 600 s). Six of its 11 delays come from
one episode of 13 cues between 15,517 and 16,220 s on the tag clock
(S19A file lines 524–762). Five of these six (lines 695, 701, 708, 741
and 762) came while the listener rose from about 170 m to 24 m with its
head up, and its stroke period lengthened to between 5.5 and 8.5 s. The
sixth (line 550) came at 90 m while it descended slowly. A rising whale
may stop stroking and glide near the surface. A coda and an ascent glide
would then coincide without one causing the other. The model's
depth-rate and pitch terms did not absorb this. Post hoc, split by
vertical direction (development): rising (faster than 0.3 m/s) 8/47
delayed versus 7.4% of rising controls, level 2/12 versus 6.5%,
descending 4/32 versus 5.6%.

Cases that went against the prediction include all nine cues on
2014-04-24 (`sw114b`) and all twelve on 2015-04-10 (`sw100a`, `sw100b`).
None of these was followed by a delayed stroke.

### Secondary checks (not part of the verdict)

- **Before the coda.** For 59 development cues we measured the same
  listener again, starting 1.5 cycles + 0.1 s before the coda's first
  click, with the cycle measured at that earlier moment from its own past
  ([corrected after review](#correction-placebo-timing-from-the-placebo-moment)).
  That second check ends before the coda begins. Delays occurred at
  8 cues only, before the coda only at 3, both at 0. This is consistent
  with a coda-locked effect. It is too small to separate one from an
  ascent that began between the two moments. *Earlier version* (cycle
  measured at the coda's end): also 59 pairs, 8 cue-only, 3 before-only,
  0 both, but 4 of the 59 pairs were different cues.
- **Timing residual.** On average, the next stroke came 0.092 cycles later
  than forecast after cues (median 0.042) and 0.005 cycles later at
  controls (median −0.013). Residuals are capped at −0.5 and +2 cycles.
- **Coverage.** Controls restricted to the annotated span of each
  recording segment (247 controls): risk difference +0.147, but the
  Brier gain fell to −0.0051. With so few controls the model is unstable.
  This check uses later marks to define the span and serves only as a
  coverage sensitivity check.

## Counts and exclusions

Cue candidates: 2,510 (2,353 non-wearer rows plus all 157 rows of
`sw133b`, which has no `Focal` value) = **138 retained** + 157 no wearer
label + 12 cue end unknown (more than 40
clicks) + 2 sensor gap + 1,095 shallow + 168 no rhythm + 510 irregular
rhythm + 52 weak rhythm + 21 rhythm already interrupted + 67 wearer
calling + 13 another coda's end unknown + 88 duplicate in history + 10
duplicate in target + 177 spacing (another retained cue within 10 s).
(An earlier version of this sentence gave 122 retained, the count before
`sw103a` was added; the listed counts sum to 2,510 only with 138, the
figure in the [replay notes](../../experiments/README.md#stroke-pause-after-a-coda).)
Control candidates: 72,307 grid moments = **21,103 retained** + 78 sensor
gap + 31,564 shallow + 2,099 no rhythm + 15,709 irregular + 943 weak + 415
already interrupted + 29 wearer calling + 324 coda nearby + 1 coda end
unknown + 24 duplicate in history + 18 duplicate in target. The 7
development dates hold 91 cues and 12,890 controls; all other retained
rows are on later dates.

*Earlier version* (before `sw103a` was added): 122 retained cues, with
87 no sensor file (`sw103a`), 1,090 shallow, 165 no rhythm, 477
irregular, 50 weak, 20 already interrupted, 59 wearer calling and 158
spacing; 67,837 control moments = 20,012 retained + 75 sensor gap +
28,867 shallow + 2,027 no rhythm + 15,177 irregular + 920 weak + 389
already interrupted + 28 wearer calling + 299 coda nearby + the same
remaining counts.

**Cross-view duplicates.** 457 rows are flagged: a wearer coda that
appears on another tag of the same date, with the same click count and
every gap within 2 ms. Both views are flagged. Duplicates removed 98 cue
cases (88 in history, including flagged cues, and 10 in the target
window) and 42 control moments (24 and 18). The target-window block is
the only rule that looks past the prediction moment, and it is counted
separately.

## What this cannot show

- **Clock alignment.** Sound times (S19A `TsTo`) and sensor samples were
  aligned by tag-file seconds, as in earlier studies. We could not check
  that alignment to a fraction of a stroke. An offset of a few seconds
  would blur a real effect toward zero.
- **Unannotated sound.** A control moment can contain unannotated codas
  or another whale's echolocation. Missing annotation is not silence.
- **What a stroke mark is.** A mark is an upward zero crossing of
  band-passed pitch (0.10–0.35 Hz). It was not validated against
  accelerometer stroke detection. Turns and posture changes can create or
  hide marks.
- **Independence.** The unit counted is a cue case (one retained coda
  end), not a listener. The 91 development cue cases come from 9 tag
  deployments on 6 dates: `sw061b` 51, `sw090b` 10, `sw090a` 9, `sw114b` 9,
  `sw085a` 4, `sw106a` 3, `sw106b` 2, `sw119b` 2, `sw119a` 1. We did not
  establish how many distinct animals wore these tags. Cues within one episode share a dive and a social
  context. The date bootstrap and leave-one-date-out scoring treat dates
  as units, but 6 of 6 scored development dates are few. *Earlier
  wording* in the [review record](../../DISCOVERY_REVIEWS.md) said "14/91
  listeners". It was corrected after the automated review of
  [#426](https://github.com/DenisSergeevitch/whales2human/pull/426).

## Independent check

[`stroke_pause_check.py`](../../experiments/stroke_pause_check.py) was
written from the plan without importing the scorer. It has its own CSV
reader, its own direct-form filter loop with the same Butterworth
coefficients, its own crossing search and medians, and a plain-Python
Newton solver for the same penalized logistic loss. It rebuilt all
21,241 cases with identical labels (20,134 before `sw103a` was added).
Features agree to 1e-9, the last printed digit. Every fold
gain, the dominant-date refit, the later-date scores and both risk
differences agree to nine printed decimals. It does not repeat the
random bootstrap and permutation.

The check exposed a bug, fixed before this report. At 44 control moments
the projected stroke fell exactly on the grid time. The scorer's
floating-point floor placed the forecast at the moment instead of strictly
after it, as the plan requires, and 8 labels differed. Both programs now
use exact fractions for the period, forecast and outcome edge. The
verdict did not change. The mean gain moved from +0.0000366 to +0.0000367
and the permutation p from 0.052 to 0.053.

## Correction: adding sw103a to the later dates

The plan excluded `sw103a` (2016-04-12) only because its sensor file was
not in our input set. In review, @vezmenov
([#426](https://github.com/DenisSergeevitch/whales2human/pull/426))
pointed out that [S06](../../SOURCES.md#s06-depth-and-posture) v2
`sw16_103aprh10.mat` is in the archive and matches the hash already
pinned in the main [manifest](../../experiments/inputs.sha256). We
verified the hash and added the file to
[stroke-pause.sha256](../../experiments/stroke-pause.sha256). No rule
changed. Adding the file is a deviation from the plan's input list. The
plan itself is unchanged. 2016-04-12 is a spent later date, so this
changes only the labelled secondary.

- **Recount (both scripts, independently).** 87 non-wearer candidates:
  16 retained, 33 irregular rhythm, 19 spacing, 8 wearer calling, 5
  shallow, 3 no rhythm, 2 weak rhythm, 1 rhythm already interrupted. 4,470
  grid moments, 1,091 retained. **1/16 cues delayed vs 79/1,091 controls
  (7.2%)**, held-out Brier gain −0.000459. This matches the reviewer's
  independent count.
- **The single delay** is S19A file line 3165 at 8,281.82 s on the tag
  clock, depth 325.6 m, descending 1.36 m/s, period 7.5 s, forecast
  deadline 8,287.45 s, next mark 8,289.4 s.
- **Descent breakdown (descriptive, post hoc).** Twelve of the 16 cues came
  while the listener was descending faster than 0.3 m/s. 1 of these 12 was
  delayed, against 40/389 (10.3%) descending controls on this tag. None
  were level (controls 11/297). 0 of 4 ascending cues were delayed
  (controls 28/405). This spent date gives the proposed descending-or-level
  restriction no support. It is not a test of that restriction. All later
  dates together: descending 4/41 cues vs 223/3,492 controls, ascending
  0/6 vs 242/2,852 (earlier version 3/29 vs 183/3,103 and 0/2 vs 214/2,447).
- **Primary verdict unchanged.** 2016-04-12 is not a development date.
  Every development count, fold gain, permutation p, placebo and
  annotated-span number is identical to the earlier run. The verdict stays
  **inconclusive**.

## Correction: placebo timing from the placebo moment

In review of [#426](https://github.com/DenisSergeevitch/whales2human/pull/426),
an automated reviewer noted that the pre-coda placebo time used the stroke
period P measured at the **coda's end**. The [plan](../../experiments/stroke-pause-plan.md)
says P is measured at the placebo moment t_p itself. The period at the coda's
end includes strokes made during and just before the coda, so the placebo
moment depended on later behaviour. The plan is unchanged; this section records
the deviation and its fix.

- **New rule (post hoc implementation of the plan's wording).** P at t
  depends only on k = floor(t × fs). Both scripts scan k forward from the
  earliest possible placebo sample (P = 10 s) and take the first t_p =
  coda start − 1.5 P(t_p) − 0.1 s whose own sample is k and whose P is
  3–10 s. P(t_p) uses marks at or before t_p only, and the choice of t_p
  uses no sample after t_p. With P read at t_p, the placebo outcome closes
  by coda start − 0.1 s, so the "window overlaps cue" exclusion can no
  longer occur. When no such t_p exists, the cue abstains as "no
  placebo-local timing". The old rule is kept as a labelled sensitivity.
- **Self-tests.** On a synthetic stroke train that slows just before a
  coda, the new rule places the placebo at 92.4 s and finds no delay,
  while the cue-end rule places it at 88.8 s and finds a delay. On real
  placebo moments, overwriting every sample after t_p does not move t_p
  or change any placebo feature.
- **Recount (both scripts agree).** All dates: 89 placebo moments scored
  (earlier version 89). Abstentions: 24 irregular rhythm (26), 15 no
  placebo-local timing (new reason), 5 wearer calling (6), 2 weak rhythm,
  1 rhythm already interrupted (0), 1 duplicate in history, 1 shallow,
  0 no rhythm (8), 0 window overlaps cue (5). 83 moments are scored under
  both rules; 17 have the same t_p, and 1 label changed (`sw103a`, S19A
  line 3159, a later date: delayed before the coda under the old rule, not
  delayed under the new one).
- **Development pairs.** 59 (earlier version 59): 55 shared, 4 entered
  (`sw061b` line 762, `sw085a` 1828, `sw090b` 2383, `sw114b` 3404) and 4
  left (`sw061b` 701 and 718, `sw106b` 3392, `sw114b` 3422). No shared
  pair changed its label. Delayed at the cue only 8, before the coda only
  3, both 0, neither 48. These are the same totals as before.
- **Verdict unchanged.** The placebo is a secondary check. No primary
  number changed, and the verdict stays **inconclusive**.

## Correction: a skipped permutation test no longer counts as p = 0

The automated review of [#426](https://github.com/DenisSergeevitch/whales2human/pull/426)
also found that `--perms 0` made the scorer report `permutation p: 0.0`
without running any permutation. That passed the p ≤ 0.05 gate. On this
data set other gates already failed, so the verdict was still
inconclusive. A case table that passed every other gate would have been
called supported without a null test. Now `--perms 0` leaves p unknown
and prints "not computed", and an unknown p cannot pass the gate.
Negative counts are rejected. The checker has the same rule. It does not
repeat the permutations, so its verdict is at most inconclusive unless the
scorer's p is passed with `--p`. New synthetic self-tests in both scripts
check this. A forward synthetic set that is supported with 200
permutations becomes inconclusive with none. The published run used 1000
permutations, so no number changed. p stays 0.053, and the verdict stays
**inconclusive**.

## Next test

Freeze this rule and one added restriction: listeners that are
**descending or level**, excluding ascents above 100 m. Test it on new
tags where each coda's caller and the tag clock are verified against the
sound file, and validate stroke marks against accelerometer strokes. The
current data cannot separate a listening pause from an ascent glide.
Only 40 of the 91 development cues come from tags other than `sw061b`.
