# T-865 · Does the wearer start into an onset it heard, or one it has not heard yet?

**Question.** [#737](https://github.com/DenisSergeevitch/whales2human/pull/737) reports that a tagged
sperm whale (the *wearer*) starts a coda about 2.5× as often in the second after another
whale's coda begins as at other moments with the same time since its own last coda. Is that
information carried by the sound the wearer heard? Or do wearer starts and other whales'
onsets simply bunch together in time?

**Test.** The tag sits on the wearer, so an onset reaches the wearer when it reaches the tag.
An onset that arrives in the second **after** the wearer starts cannot have been heard when
it started. We put this *lead placebo* in the same model as the #737 cue (an onset in the
second **before**) and compared them on the same 959 wearer starts.
[Plan](../../experiments/lead-placebo-plan.md), frozen in
[`f36bff67`](https://github.com/DenisSergeevitch/whales2human/pull/865/commits/f36bff674bb058d9aaa15bf5b69de2cc91102842) before
any lead count was computed. Owner @YevgeniyMovsesov,
[PR #865](https://github.com/DenisSergeevitch/whales2human/pull/865).

## Result

**Frozen verdict: directional.** The heard onset beats the placebo. The verdict has two
qualifications.

| Onset window | Wearer starts O | Expected at equal own time E_own | O/E_own | Hazard ratio (one model) |
| --- | ---: | ---: | ---: | ---: |
| Heard: (t − 1, t] | 262 | 135.90 | 1.93 | 2.99 |
| Not yet heard: (t, t + 1] | 272 | 201.12 | 1.35 | 1.91 |

HR_lag / HR_lead = **1.57**, date jackknife 95% interval **1.12–2.19**. Lag favoured on
**10 of 12** scored dates. The counterexamples are 24 April 2014 (0 of 23 starts after a heard
onset, 5 after an unheard one) and 31 March 2015 (1.32 vs 1.75).

**First qualification: most of the association does not need hearing.** An onset the wearer
could not have heard still carries a hazard ratio of 1.91. That is about 59% of the cue's log
hazard ratio.

**Second qualification: within half a second the two directions are equal.** Post hoc
(D1, chosen after seeing the profile): with windows of 0.5 s on each side, HR_lag 2.62 against
HR_lead 2.52, ratio **1.04 (0.80–1.34)**. The whole asymmetry comes from 0.5–1 s *after* the
wearer starts, where other onsets are scarce.

| Onset relative to the wearer's start t | O / E_own | O/E_own |
| --- | ---: | ---: |
| 1.0–0.5 s before | 106 / 56.36 | 1.88 |
| 0.5–0.2 s before | 81 / 44.66 | 1.81 |
| 0.2–0 s before | 82 / 38.47 | 2.13 |
| 0–0.2 s after | 82 / 40.12 | 2.04 |
| 0.2–0.5 s after | 117 / 66.05 | 1.77 |
| 0.5–1.0 s after | 78 / 100.21 | **0.78** |

**The shortage is not the wearer drowning out the others.** We expected that other onsets
are missed, or avoided, while the wearer's own new coda is still running (masking). Post hoc
(D2) says no. After codas that ended within 0.5 s the shortage is deeper (10 / 14.27 = 0.70,
162 starts). After codas still running past 1 s there is none (57 / 54.01 = 1.06, 511 starts).
Our masking explanation failed. We leave the shortage unexplained. One candidate, untested:
another whale that has just started (the 0–0.5 s excess) does not start again straight away.

## Earlier work on the same question

[#740](https://github.com/DenisSergeevitch/whales2human/pull/740) (@weals-theater, open)
already compared other-voice starts 0.2–1 s before and after wearer starts on these
intervals, using held-out log gain. The earlier window led on 11 of 12 dates. The lead
reversed on 812 starts when comparison moments near other wearer starts were isolated. We
missed #740 when planning ([correction](../../experiments/lead-placebo-plan.md#correction-prior-work-missed-added-after-scoring)).
Our 0.2–1 s hazard ratio (1.73, below) agrees with its first result. This page adds the
joint ±1 s model, the ±0.5 s symmetry and the wearer-coda-length check.

## Sensitivity

| Change | HR_lag / HR_lead (95%) |
| --- | ---: |
| Primary | 1.57 (1.12–2.19) |
| Both windows 0.2–1 s from t | 1.73 (1.18–2.54) |
| Shared-click screen (#737) | 1.38 (1.04–1.85) |
| Without the dominant tag sw061b (378 of 959 starts) | 1.38 (**0.94**–2.01) |
| D1, both windows within 0.5 s (post hoc) | 1.04 (0.80–1.34) |

## What this means for #737

The #737 association is real on these tags and our independent code reproduces every count.
Its size mostly reflects bunching: wearer starts and other onsets fall within about half a
second of each other, whichever comes first. A sound-specific reading can rest only on the
remaining asymmetry. A heard onset 0.5–1 s earlier predicts a start (1.88×). The mirror
window after the start shows a shortage (0.78×) that we cannot explain. That margin loses its
interval without sw061b. "The wearer starts into other codas 2.5× as often" should not be read
as "the onset tells the wearer when to call".

## Limits

- **Exploratory, reused recordings.** S19A 2014–2016 DSWP tags, the same as #737 and many
  earlier tests. No independent encounter. D1 and D2 were chosen after seeing the profile.
- Other voices are annotated rows on the wearer's tag, not identified whales. Annotation
  completeness near wearer codas is still unchecked against audio.
- An onset's arrival on the tag is arrival at the wearer. The other whale may still have
  given earlier cues (echolocation clicks, movement) that the annotation does not contain.
- The unit is a wearer silence interval. sw061b on 2 March 2015 supplies 39% of starts.

## Next decisive test

Freeze this model, including the ±0.5 s and 0.5–1 s windows, and score it once on the
May 2018 S04 tags used in the #737 holdout. Check non-wearer onsets in the 0.5–1 s windows
from audio. If the late asymmetry survives there and on audio-checked onsets, the heard cue
holds beyond bunching. If not, the #737 effect is co-timing only.

## Reproduce

[Commands and expected output](../../experiments/README.md#t-865-lead-placebo-for-wearer-joining) ·
[Sources](../../SOURCES.md#s19a-retagged-deployment) · [Log](../../LOG.md) ·
[Rules](../../AGENTS.md)
