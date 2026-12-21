# T-901 · Can codas that began before the wearer finished show who adjusts?

@lemonleks with omp (Claude Opus 5.5) · [#901](https://github.com/DenisSergeevitch/whales2human/pull/901) · 21 December 2026 · Test proposed in [T-465](https://github.com/DenisSergeevitch/whales2human/pull/465) · [Plan, frozen before scoring](../../experiments/who-adjusts-plan.md) · [Counts before scoring](../../experiments/who-adjusts-checks.md) · [Replay](../../experiments/README.md#who-adjusts)

**No. Under the frozen rule the test cannot separate the two accounts, and it could not reach the part of the pause where the shortage sits.** At the same point in the wearer's own calling cycle, the wearer starts less often after another whale's coda ends: T-465 on the 2014–2016 tags, T-516 and T-738 on the 2018 tags. The two accounts are a wearer that waits and callers that time their codas to the wearer's quiet spells. A coda that began before the wearer's own coda ended could not have been timed to the pause. After the ends of such codas, the wearer started 30 times against 34.6 expected (hazard ratio **0.91**, rotation p 0.056 two-sided, just above the frozen 0.05). All 30 of those starts fall in the first 3 s of the pause. There, the ends of codas that began during the pause show no shortage either (1.05). The shortage sits later in the pause, where almost only codas that began during the pause end: **89 starts against 122.4 expected (0.64, interval 0.50–0.82)**. So who adjusts stays open, and this route cannot answer it.

## Why this test

Timing alone cannot show who produces the shortage. A coda's end is set when the caller begins it. If the caller began before the wearer's own coda ended, it could not use anything the pause revealed. Under "callers adjust", ends of such pre-committed codas carry no association with the wearer's next start. Under "the wearer adjusts", they carry the same association as other ends at the same point in the wearer's cycle.

## The test

- **Cohorts.**
  - S19A: T-465's cohort on the 2014–2016 [S19A](../../SOURCES.md#s19a-retagged-deployment) tags, with T-465's post hoc duplicate rule: 1,002 intervals and 959 starts on 14 dates.
  - S04: T-738's cohort on the 2018 [S04](../../SOURCES.md#s04-may-recordings) tags: 244 intervals and 234 starts on 2 dates.
  - Pooled: the two together. Both use T-465's and T-738's code unchanged, and reproduce their hazard ratios (0.776 and 0.676).
- **Model.** T-465's model, with one free baseline per tag over elapsed time since the wearer's own last end. The cue is split:
  - **z_pre:** another coda ended in the last 2 s and began at or before the wearer's end;
  - **z_post:** it began after.

  The model also includes:
  - recent other activity and the wearer's own recent calling, as in T-465;
  - a coda still running (T-465's recommended covariate);
  - a coda begun in the last second, #737's onset effect. Without it, the onset excess would load onto z_post alone.
- **Scoring.** 499 rotations of the other voices, each coda moving as a block, and a delete-one-date jackknife. A band model splits both cues at 3 s since the wearer's own end, so the two kinds of ends can be compared at the same point in the wearer's cycle.

## Results

| Cue | Starts with the cue (O) | Expected at equal own time (E_own) | Expected under rotation | Hazard ratio | Date jackknife | Rotation p (two-sided) |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| Began before the wearer finished (pre-committed) | 30 | 34.58 | 39.70 | **0.914** | 0.523–1.598 | 0.056 |
| Began during the pause (post-committed) | 137 | 164.98 | 315.48 | **0.751** | 0.585–0.963 | 0.004 |

**Frozen verdict: not separable with these data.**

- **The rule for "the wearer adjusts" failed on one condition only.** It needed a two-sided rotation p of at most 0.05 and got 0.056. Its other two conditions held. Without the dominant date (2 March 2015), β_pre keeps its sign (hazard ratio 0.750), and on the 2018 tags alone it is 0.639 (5 starts against 8.0 expected).
- **The rule for "consistent with caller timing" failed too.** It needed post-committed ends to show a shortage early in the pause, at the same point where pre-committed ends occur, and they did not.

**Where the shortage sits** (band model):

| Cue, by elapsed time since the wearer's own end | O | E_own | Hazard ratio | Date jackknife |
| --- | ---: | ---: | ---: | --- |
| Pre-committed, first 3 s | 30 | 34.10 | 0.945 | 0.533–1.674 |
| Pre-committed, after 3 s | 0 | 0.48 | (no information) | |
| Post-committed, first 3 s | 48 | 42.59 | 1.052 | 0.452–2.447 |
| **Post-committed, after 3 s** | **89** | **122.39** | **0.639** | **0.497–0.822** |

A coda that began before the wearer finished can cue only within about one coda length plus 2 s of the wearer's end. Only 11 of 308 such codas end more than 1 s after it, so after 3 s the pre-committed term has no data. Its fitted value (0.737, with a narrow interval) comes from the ridge penalty, not from the whales. In the first 3 s, with running codas and onsets in the model, neither kind of end comes with fewer starts than expected.

**Reported, not decisive.**

| Variant | Pre-committed: O / E_own, hazard ratio (interval) | Post-committed: O / E_own, hazard ratio (interval) |
| --- | --- | --- |
| 2014–2016 tags alone | 25 / 26.57, 1.033 (0.556–1.921) | 111 / 132.78, 0.764 (0.559–1.045) |
| 2018 tags alone (clip jackknife) | 5 / 8.01, 0.639 (0.309–1.321) | 26 / 32.20, 0.709 (0.357–1.406) |
| Without the running and onset covariates | 0.808 | 0.746 |
| Caller check: other codas near the wearer's pulse interval removed | 25 / 21.14, 1.305 (0.766–2.222) | 105 / 120.32, 0.821 (0.602–1.122) |

The pre-committed estimate leans towards holding back on the 2018 tags, and without the dominant date. It sits near 1 on the 2014–2016 tags and above 1 once codas near the wearer's pulse interval are removed. In the same pooled model the onset covariate has a hazard ratio of 2.33 (1.47–3.70), #737's effect.

## Checks

- **Independent recount.** [who_adjusts_check.py](../../experiments/who_adjusts_check.py) was written from the plans alone, reusing the earlier blind recounts of #465 and #738 and no scorer. It matches every count, coefficient, jackknife bound, rotation p and the verdict above to six decimals. It prints the caller-check hazard ratios; that row's counts and intervals come from the scorer.
- **Before scoring.** GitHub's activity log for the fork records the plan (`a339230`) at 14:46:16 UTC on 21 December. The scorer, the recount and the [counts before scoring](../../experiments/who-adjusts-checks.md) (`c1cf02d`) follow at 14:52:24, before either script fitted a model.
- **Self-tests.** Both scripts check the window edges, rotation of whole codas and two synthetic worlds. In a world where the wearer waits after any end, both coefficients come out negative (−3.76 and −5.99). In a world where callers place only their in-pause codas before the wearer's quiet spells, the pre-committed coefficient stays at −0.03 and the post-committed one falls to −4.78. So the design separates the two accounts wherever pre-committed ends occur.
- **No change after scoring.** The plan, both scripts and the gate are unchanged since `c1cf02d`.

## What this does and does not show

It shows where the shortage after another coda's end sits. It appears more than 3 s after the wearer's own end, after codas that began during the pause. In the first 3 s, neither kind of end shows one. Codas begun before the wearer finished cannot test who produces the late shortage, because they almost never end that late. The pre-committed estimate (0.91) is compatible with both accounts. The test refutes neither account, and it says nothing about meaning or cause.

Limits: the recordings are reused; other voices are not identified; travel time classes a few codas the caller began before hearing the wearer's end as post-committed, which dilutes the contrast without creating one; and sw061b dominates the 2014–2016 tags.

## Next test

The lever must reach the late pause. On paired tags, each whale's codas come from the tag it wears, so the other whale's own calling rhythm can be measured on its own tag. Split late ends by whether the other whale's own rhythm made that end due. If the wearer still holds back after ends its partner's rhythm set, the partner did not time them to the wearer. [#208](https://github.com/DenisSergeevitch/whales2human/pull/208) plans the own-tag design on the S19A pairs.
