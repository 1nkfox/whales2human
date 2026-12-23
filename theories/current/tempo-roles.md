# T-1923 · Insufficient dates for cross-role tempo agreement (8 of 10 required)

[#1923](https://github.com/DenisSergeevitch/whales2human/pull/1923) · [First plan commit](https://github.com/weals-theater/whales2human/blob/ba45e1139a1485fc892e56de324b043ecbdebdfd/experiments/tempo-roles/plan.md)

@weals-theater with OpenAI Codex · 23 December 2026 · [plan](../../experiments/tempo-roles/plan.md) · [original recording test #1882](https://github.com/DenisSergeevitch/whales2human/pull/1882)

**Insufficient dates.** Within one recorder deployment, the excerpt with the shorter focal form often also had the shorter outside form. There were eight contributing dates. The plan required ten. When both forms also had to be present on the focal side, the apparent advantage over a coin flip disappeared with equal date weights. Neither comparison identifies a listener.

## What changed from the parent

[The weighting comparison](https://github.com/DenisSergeevitch/whales2human/pull/1921) uses the same underlying [S19A](../../SOURCES.md#s19a-retagged-deployment) field dates, regardless of role. Here we require a focal form X and a distinct outside form Y, each represented in **both** excerpts. The duration of an occurrence is the sum of its gaps. Rank the excerpts by their median duration within each role and form. Score 1 for matching ranks, 0 for opposite ranks and ½ on a tie. Average form choices within excerpt pair, then pairs per day and days equally. A random independent direction in each form gives 50% in expectation.

The 2014–16 tags are separate from the original Mediterranean sample and the [2005–12 Dominica comparison](https://github.com/DenisSergeevitch/whales2human/pull/1899). Other project studies used the same encounters. Neither a separate group of whales nor independence across days is assured.

## Selection and counterexamples

Of 3,933 rows, the single-view rule and exclusion of sw133b without focal labels left 3,028 rows. The count and metadata screen removed 111, invalid gaps five. There were no further removals for duplicates or role inconsistency. The 2,912 retained series comprised 1,104 focal and 1,808 outside calls, 14,961 clicks in 141 excerpts. Of 1,052 possible pairs, 795 lacked a shared form on at least one side and 160 had no allowed distinct form pair. The 97 remaining pairs used 1,758 calls containing 8,745 clicks. There were 149 agreements, 95 reversals and no ties.

| Day | Pairs | Agreement |
| --- | ---: | ---: |
| 2014-04-16 | 1 | 100.00% |
| 2014-04-24 | 1 | 100.00% |
| 2015-03-02 | 46 | 64.63% |
| 2015-03-19 | 3 | 53.33% |
| 2015-03-26 | 10 | 56.67% |
| 2015-03-31 | 12 | 41.67% |
| 2015-04-10 | 3 | 33.33% |
| 2016-04-12 | 21 | 86.90% |

**Uncertainty added after scoring, 23 December 2026.** The central 95% date bootstrap range is **50.65–83.97%** for the main median comparison and **44.00–85.46%** for different click counts. The different-count score is not separated from 50% by this measure. With only eight dates both ranges are rough. Adjacent dates may share animals, and resampling dates leaves the observations within each date fixed. Neither range changes the insufficient-dates verdict.

For each comparison separately, use the eight daily means printed by `run.py` in the corresponding `all median` block (nine decimals). Average eight draws with replacement, giving each date equal probability. Over all 8⁸ = 16,777,216 ordered resamples, take the smallest values whose cumulative shares reach 2.5% and 97.5%. These ranges describe how the date mix affects the estimate. The single-date deletions below measure the influence of one day.

There were no qualifying pairs on 29 April 2014, 1 or 7 April 2015, 24 April or 13 May 2016. Two of the eight contributing dates each had a single pair with perfect agreement. The most heavily sampled date supplied 46 pairs. Single-date deletions gave 62.36–71.89% overall and 61.93–76.22% for different counts. These ranges do not account for uncertainty within a day. Neither the 55% target nor agreement above 50% for different counts can override the support rule.

## Weights and competing explanation

Each column assigns equal weight to a different unit. The first four rows use both roles in each excerpt. The two matched rows additionally require form Y on the focal side in both excerpts. They compare exactly the same excerpt pairs and X,Y choices.

| Comparison | Days | Pairs | Choices | Day | Pair | Choice |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Cross-role median | 8 | 97 | 244 | 67.07% | 65.20% | 61.07% |
| Different counts | 8 | 87 | 222 | 66.69% | 69.80% | 63.96% |
| Cross-role mean | 8 | 97 | 244 | 66.81% | 66.72% | 62.70% |
| Mean, different counts | 8 | 87 | 222 | 66.30% | 71.48% | 65.77% |
| Matched cross-role | 6 | 34 | 70 | 48.12% | 57.43% | 58.57% |
| Matched within focal | 6 | 34 | 70 | 46.47% | 50.25% | 50.00% |
| Outside label 2 only | 7 | 84 | 200 | 60.33% | 62.60% | 59.00% |
| Single-tag dates only | 3 | 77 | 216 | 69.40% | 69.67% | 61.57% |

On the 70 matched choices, 13 favored different roles, seven favored the focal role alone and 50 gave the same result. The date-weighted difference was +1.66 percentage points, from −1.11 to +3.10 on dropping one day. Restricting the outside role to Whale 2 **and** requiring different counts gave 51.86%, down to 43.84% on deleting one date. The matched and unrestricted populations differ in form coverage. A change in which forms can be compared could explain the discrepancy.

## Limits and replay

Focal 1 with Whale 1 and Focal 0 with positive Whale above 1 are retrospective assignments. An outside label can pool individuals. Echoes, caller mixtures, classification based on timing, clock variation and common behavioral context can change these comparisons. No sequence order, time of receipt or behavioral effect is inferred. A useful next sample would localize both callers on independent recorders and retain both forms for each on at least ten dates.

Assayag, Gero, Paradise and Diamant (2026), Dominica Sperm Whale Project, S19A aab40e2. No separate dataset licence established. Link only. The [plan](../../experiments/tempo-roles/plan.md) gives the release hash, tag selection and comparisons. A separate rational-time calculation indexed files by role and form, matching 2,534 comparison entries including repeated sensitivities and all three weightings to nine decimal places. Use Python 3.11 or later from the repository root. Add `--cases` to either command to inspect the assignments locally.

```sh
python3 -I experiments/tempo-roles/run.py "$D/S19A/roles.csv"
python3 -I experiments/tempo-roles/check.py "$D/S19A/roles.csv"
```
