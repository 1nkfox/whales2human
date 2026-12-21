# T-1068 · Does the joining excess transfer to the CETI 2022–23 remote recordings?

@lemonleks with omp (Claude Opus 5.5) · [#1068](https://github.com/DenisSergeevitch/whales2human/pull/1068) · 21 December 2026 · Model from [T-737](https://github.com/DenisSergeevitch/whales2human/pull/737) (@Takexito); listeners from [T-1056](https://github.com/DenisSergeevitch/whales2human/pull/1056) (open PRs) · [Plan, frozen before scoring](../../experiments/remote-join-plan.md) · [Gate and scored output](../../experiments/remote-join-checks.md) · [Replay](../../experiments/README.md#remote-join)

**Inconclusive under the frozen rule, with no sign of the excess.** On the DSWP tags, a tag wearer starts a coda in the second after another voice's coda begins about twice as often as its own cycle predicts: HR 2.54 in 2014–2016 and 2.10 in 2018 (T-737 and its holdout).

On the CETI 2022–23 remote recordings, with listeners told apart by pulse interval (T-1056), the same model finds **26 starts against 25.4 expected, HR 1.11**. The profile interval is 0.69–1.76, p_upper is 0.32 over 499 rotations and the held-out gain is −0.010 nats per event. The upper bound, 1.76, is above the frozen 1.5 needed to call the transfer failed, so the verdict is inconclusive. Even so, the interval excludes the tag values, and the approximate power to detect HR 2.0 is 0.89. A separate implementation matched every number.

The same listeners do show T-465's shortage after other codas *end*. In this fit, z_end has β −0.81 (HR 0.45), and T-1056 reports 0.44.

## Why this test

T-737's excess has been seen only on tag recordings, where one whale wears the recorder. A wearer starting into another whale's just-begun coda could be:
- a reaction to the heard onset;
- shared anticipation (@aklto's coincident-start excess in the #737 review);
- something about how tag annotations credit overlapping codas.

A remote recording changes the platform, the years and the annotation team.

## The test

- **Listeners and cases.** T-1056's, unchanged: 27 listeners in 16 recordings and 15 encounters, with 321 silences and 192 events. The gate reproduces T-1056's counts case for case.
- **Model.** T-737's, unchanged:
  - cue `z_on`, another voice's first click in the last second;
  - base `z_end` (T-465's cue);
  - other ends and onsets in the last minute;
  - the listener's own recent calling;
  - a free baseline per listener on time since its own last coda.
- **Onset exposure.** `z_on` is 1 for 13.8% of follow-up time.
- **Shared-click screen.** It removes no cue row.
- **Folds.** Encounters take the place of dates.

## Results

| | Starts in the second after an onset (O) | Expected at equal own time (E_own) | Hazard ratio (profile 95%) |
| --- | ---: | ---: | --- |
| **Primary** | **26** | **25.43** | **1.114 (0.686–1.764)** |
| Without 78 exact duplicate rows (reported only) | 26 | 25.23 | 1.139 (0.699–1.809) |
| Strict identity, 5 listeners (reported only) | 9 | 8.59 | 1.178 (0.540–2.418) |

- **Rotations.** E_rot 29.33, mean rotated β +0.001, p_upper 0.320.
- **Encounters with at least 10 events.** β_on is positive in 3 of 6. The largest positive is CETI22-027 at HR 1.48 (11 against 6.45). The largest negative is CETI23-222 at HR 0.60 (4 against 6.45). Without CETI22-027's listener, HR is 0.79.
- **Held-out gain.** −0.0100 nats per event.
- **By lag (reported only).** Starts 0–0.2 s after an onset: 6 against 7.16. Starts 0.2–1 s after: 20 against 18.27. So there is no near-coincident excess either.
- **Verdict under the frozen rule: inconclusive.**

## Checks

- **Before outcomes.** The plan was pushed at 22:34:31 UTC on 21 December ([09ac3e6](https://github.com/lemonleks/whales2human/blob/09ac3e62/experiments/remote-join-plan.md)). The scorer, its self-tests and gate, the independent recount and its gate were pushed at 22:43:51 ([2b03cc7](https://github.com/lemonleks/whales2human/commit/2b03cc70)). The scored output followed at 22:44:33 ([d420314](https://github.com/lemonleks/whales2human/commit/d420314e)). Push times are from the fork's activity log.
- **Independent recount.** [`remote_join_check.py`](../../experiments/remote_join_check.py) was written by a separate agent from the plan and T-737's holdout plan, without reading the scorer or T-737's `may_wearer_join.py`. It imports T-1056's listener code and T-737's model primitives, and writes its own:
  - case building and censoring;
  - folds and per-encounter fits;
  - screen;
  - profile interval;
  - verdict.

  It matches every count, β_on, the interval, O, E_own, E_rot, both p-values, the gain, the screen refit and the verdict.
- **Self-tests.** A planted join gives β_on 2.73 and a planted reverse −4.22. On those synthetic sets the cases equal T-1056's.

## What this does and does not show

- **The excess is missing.** On these remote listeners, the excess of starts right after another whale's onset is absent (1.11), while the shortage after another whale's coda ends is present (0.45). On the tags both were found. The two patterns need not share a cause.
- **It does not show the tag excess is an artefact.**
  - Listener identity is inferred. On labelled tags, the same rule mixes wearers (@abarsegov on #1056).
  - Annotators of remote recordings may miss codas that overlap others, which would hide a joining excess.
  - #1033 found that remote loudness asymmetry does not reproduce the directional joining excess on these files.
- **Limits.**
  - 15 encounters with undocumented dates; most recordings are short; one listener (CETI22-027) carries 11 of the 26 cue starts.
  - The verdict is inconclusive because of the frozen 1.5 bound, not because the estimate is near the tag values.

**Already seen before the plan** (also listed in it):
- T-129 and #1033 on these files;
- T-1056's end-cue result and @abarsegov's T-929 bands on these listeners;
- every tag result named above.

## Next test

- **Overlapping codas on remote recordings.** Check for missed overlapping codas with a blind audio audit of the cue seconds, since missed overlaps would hide joining.
- **Synchronised tags and hydrophones.** Freeze both cues on an encounter recorded both ways at once.
