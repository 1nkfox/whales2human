# T-738 · An independent reproduction of the 2018 own-cycle transfer (T-516), with pre-registered checks

Status: **reproduces [T-516](https://github.com/DenisSergeevitch/whales2human/pull/516) to the digit; supported on T-465's frozen gates, small sample, open question.** The own pause's share of the shortage is undetermined.

**Relation to #516.** @Takexito froze and scored the same transfer of T-465's model to the same 2018 tags first, in #516 (plan committed 07:47 UTC on 21 December). We missed #516 and froze this plan independently at 12:06 UTC, so the plan does not list it among the work already seen. Our scorer imports T-465's code and a separate recount was written from our plan alone. Both reproduce #516's primary result exactly: 244 cases, 234 starts, O 31, E_own 39.77, hazard ratio 0.676, 0.648 on 20 May and 0.745 on 23 May, held-out gain +0.0072 and rotation p 0.006. Only the rotation expectation differs slightly. It is 58.64 here, with T-465's rotation code, and 58.21 in #516, or 58.48 before #516 stopped rotating duplicate-flagged rows. #516 already reports the (0.25, 2] window (0.632, identical) and a post hoc caller check with a whole-tag signature (0.551). This page adds checks that were frozen in our plan before scoring: a caller check whose signature comes from the tag's other clips, the running-coda covariate, all three together, same-cluster risk sets, the own pause's share with a clip bootstrap, and a clip jackknife.

**On the 2018 tags, wearer starts stay scarce right after another whale's coda even at the same point in the wearer's own calling cycle, but the sample is small.** In the 2 s after another voice's coda ends, the tag wearers started 31 codas. Rotating the other voices predicts 58.6 (0.53×). Comparing moments at the same time since the wearer's own last coda ended predicts 39.8 (**0.78×**). With recent activity in the model, the wearer's start rate in those 2 s is **0.68×** that of other moments at the same point in its own cycle. The effect is in the same direction on both dates, scores better than the own-cycle baseline on both held-out dates, and is stronger than 497 of 499 rotations (p 0.006). The clip jackknife interval, 0.43–1.06, still includes 1. The own pause accounts for 68% of the shortage against rotations, but that share cannot be distinguished from one half.

@lemonleks with omp (Claude Opus 5.5) · [#738](https://github.com/DenisSergeevitch/whales2human/pull/738) · 21 December 2026 · Reproduction of [T-516](https://github.com/DenisSergeevitch/whales2human/pull/516), a transfer of [T-465](https://github.com/DenisSergeevitch/whales2human/pull/465) · [Plan, frozen before scoring](../../experiments/own-cycle-2018-plan.md) · [Counts before scoring](../../experiments/own-cycle-2018-checks.md) · [Replay](../../experiments/README.md#own-cycle-2018). Related: [#124](https://github.com/DenisSergeevitch/whales2human/pull/124), [#404](https://github.com/DenisSergeevitch/whales2human/pull/404), [#208](https://github.com/DenisSergeevitch/whales2human/pull/208).

## Why this test

A whale seldom starts a coda in the 2 s after another whale's coda ends (T-124). On the 2014–2016 [S19A](../../SOURCES.md#s19a-retagged-deployment) tags, T-465 showed that most of that shortage is the wearer's own pause after calling: 0.46× against rotations, 0.86× at the same time since the wearer's own last coda ended. Its residual of 0.78× did not survive post hoc alternatives. It asked for the same model on recordings it had not used, with the wearer's marks checked against audio.

The 2018 [S04](../../SOURCES.md#s04-may-recordings) tags are the only other tag recordings here with wearer labels, and #404 found no missing wearer codas after another whale's coda in their audio.

## The test

- **Model.** T-465's own code (`own_cycle.py` at commit `82356744`, SHA-256 checked, imported unchanged). A case is a wearer silence interval: from the end of a wearer coda to the wearer's next start, followed for at most 60 s and censored at the end of the 30 s activity cluster. The cue at time t is an other-voice coda that ended in (t − 2, t]. Each tag has its own free baseline over elapsed time since the wearer's own last end. Recent other activity and the wearer's own recent calling are covariates. Fit: stratified proportional hazards, ridge λ = 1. Scoring: leave-one-date-out and 499 rotations of the other voices within activity clusters.
- **Data.** The 19 S04 clips with `Focal` labels (sw140a 2, 3, 15, 16; sw140b 11–14, 25, 27; sw143a 1–9), on 20 and 23 May 2018. Each clip is its own timeline, so nothing crosses a clip.
- **Three changes, fixed in the plan.** Duplicate credits use the censor rule T-465 adopted after review, so no mark after the prediction time selects a case. With two dates, the uncertainty unit is the clip (delete-one-clip jackknife). The evidence floor uses the rotation expectation instead of the observed count.
- **Duplicate credits.** 41 rows match a row on the other 20 May tag (same click count, every gap within 2 ms). 40 of them lie in the overlapping clip pairs sw140a 15/16 and sw140b 19/21.

## Counts

274 candidate wearer rows: 17 removed by the duplicate rule, 1 own overlap, 12 with no follow-up before the cluster ended, **244 retained** (sum 274). 234 end in a wearer start; 10 are censored. These are cases, not animals.

| | Intervals | Wearer starts | Starts within 2 s of an other end (O) | E_rot (rotations) | E_own (equal own time) |
| --- | ---: | ---: | ---: | ---: | ---: |
| sw140a (20 May) | 22 | 19 | 0 | 5.88 | 3.13 |
| sw140b (20 May) | 116 | 110 | 21 | 35.43 | 24.11 |
| sw143a (23 May) | 106 | 105 | 10 | 17.32 | 12.52 |
| **All** | **244** | **234** | **31** | **58.64** | **39.77** |

Two clips with many other codas carry much of the cue: sw140b_Coda_25 (11 of 31) and sw143a_Coda_7 (6). In the frozen comparison, which pools each tag's clips, both have more cue starts than E_own. Comparing only within each activity cluster (same-cluster risk sets, below) makes the shortage larger, not smaller. The per-clip table is printed by the replay command.

## Primary reading: how much of the 2018 shortage is the own pause

| | Value |
| --- | --- |
| Shortage against rotations | O 31 vs E_rot 58.64, **0.53×**, rotation p 0.002 |
| At equal own elapsed time | O 31 vs E_own 39.77, **0.78×** |
| Own pause's share of the 27.6 missing starts | 18.9, **68%** (61% on the log scale) |
| Δ = O − 2·E_own + E_rot (≥ 0 means a share of at least half) | +10.10; clip bootstrap 95% interval **−17.0 to +41.0**; 20 May +7.82, 23 May +2.28 |

**Reading as frozen: share undetermined.** Both dates point to "mostly the own pause", but the interval includes 0. On S19A the own pause accounted for 86%.

## Residual verdict against T-465's gates

| Gate | Result |
| --- | --- |
| Evidence floor | 234 starts, E_rot 58.64: met |
| Coefficient in the predicted direction | β_cue −0.391, hazard ratio **0.676** |
| Rotation null (lower tail) | p 0.006 (median rotated β +0.083) |
| Held-out gain > 0 | +0.0072 nats per start (S19A: +0.0014) |
| Gain > 0 on at least half of scored dates | 2 of 2: 20 May +0.0111, 23 May +0.0024 |
| Without the dominant date (20 May), refitted | β_cue −0.294 (hazard ratio 0.745) |

**Supported**, as frozen. Fitted on each date alone, the hazard ratio is 0.648 (20 May) and 0.745 (23 May). The clip jackknife gives 0.430–1.064, so a clip-level interval still includes no effect. "Supported" here means *consistent with* the wearer holding back. It does not show who adjusts: other whales could equally time their codas to end just before the wearer's quiet spells.

## The alternatives T-465 named, frozen in advance

These are reported, not used for the verdict. Each gives the hazard ratio with its clip-jackknife interval.

| Model | O | E_own | Hazard ratio | Clip jackknife |
| --- | ---: | ---: | ---: | --- |
| Frozen | 31 | 39.77 | 0.676 | 0.430–1.064 |
| Cue window (0.25, 2] s | 26 | 35.65 | 0.632 | 0.420–0.953 |
| Running coda as a covariate | 31 | 39.77 | 0.743 | 0.434–1.274 |
| Other codas near the wearer's pulse interval removed from the cue | 20 | 27.50 | 0.644 | 0.510–0.814 |
| All three together | 18 | 25.23 | 0.683 | 0.506–0.922 |
| Same-cluster risk sets | 31 | 45.55 | 0.566 | 0.354–0.904 |

On S19A, removing codas within 0.10 ms of the wearer's pulse-interval signature erased the residual (0.95×). Here 99 of 241 complete other codas are that close. The signature comes from the tag's other clips, so the clip's own codas never set it. Removing those 99 codas leaves the residual at 0.64×. So codas near the wearer's own pulse interval, which may be mislabelled wearer codas, do not carry the 2018 residual. The running-coda covariate weakens it most (0.74×, interval to 1.27).

## Checks

- **Independent recount.** [own_cycle_2018_check.py](../../experiments/own_cycle_2018_check.py) was written from the two plans alone, without T-465's code or ours, using only the standard library and xlrd. It matches every count, coefficient, gain, E_own, E_rot, Δ, bootstrap bound, rotation p and jackknife interval above to six decimals.
- **A fix after scoring.** In the first scored run, our scorer's clip jackknife left a deleted clip's intervals in the other events' risk sets. The recount deleted them, as the plan says, and we corrected the scorer. Only the jackknife intervals changed (frozen model 0.421–1.088 before, 0.430–1.064 after). The verdict and the reading do not use them.
- **Before scoring.** GitHub's activity log for the fork records the pushes: the plan (`39bac35`) at 12:06:02 UTC on 21 December, and the scorer, the recount and the [counts before scoring](../../experiments/own-cycle-2018-checks.md) (`891c956`) at 12:11:16, before either script printed an outcome.
- **Self-tests.** T-465's own self-tests pass here. Clip offsets keep every cluster and 60 s window inside one clip. The bootstrap reproduces from its seed.

## What this does and does not show

On encounters T-465 did not use, its frozen model again finds fewer wearer starts right after another coda than the wearer's own cycle predicts. Here the residual survives the caller check that erased it on S19A, and #404 found no missing wearer codas after other codas in this audio. The sample is small: 31 cue starts, two dates, three tags, and clips that are not independent (sw140a and sw140b were within metres of each other).

It does not test:

- unmarked faint codas from other whales, which would add cue moments just before wearer starts and weaken the shortage (see #404);
- finer baselines (strata by the wearer's previous gap), which T-465 found to weaken its residual, because they were not in this plan;
- who adjusts.

No discovery and no progress stage changes.

## Next test

Freeze this model, including the pulse-interval caller check and same-cluster risk sets, on new paired-tag deployments. The S19A pairs planned in [#208](https://github.com/DenisSergeevitch/whales2human/pull/208) are reused data. Before that, validate the faint click groups that end 0–2 s before an annotated wearer coda in the S04 audio. They are the one known artefact that could still move this result.
