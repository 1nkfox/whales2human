# T-386 · The voice the wearer just answered does not bring a faster reply

[T-386 · #386](https://github.com/DenisSergeevitch/whales2human/pull/386) · parent: the recipient goal in [AGENTS.md](../../AGENTS.md) and [T02 shared rhythm](../current/shared-rhythm.md) · @Takexito · 2026-12-20 · **exploratory, failed**

**The prediction failed, and the pooled association runs the other way.**
A tag wearer has just answered another whale's coda. A new coda by a non-wearer
then arrives. We predicted that the wearer would more often start its own coda
within 3 s when the new coda had the **same voice** as the one it had answered.
The voice was measured from within-click pulse spacing (IPI). On the seven
development dates the wearer started within 3 s after **32 of 91** same-voice
codas and **47 of 93** different-voice codas. The date-stratified risk
difference was **−0.157** (date bootstrap 95% −0.212 to +0.077). Adding the
voice cue to a timing baseline changed the date-mean Brier score by
**−0.0068** (worse). Its coefficient was negative in all six folds.

[Frozen plan](../../experiments/voice-reply-plan.md) · [Scorer](../../experiments/voice_reply.py) · [Independent check](../../experiments/voice_reply_check.py) · [Replay](../../experiments/README.md#voice-and-reply)

## What was tested

- **Sound:** a non-wearer coda recorded on the wearer's own tag. Its median
  IPI is compared with that of the coda the wearer last answered. A difference
  of at most 0.05 ms counts as the same voice, and more than 0.10 ms as a
  different voice. Values in between abstain. These bands come from
  [#77](https://github.com/DenisSergeevitch/whales2human/pull/77) and
  [T-176](../current/alternating-voices.md). Names and local role numbers are
  not used, because [T-158](../current/partner-switch.md) showed that they
  can mislead.
- **Prediction time:** the end of that coda (`TsTo` plus its click gaps).
  Every feature and eligibility check uses only codas that had finished by
  then. The one exception is the "wearer already calling" check, which uses
  codas that had already started.
- **Outcome:** an annotated wearer coda starting within 3 s. A case counts as
  "no annotated wearer start" only if annotation of that recording continued
  past the 3 s horizon. Otherwise its outcome is **unknown**. An unannotated
  interval is never coded as silence.
- **Baseline (rival: exchange timing):**
  - the wearer's time since its last coda;
  - the cue's delay after that coda;
  - finished codas by each side in the last 30 s;
  - the cue's click count.
- **Model:** ridge logistic regression (λ = 1, standardized on training dates)
  fitted leaving one development date out. Every date gets equal weight.

## Result by date (development, known outcomes)

| Date (S01 `Date`) | Tags | REC | Same voice: started / cases | Different voice: started / cases | Unknown (same, diff) | Brier gain | Same-voice coef. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 2 | 4 | 1/4 | 0/5 | 1, 0 | −0.0334 | −0.371 |
| 2014-04-24 | 1 | 1 | 4/6 | 0/0 | 1, 0 | −0.0387 | −0.361 |
| 2014-04-29 | 0 | 0 | 0/0 | 0/0 | 0, 0 | not scored | — |
| 2015-03-02 | 1 | 9 | 20/57 | 36/67 | 1, 0 | +0.0058 | −0.097 |
| 2015-03-19 | 2 | 4 | 2/5 | 7/10 | 0, 1 | +0.0117 | −0.299 |
| 2015-03-26 | 1 | 9 | 4/13 | 4/8 | 1, 0 | +0.0071 | −0.331 |
| 2015-03-31 | 2 | 2 | 1/6 | 0/3 | 0, 0 | +0.0071 | −0.326 |
| **All** | 9 | 29 | **32/91** | **47/93** | 4, 1 | **−0.0068** | 0/6 positive |

The gain was positive on four dates. The model gained there only by learning
the **opposite** sign, that the same voice means fewer starts. The
plan counts that as a failure, not support. Three dates met the minimum of five
cases of each kind: 2015-03-02, 2015-03-19 and 2015-03-26. All three show
fewer starts after the same voice: 35% vs 54%, 40% vs 70% and 31% vs 50%.

| Check | Result |
| --- | --- |
| Within-REC shuffle of voice labels (1000) | null mean −0.0024, 95th percentile +0.0018, p = 0.937 |
| Dominant date 2015-03-02 removed from training and testing, refit | date-mean gain −0.0206, coefficient positive in 1/5 folds |
| Unknown outcomes all coded as starts (sensitivity) | gain −0.0068, MH difference −0.135 |
| Unknown outcomes all coded as no start (sensitivity) | gain −0.0052, MH difference −0.160 |
| All 32 completions of the five unknown outcomes, by cell (@vezmenov's enumeration from the published counts) | MH difference −0.1670 to −0.1282; descriptive only, does not bound refitted Brier gains |
| Spent later dates, model trained on development (secondary) | 26 cases on 5 dates; only 2015-04-01 has both voices (1/1 vs 1/1) |
| Synthetic same-voice-lowers-replies data | classified `fails`, never `supported` (self-test) |
| Exact float band edges (`--strict`, tolerance 0) | 10 labels change; 182 known cases, gain −0.0056, MH difference −0.136, shuffle p = 0.90; only 2 dates keep ≥ 5 of each kind → **evidence gap** |

**The verdict depends on the band edges.** IPIs lie on a grid of about
0.0083 ms. Some differences are therefore exactly 0.05 or 0.10 ms. The
scorer and checker compare with a 1e-9 tolerance so that those
differences fall where the plan's "≤ 0.05" puts them. Comparing raw floats
moves 10 cases. 2015-03-19 then has only four same-voice cases, and the
frozen rule returns an evidence gap instead of a failure. The direction
remains opposite to the prediction under both readings. Neither reading
supports the prediction.

## Counterexamples and ambiguous cases

- **Same voice followed by a start.** On sw078a, 19 March 2015, rows 1301
  and 1305 had IPIs of 2.950 and 2.908 ms. The answered voice had 2.950 ms,
  and the wearer started within 3 s both times. Row numbers count the header
  as row 1.
- **Same voice with no start.** On sw090a, 31 March 2015, rows 1961–1971 came
  from one voice near 3.24–3.31 ms. The wearer had answered that voice and
  did not start within 3 s after any of the five.
- **Unstable wearer IPI.** On sw106b the wearer's own codas measured
  1.933 ms in one case and 4.042 ms in others. Either the focal labels or
  the IPI measurements are unreliable on that tag. We abstain on 190
  development cues whose voice lay within 0.10 ms of the wearer's. Wearer
  labels were not checked further.

## Does the reversal mean something?

The plan did not predict the reversal, so it should not be treated as a
finding. It is consistent with turn-taking: a whale that has just been
answered might keep its turn. A descriptive check gives no support for
this. The first later coda was another non-wearer start within 3 s after
26/91 same-voice cues and 34/93 different-voice cues. The difference is
also concentrated on one date, which supplies 124 of the 184 cases.
Its confidence interval includes zero when dates are resampled.

## Exclusions (reconciled)

Development, 1,876 candidate non-wearer codas:

| Excluded or retained | Codas |
| --- | ---: |
| No recent wearer coda (none within 30 s) | 863 |
| Cue overlaps the wearer's last coda | 267 |
| Wearer already calling | 220 |
| No answered voice | 67 |
| No IPI | 1 |
| Voice within 0.10 ms of the wearer | 190 |
| Ambiguous voice | 41 |
| Cross-view duplicate in history | 37 |
| Cross-view duplicate in target | 1 |
| **Retained** (184 known + 5 unknown) | **189** |
| **Total** (1,687 excluded + 189 retained) | **1,876** |

The later dates had 634 candidates. Of these, 157 came from sw133b, which has
no focal label, 448 were excluded for other reasons and 29 were retained (26
known and 3 unknown).

**Cross-view duplicates.** On each date we compared every wearer coda with
every coda on the other tags. An equal click count with every gap within
2 ms flagged both rows: 457 rows in total, 281 of them wearer rows. Blocking
every case whose history or 3 s target touched a flagged row removed
**38 development cases** (37 history, 1 target) and **21 later cases**
(20 and 1).

## Independent check

A second script, [voice_reply_check.py](../../experiments/voice_reply_check.py),
was written from the frozen plan without reading the scorer. It uses only
the standard library, with its own CSV parsing, Newton solver and Gaussian
elimination. The model is the same: features, standardization, λ = 1 on
the summed log-loss and an unpenalized intercept. Its dispositions of all
2,510 candidate codas match the scorer's exactly. Every gain, Brier score,
coefficient, bound and dominant-date value agrees to all nine printed decimals,
so the remaining difference is below 1e-9. The checker does not repeat the
shuffle or bootstrap. This is a calculation check on the same data. It is not
a replication.

## Limits

- All recordings were analysed before, so this is exploratory. It is not a
  replication.
- IPI is an imperfect voice marker. [T-176](../current/alternating-voices.md)
  found repeated roles with widely different IPIs in 36 of 75 sequences.
  Misassigned voices would weaken a real effect toward zero. They would not
  by themselves create a consistent reversal.
- A tag records what reached it. It does not show that the wearer heard or
  attended to the cue.
- One date dominates. The other six supply 60 known cases.

## Next test

Use paired tags on new dates, where each caller is the wearer of another tag
and its identity does not depend on IPI. Freeze the opposite direction
(same voice, fewer immediate starts) and test it there.
