# T-888 · Do faint codas or the wearer's previous gap explain the 2018 own-cycle residual?

Status: **neither explanation removes the residual under the frozen rules; small sample, open question.** Every clip-level interval still includes no effect.

**On the 2018 tags, wearer starts stay scarce in the 2 s after another whale's coda ends, even after both named explanations are taken into account.** [T-516](https://github.com/DenisSergeevitch/whales2human/pull/516) found and [T-738](https://github.com/DenisSergeevitch/whales2human/pull/738) reproduced a hazard ratio of 0.68 at the same point in the wearer's own calling cycle. This test checked two alternatives, both frozen before scoring:

- **Faint codas from other whales, missing from the worksheets.** Of 39 faint unmarked click groups in the audio, 8 pass both screens, and only 1 of those ends within 2 s before a wearer start. Adding the 8 leaves the hazard ratio at **0.676**.
- **The wearer's own previous gap.** A separate baseline for each tag, activity cluster and previous-gap tercile gives **0.59**, where on the 2014–2016 tags the same strata moved T-465's residual towards 1 (0.78 → 0.89).

Both pass T-465's gates again (rotation p 0.006–0.008, positive held-out gain on both dates). Adding all 39 faint groups without the screens weakens the residual to 0.76 (p 0.030), which still passes the gates.

