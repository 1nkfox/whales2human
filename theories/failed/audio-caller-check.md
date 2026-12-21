# T-1059 · Does the 2018 own-cycle shortage survive a caller check with pulse intervals measured from the audio?

@lemonleks with omp (Claude Opus 5.5) · [#1059](https://github.com/DenisSergeevitch/whales2human/pull/1059) · 21 December 2026 · Tests the caller check of [T-738](https://github.com/DenisSergeevitch/whales2human/pull/738) and [T-516](https://github.com/DenisSergeevitch/whales2human/pull/516), with the estimator of [T-1056](https://github.com/DenisSergeevitch/whales2human/pull/1056) (open PRs) · [Plan, frozen before scoring](../../experiments/audio-caller-check-plan.md) · [Gate and scored output](../../experiments/audio-caller-check-checks.md) · [Replay](../../experiments/README.md#audio-caller-check)

**No. With pulse intervals measured from the audio, the caller check erases the 2018 residual (exploratory).** On the 2018 tags, the wearer's shortage of starts in the 2 s after another whale's coda survived T-465's caller check when that check used the worksheets' `IPI [ms]` column: HR 0.644 (clip jackknife 0.510–0.814, T-738). The check removes other-voice codas within 0.10 ms of the wearer's pulse interval, which may be the wearer's own codas mislabelled. With intervals measured from the audio, it removes 125 of 241 other codas instead of 99. The residual then disappears: **23 starts against 22.5 expected, HR 0.94 (0.64–1.38)**. That matches what the same check did on the 2014–2016 tags (T-465). A separate implementation matched every number.

The data were analysed before; only the caller check's instrument is new. Removing codas near the wearer's interval also removes any partner with a similar interval. Here the two 20 May wearers differ by about 0.1 ms, so "erased" cannot tell mislabelled wearer codas from a close partner's real codas.

## Why this test

A wearer coda mislabelled as another whale's makes a false shortage on its own: the wearer cannot start again right after its own coda. T-465's caller check guards against this by dropping other-voice codas whose pulse interval (IPI) lies within 0.10 ms of the wearer's.

- On the 2014–2016 S19A tags, the check erased the residual.
- On the 2018 S04 tags, it did not (T-516 0.551; T-738 0.644).

Both checks read the IPI from the worksheets. On the 2018 clips, T-1056's estimator measures the IPI from the audio with a split-half precision of 0.004 ms. It agrees with the worksheet column within 0.10 ms for only 52% of other-voice codas. If the worksheet IPIs are noisy, the 2018 check may have missed many wearer-like codas.

## The test

- **Cohort.** T-738's: 19 sample clips from 20 and 23 May 2018, 244 wearer silences and 234 starts. T-738's model, cue, clip jackknife and verdict code are imported unchanged.
- **Audio IPI.**
  - T-1056's estimator, unchanged, on each worksheet row's click times.
  - 426 of 515 rows have a reliable value (at least 4 clicks and click agreement of at least 0.6).
  - The wearer's signature for each coda is the median audio IPI of the wearer's reliable codas in the tag's other clips.
- **Caller check.** A complete other-voice coda is IPI-near if its audio IPI is reliable and within 0.10 ms of the signature. The cue then uses only the other codas that are not near; the rest of the model is unchanged.
- **Reading, fixed in advance.**
  - **Erased** if HR ≥ 0.90.
  - **Survives** if the clip-jackknife upper bound < 1.
  - **Weakened** otherwise.
  - Both implementations check "erased" first, because the plan's ranges overlap between 0.90 and 1.

## Results

| Caller check | IPI-near other codas removed | Starts in the window (O) | Expected at equal own time (E_own) | Hazard ratio (clip jackknife) | Reading |
| --- | ---: | ---: | ---: | --- | --- |
| Worksheet IPI, 0.10 ms (T-738, reproduced) | 99 of 241 | 20 | 27.50 | 0.644 (0.510–0.814) | survives |
| **Audio IPI, 0.10 ms (primary)** | **125 of 241** | **23** | **22.48** | **0.937 (0.635–1.381)** | **erased** |
| Audio IPI, 0.05 ms (reported only) | 79 | 25 | 29.84 | 0.734 (0.506–1.066) | weakened |
| Audio IPI, 0.15 ms (reported only) | 134 | 23 | 21.63 | 0.976 (0.641–1.486) | erased |
| Audio 0.10 ms plus codas with no reliable IPI (reported only) | 196 | 8 | 9.57 | 0.810 (0.492–1.336) | weakened |

The hazard ratios come from the full model, so they are not O / E_own.

- **The sets overlap only partly.** Audio and worksheet flag 125 and 99 codas, with 82 in both:

  | Tag | By audio | By worksheet |
  | --- | ---: | ---: |
  | sw140a | 37 | 31 |
  | sw140b | 61 | 40 |
  | sw143a | 27 | 28 |

- **How tight the wearer's own codas are.** 12 of 256 reliable wearer codas lie more than 0.10 ms from their own signature, so the band catches about 95% of true wearer codas.
- **Rotations (reported only).** Only the remaining other ends are rotated. The primary β is −0.065 against a median rotated β of +0.144 (p_lower 0.168).

## Checks

- **Before outcomes.** The plan was pushed at 21:36:55 UTC on 21 December ([d8b6abd](https://github.com/lemonleks/whales2human/blob/d8b6abd5/experiments/audio-caller-check-plan.md)). The scorer, its self-tests and gate, the independent recount and its gate were pushed at 21:47:54 ([5202331](https://github.com/lemonleks/whales2human/commit/52023313)). The scored output followed at 21:48:58 ([4352bfa](https://github.com/lemonleks/whales2human/commit/4352bfa8)). Push times are from the fork's activity log.
- **Built-in check.** The scorer reproduces T-738's worksheet caller check exactly (O 20, E_own 27.50, HR 0.644) and stops if it does not.
- **Independent recount.** [`audio_caller_check_check.py`](../../experiments/audio_caller_check_check.py) was written by a separate agent from the plan, T-738's plan and T-738's page, without reading the scorer. It uses T-738's cohort code and T-1056's estimator, but writes its own signature, IPI-near and variant code. It matches every count and every hazard ratio and interval above, the rotation p_lower and all readings.

## What this does and does not show

- **It shows:** on the 2018 tags, the residual that survived the worksheet-IPI caller check does not survive the same check with precise, audio-measured intervals. Both tag collections now behave the same under this check.
- **It does not show that the residual was mislabelled wearer codas.** The band also removes a partner with a similar interval. On 20 May the two tagged wearers differ by about 0.1 ms in audio IPI (sw140a near 3.24 ms, sw140b near 3.35 ms in the gate), so each may lose part of the other's codas. With a 0.05 ms band the residual is weakened (0.73, 0.51–1.07), not erased.
- **It does not change [T-1056](https://github.com/DenisSergeevitch/whales2human/pull/1056).** On the remote recordings, cue codas must lie at least 0.10 ms from the listener by construction, and the shortage was supported there, but fragile.
- **Limits.**
  - Same 19 clips as before; the estimator was validated only by split-half precision.
  - On a tag, the wearer's own clicks are recorded through its body.

**Already seen before the plan:**
- T-738's and T-516's caller checks (0.644 and 0.551), and 99 of 241 near by worksheet;
- T-465's statement that the check erased the S19A residual;
- #888, #997 and #404 on these clips;
- T-1056's estimator agreement on these clips.

## Next test

Separate the two readings of "erased" on paired tags. Take the partner's codas from the partner's own tag, so they never need an IPI band, and remove only codas that match neither tag's wearer. The 20 May pair shares only two clip pairs ([#404](https://github.com/DenisSergeevitch/whales2human/pull/404)), so this needs new synchronised tags.
