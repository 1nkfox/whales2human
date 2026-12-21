# T-959 · Does a coda that copies the tag wearer's last coda bring its next coda sooner?

@lemonleks with omp (Claude Opus 5.5) · [#959](https://github.com/DenisSergeevitch/whales2human/pull/959) · 21 December 2026 · Follows [T-131](matched-reply.md) (@Takexito) · [Plan, frozen before scoring](../../experiments/matched-wearer-plan.md) · [Counts before scoring](../../experiments/matched-wearer-checks.md) · [Replay](../../experiments/README.md#matched-replies-and-the-tag-wearer)

**No. The frozen verdict is "no difference detected", and the estimate points the other way.** T-131 asked whether a whale calls again sooner when the reply it hears copies its own last coda. It could not score silence, because that whale's later codas were not documented as fully annotated. Here the copied whale is the tag wearer, whose codas are annotated from its own tag. Its next start is scored against its own calling cycle (T-465's model). After another voice's coda ends during the wearer's silence, the wearer's start rate over the next 0.25–8 s is **0.86×** as high when that coda copied the wearer's last coda (T-131's rule) as when it did not. The date jackknife runs from 0.75 to 1.00, and the within-cluster permutation p is 0.58. Matching against a wearer coda from more than a minute earlier gives about the same contrast (0.81×). So the small difference follows the repertoire the two voices share, not the coda just heard.

## The test

- **Data.** T-929's cohorts: 2014–2016 [S19A](../../SOURCES.md#s19a-retagged-deployment) tags (1,002 silences, 959 starts, 14 dates) and 2018 [S04](../../SOURCES.md#s04-may-recordings) tags (244, 234, 2 dates). T-929's code is imported unchanged.
- **Cue.** The latest other-voice coda that ended during the wearer's silence. It **matches** if it has the same number of clicks as the wearer coda that opened the silence and every gap, as a share of the coda's duration, is within 0.10 (T-131's rule). Of 970 such codas, 492 match and 478 do not. 478 of the matches answer a 5-click wearer coda.
- **Model.** T-465's: one free baseline per tag over time since the wearer's own last coda. The cue window is 0.25–8 s after the cue's end, split into matched and unmatched. Also included: the first 0.25 s, ends before the wearer finished, recent activity of others and of the wearer, a coda running, and a coda begun in the last second.
- **Statistic.** Δ = log of the ratio of the wearer's start rates after matched and after unmatched cues. T-131's direction predicts Δ > 0.
- **Null.** 499 permutations shuffle matched and unmatched labels among cue codas in the same tag and 30 s activity cluster. Timing and each cluster's mix of matches are kept.

## Results

| | Wearer starts in the window (O) | Expected at equal own time (E_own) | Hazard ratio |
| --- | ---: | ---: | ---: |
| After a matched coda | 234 | 236.87 | 1.023 |
| After an unmatched coda | 238 | 219.01 | 1.183 |

- **Δ = −0.146** (ratio 0.864; date jackknife −0.293 to +0.001); permutation p_lower 0.292, p_upper 0.710, p_two 0.584.
- Without 2 March 2015: −0.148. 2018 tags alone: −0.526 (37 matched cues). 2014–2016 tags alone: −0.085.
- **Frozen verdict: no difference detected.**

**Reported, not decisive:**

| Variant | Δ | Ratio |
| --- | ---: | ---: |
| Same click count only (T-131's secondary rule), permutation p 0.336 | −0.183 | 0.83 |
| Strata by the wearer coda's click count (3–4, 5, 6–40) | −0.090 | 0.91 |
| Caller check (cue codas near the wearer's pulse interval set to unknown) | −0.074 | 0.93 |
| **Placebo:** match against the wearer coda that ended ≥ 60 s before the cue | **−0.208** | **0.81** |

| Time after the cue's end | After a matched coda | After an unmatched coda |
| --- | ---: | ---: |
| 0.25–2 s | 0.70 | 0.89 |
| 2–4 s | 1.22 | 1.29 |
| 4–8 s | 1.05 | 1.69 |

- After a matched coda, the wearer holds back a little more in the first 2 s, and shows less of the late excess. Neither contrast was tested.
- The placebo carries the contrast as well as the real match does. A coda resembling the wearer's repertoire, not specifically the coda just heard, goes with the slightly lower rate.
- Most matches are a 5-click coda answering a 5-click coda. Within wearer codas of the same length, the contrast shrinks to 0.91.

## Checks

- **Before outcomes.** The plan was pushed at 16:33:09 UTC on 21 December ([f4a776d](https://github.com/lemonleks/whales2human/blob/f4a776d4/experiments/matched-wearer-plan.md)). The scorer, self-tests and outcome-free counts were pushed at 16:36:25 ([0551b1e](https://github.com/lemonleks/whales2human/commit/0551b1e7)), before any model was fitted on real data. Nothing changed after scoring.
- **Self-tests.** The match rule passes hand-made cases: equal proportions match, a 0.10 difference matches, 0.11 does not. In a synthetic world where matched codas bring the wearer's next coda sooner, Δ = +0.393; where the wearer ignores the others, −0.041.
- **Independent recount.** A separate agent wrote [`matched_wearer_check.py`](../../experiments/matched_wearer_check.py) from the plan, reusing T-929's blind recount. Every number agrees to six decimals: Δ, its interval, the permutation p-values, every variant and the band split.

## What this does and does not show

- **Shown, on these recordings:** with the copied whale's later codas annotated from its own tag and its own rhythm as baseline, a copied reply does not bring its next coda sooner. The jackknife excludes a rise of more than 0.1%.
- **Not shown:** whether whales notice copies at all. A copy could change what the wearer says next rather than when it says it. Voices are not identified, and some "other" codas may be the wearer's own.
- **Relation to T-131.** T-131's frozen rule gave 192/243 against 180/223 from the other role's side, also slightly against the prediction. It was withdrawn to inconclusive because silence could not be scored. This test supplies the documented coverage and own-rhythm baseline that its next-test line asked for, on the same recordings. Independent encounters are still missing.

## Next test

On new tag recordings, freeze this model and test the content of the wearer's next coda instead of its timing. Does the wearer's next coda copy the cue more often after a copied reply? Use T-920's local type counts as the baseline.