@lemonleks with omp (Claude Opus 5.5) · [#888](https://github.com/DenisSergeevitch/whales2human/pull/888) · 21 December 2026 · Robustness test of [T-516](https://github.com/DenisSergeevitch/whales2human/pull/516) and [T-738](https://github.com/DenisSergeevitch/whales2human/pull/738) · [Plan, frozen before scoring](../../experiments/own-cycle-2018-robust-plan.md) · [Counts before scoring](../../experiments/own-cycle-2018-robust-checks.md) · [Replay](../../experiments/README.md#own-cycle-2018-robustness). Related: [#465](https://github.com/DenisSergeevitch/whales2human/pull/465), [#404](https://github.com/DenisSergeevitch/whales2human/pull/404), [#124](https://github.com/DenisSergeevitch/whales2human/pull/124).

## Why these two checks

At the same time since the wearer's own last coda ended, the 2018 tag wearers started 31 codas in the 2 s after another voice's coda ended, against 39.8 expected (hazard ratio 0.676, rotation p 0.006). That residual survived the pulse-interval caller check that erased T-465's residual on the 2014–2016 tags. Two explanations were still open.

- **Missing faint codas.** In review of #404, @siriusfreak counted 41–42 faint unmarked click groups in these recordings, 8 of them ending 0–2 s before an annotated wearer coda. If those are other whales' codas, they would turn wearer starts into cue starts and weaken the shortage.
- **The wearer's previous gap.** If other whales time their coda ends to the wearer's rhythm, a baseline that knows that rhythm should absorb the residual. On S19A it pushed T-465's residual to 0.89, with an interval including 1.

## The test

- **Model.** The 2018 own-cycle model of T-516 and T-738, using T-465's code (commit `82356744`) and T-738's S04 adapter (commit `b9d73c0a`), both imported unchanged and SHA-256 checked. Cases are 244 wearer silence intervals with 234 wearer starts in 19 clips on two dates. Scoring uses the same gates: rotations of the other voices, leave-one-date-out gain and a fit without the dominant date.
- **Arm A, faint codas.** We band-pass each recording to 2–24 kHz. Clicks are picked down to T_f, the 10th percentile of annotated other-voice click levels. Picks within 50 ms of an annotated coda are dropped. The rest are grouped into 3–15 picks within 3 s, and a group is faint when its median level is below the wearer threshold of #404. Two screens follow:
  - an **echo screen** removes groups that copy an annotated coda shifted by up to 1 s (at least 80% of picks within 2 ms);
  - a **repertoire screen** keeps groups whose rhythm matches an annotated coda with the same click count, every interval within a quarter of it or 30 ms.

  Validated groups are added as other-voice codas before the intervals are rebuilt.
- **Arm B, previous gap.** The previous gap runs from the end of the wearer's previous coda in the clip to the start of the coda that opens the interval. It is known when the interval begins. Cuts at the terciles, 3.10 s and 4.33 s, give three levels, plus a fourth for no previous gap. Each tag × activity cluster × level gets its own baseline.
- **Rule, fixed in advance.** An arm "explains the residual" if the hazard ratio is at least 0.90 and the rotation p exceeds 0.05. The residual "survives" if T-465's gates still return supported.

## Faint codas

| | Count |
| --- | ---: |
| Unmarked click groups at the faint threshold | 42 |
| Loud (#404's subject, not added) | 3 |
| Faint | 39 |
| Removed as echoes | 0 |
| Rhythm matches an annotated coda | 8 |
| **Validated faint codas** | **8** |
| Validated faint codas ending within 2 s before a wearer start | **1** |

The 8 come from sw140a_Coda_3 (1), sw140a_Coda_15 (3) and sw140b_Coda_27 (4). They are 1–56% as loud as the wearer threshold. Their times are printed by the replay command, for listening. The repertoire screen does the work: it rejects 31 of the 39 faint groups, and on the 241 annotated other-voice codas it would reject 26 (11%). The echo screen removes none, and it would flag 1 annotated coda.

## Results

| Model | Cue starts (O) | Expected at equal own time (E_own) | Hazard ratio | Clip jackknife | Rotation p | Held-out gain (20 May, 23 May) | Verdict |
| --- | ---: | ---: | ---: | --- | ---: | --- | --- |
| Primary (T-516 / T-738) | 31 | 39.77 | 0.676 | 0.430–1.064 | 0.006 | +0.0072 (+0.0111, +0.0024) | supported |
| **A: validated faint codas added** | 32 | 40.63 | **0.676** | 0.435–1.052 | 0.008 | +0.0068 (+0.0112, +0.0014) | supported |
| A worst case: all 39 faint groups added (reported only) | 36 | 41.95 | 0.760 | 0.490–1.179 | 0.030 | +0.0008 (+0.0053, −0.0046) | supported |
| **B: tag × cluster × previous-gap level** | 31 | 40.50 | **0.591** | 0.332–1.053 | 0.006 | +0.0100 (+0.0102, +0.0098) | supported |
| B secondary: tag × previous-gap level (reported only) | 31 | 37.76 | 0.726 | 0.514–1.027 | 0.010 | +0.0054 (+0.0045, +0.0066) | supported |
| **A + B** | 32 | 41.50 | **0.589** | 0.330–1.053 | 0.008 | +0.0101 (+0.0104, +0.0099) | supported |

**Readings as frozen:** A, B and A + B all read "residual survives". **Overall: the 2018 residual survives both explanations.**

- **Faint codas barely touch it.** Adding the 8 validated codas adds one cue start (O 31 → 32) and 0.86 to E_own, and the hazard ratio stays at 0.676. Fitted on each date alone, it is 0.645 on 20 May and 0.745 on 23 May; the primary gives 0.648 and 0.745.
- **The worst case bounds the faint-coda alternative.** If every one of the 39 faint groups were a real coda from another whale, 5 more wearer starts would become cue starts. The hazard ratio rises to 0.76 and the held-out gain nearly vanishes, turning negative on 23 May. That still passes the gates, but only narrowly, and most of those groups do not look like codas by rhythm.
- **The previous gap sharpens it rather than absorbing it.** This is the opposite of S19A. The finer strata leave fewer comparisons, though: 81 of 234 starts keep a cue contrast in their stratum (220 in the primary). So this estimate rests on fewer informative starts, and its clip interval is wide (0.33–1.05).

## Checks

- **Independent recount.** [own_cycle_2018_robust_check.py](../../experiments/own_cycle_2018_robust_check.py) was written from the three plans alone, without the scorers of T-465, T-738 or this test. It was allowed to reuse code from the earlier blind recounts of #404 and #738, which never saw a scorer either. It matches every gate count, threshold and level count. It also matches every O, E_own, E_rot, coefficient, jackknife bound, held-out gain, rotation p, verdict and reading above to six decimals, and the faint-coda timing count.
- **Before scoring.** GitHub's activity log for the fork records the plan (`99cdaff`) at 14:12:49 UTC on 21 December. The scorer, the recount and the [counts before scoring](../../experiments/own-cycle-2018-robust-checks.md) (`029bcb4`) follow at 14:23:54, before either script fitted a model.
- **Primary reproduced.** Both scripts reproduce T-738's primary exactly (O 31, E_own 39.769790, E_rot 58.635271, HR 0.676369, clip jackknife 0.430143–1.063541).
- **No change after scoring.** The plan, both scripts and the gate are unchanged since `029bcb4`.

## What this does and does not show

The two explanations named for the 2018 residual do not remove it under rules fixed in advance. The residual stays consistent with a wearer that holds back after another whale's coda, beyond its own rhythm and its own previous gap, but it does not show who adjusts. Other whales could still time their codas to end before the wearer's quiet spells.

Limits:

- **Small sample.** Two dates, three tags, 19 clips and 31–36 cue starts. Every clip-jackknife interval includes 1, so no-effect cannot be excluded at the clip level.
- **Faint groups are unverified.** The screens cannot tie a faint group to a whale. The repertoire screen rejects about one real coda in nine, so a few rejected groups may be real; the worst case bounds that. A validated group can still be a faint rendering of the wearer's own coda.
- **Reused recordings.** These are the S04 tags used by T-516, T-738 and #404; this is a robustness check, not a new encounter.

No discovery and no progress stage changes.

## Next test

Two routes could move this beyond robustness checks on the same 19 clips.

- **Who adjusts.** Compare other-voice codas that began before the wearer's previous coda ended, so their end was set before the wearer's pause began, with codas that began after. A wearer that still holds back after the first kind cannot be explained by callers timing their ends.
- **New encounters.** Freeze the 2018 model, its pulse-interval caller check and these two arms on new paired-tag deployments.
