# T-PRNUM · Does another whale's coda delay the listener's next tail stroke?

**Inconclusive.** When another whale's coda ended at the tag of a whale
swimming steadily at depth, the listener's next tail stroke was late by
more than half a cycle in **14 of 91** cases. At comparable moments with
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
[#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · @OWNER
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
not part of the verdict): mean gain +0.000484, positive on 1 of 6 dates,
risk difference +0.011. The only positive date is 2016-04-24 (`sw115b`):
3/7 cues delayed against 15/128 controls. Its tag has only 128 eligible
control moments. The other five later dates had 0 delays in 24 cues.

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
  click. That second check ends before the coda begins. Delays occurred at
  8 cues only, before the coda only at 3, both at 0. This is consistent
  with a coda-locked effect. It is too small to separate one from an
  ascent that began between the two moments.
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
`sw133b`, which has no `Focal` value) = **122 retained** + 157 no wearer
label + 87 no sensor file (`sw103a`) + 12 cue end unknown (more than 40
clicks) + 2 sensor gap + 1,090 shallow + 165 no rhythm + 477 irregular
rhythm + 50 weak rhythm + 20 rhythm already interrupted + 59 wearer
calling + 13 another coda's end unknown + 88 duplicate in history + 10
duplicate in target + 158 spacing (another retained cue within 10 s).
Control candidates: 67,837 grid moments = **20,012 retained** + 75 sensor
gap + 28,867 shallow + 2,027 no rhythm + 15,177 irregular + 920 weak + 389
already interrupted + 28 wearer calling + 299 coda nearby + 1 coda end
unknown + 24 duplicate in history + 18 duplicate in target.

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
- **Independence.** Cues within one episode share a dive and a social
  context. The date bootstrap and leave-one-date-out scoring treat dates
  as units, but 6 of 6 scored development dates are few.

## Independent check

[`stroke_pause_check.py`](../../experiments/stroke_pause_check.py) was
written from the plan without importing the scorer. It has its own CSV
reader, its own direct-form filter loop with the same Butterworth
coefficients, its own crossing search and medians, and a plain-Python
Newton solver for the same penalized logistic loss. It rebuilt all
20,134 cases with identical labels. Features agree to 5e-10. Every fold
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

## Next test

Freeze this rule and one added restriction: listeners that are
**descending or level**, excluding ascents above 100 m. Test it on new
tags where each coda's caller and the tag clock are verified against the
sound file, and validate stroke marks against accelerometer strokes. The
current data cannot separate a listening pause from an ascent glide.
Only 40 of the 91 development cues come from tags other than `sw061b`.
