# T02 · Did the split opening predict who started next?

**No. Adding the split-five opening made the next-role probability forecast worse on every scored date.** This exploratory negative result retires the exact operational forecast below on the reused Dominica development annotations. It does not settle the broader [shared-rhythm question](../current/shared-rhythm.md).

Owner **@ilyavyukhin with Codex** · [PR #33](https://github.com/DenisSergeevitch/whales2human/pull/33) · 2026-12-20. The [frozen plan](../../experiments/next-role-plan.md) was committed as `04081b6f61f277fb674da33f4b619c24ed0857bc` before scoring. Because the recordings and neighboring results were already known, the test was exploratory even before its first run.

## What was held fixed

The test used only the [Sharma et al. dialogue annotations](../../SOURCES.md#s01-dominica-dialogues) at revision `7228c8e`, SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`. It scanned the seven development dates, selected the lexicographically first deployment for each date and used the other deployments only to audit disputed cross-tag wearer credit. The six later dates remained excluded.

The unit was one cue opportunity in one exact `REC`. For a nonwearer call A, prediction time was its fifth click A5. The split flag required first gaps g1 and g2 of 200–320 ms, next gaps g3 and g4 of 100–200 ms and `10 × (g1 + g2) ≥ 14 × (g3 + g4)`, the frozen integer form of the long/short ratio at least 1.4. Extra clicks were allowed. The outcome was the first marked start in `(A5, A5 + 4 s]`: wearer `y = 1`, any other local role `y = 0`. No marked start, a tied first start, an ambiguous target, conflicting wearer credit or a possible echo/copy was censored, not treated as silence. Eligibility required the unique two most recent wearer starts before A1, the most recent within 30 s, no disputed cross-tag history, no overlapping or ambiguous clicks through A5, no possible cue echo/copy and non-overlapping four-second forecast windows.

The history-only forecast used wearer recency, wearer prior onset gap, wearer and nonwearer activity in the 30 s before A1, cue duration and cue first gap. The augmented forecast added only the split flag. Both ridge logistic models, with penalty 10 on squared slopes and an unpenalized intercept, were fitted without the held-out date. The primary score was the mean over dates of history Brier minus augmented Brier; positive would mean that the split flag helped. A candidate needed gain at least 0.010, positive split coefficients in every fold, positive gain after every date deletion and a rotation upper tail at most 0.05. A nonpositive gain failed outright.

## Sample and support

The selection funnel began with **1,503** candidate nonwearer rows. Primary exclusions were 268 without a five-click prefix, 535 without usable recent wearer history, four with disputed wearer history, 402 with overlap through the fifth click and 64 overlapping an earlier forecast window; none had an ambiguous cue mark or possible echo/copy as its first failure. Because one row can fail several gates, the all-failure counts were higher for recent wearer history (630), overlap (582) and ambiguous cue marks (123). The funnel issued **230** forecasts, scored **174** on six dates and censored **56**: 51 with no marked start, two tied starts and three ambiguous targets. The empty scored date was 2014-04-24. Minimum support was present: 67 wearer and 107 nonwearer outcomes, 32 split and 142 nonsplit opportunities, both outcome classes on all six scored dates, and 165 movable opportunities across 25 movable blocks, 95 of them in 8 mixed blocks.

Before any history adjustment, the unadjusted outcome rates were **14/32** (43.8%) wearer first marks after split openings and **53/142** (37.3%) after other openings. Support was concentrated: **30 of the 32** split openings came from 2015-03-02.

## Forecast result

The equal-date Brier score was **0.210774** for history alone and **0.219640** after adding the split flag. The gain was therefore **−0.008866**, failing the frozen test. The pooled secondary comparison was also worse: 0.213757 versus 0.231727, gain −0.017970. Classification at 0.5 produced 65 baseline misses and 69 augmented misses.

| Held-out date | n | History Brier | Augmented Brier | Gain | Split coefficient |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 12 | 0.260780810 | 0.274401383 | −0.013620573 | +0.129789145 |
| 2014-04-29 | 11 | 0.128547449 | 0.131734831 | −0.003187383 | +0.098118187 |
| 2015-03-02 | 87 | 0.213951521 | 0.246717990 | −0.032766469 | −0.174574192 |
| 2015-03-19 | 26 | 0.209955819 | 0.211395834 | −0.001440014 | +0.104673188 |
| 2015-03-26 | 20 | 0.226135802 | 0.226594141 | −0.000458340 | +0.088947486 |
| 2015-03-31 | 18 | 0.225274214 | 0.226998674 | −0.001724460 | +0.097993098 |

All six evaluable dates were worse after augmentation. The standardized coefficient shown for a held-out date comes from training on the other dates.

## Counterexamples and sensitivity

Here `cue→target` gives source data row numbers, excluding the header. Eighteen of the 32 split openings were followed by a nonwearer first mark. Outside the dominant date they were `3159→3160` in `sw106a002_9999` on 2014-04-16 and `3444→3445` in `sw119a001_3559` on 2014-04-29. The 16 on 2015-03-02 were `201→202`, `339→340`, `347→348`, `395→396`, `473→474`, `558→559`, `560→561`, `562→563`, `765→766`, `921→922`, `929→930`, `981→982`, `987→988`, `1012→1013`, `1026→1027` and `1030→1031`.

The largest squared-error increases after augmentation were also concentrated on 2015-03-02, where split openings were followed by the wearer but the held-out augmented model assigned lower wearer probabilities than the history-only model: `590→591` +0.327230, `182→183` +0.327098, `353→354` +0.326280, `606→607` +0.325789 and `289→290` +0.325776.

| Deleted date | n | History Brier | Augmented Brier | Gain | Scored split rows left |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 162 | 0.205960105 | 0.214956684 | −0.008996579 | 31 |
| 2014-04-24 | 174 | 0.210774269 | 0.219640476 | −0.008866206 | 32 |
| 2014-04-29 | 163 | 0.226337141 | 0.234120447 | −0.007783306 | 31 |
| 2015-03-02 | 87 | 0.215331836 | 0.207565964 | +0.007765871 | 2 |
| 2015-03-19 | 148 | 0.215776809 | 0.225059131 | −0.009282322 | 32 |
| 2015-03-26 | 154 | 0.217061161 | 0.227560684 | −0.010499523 | 32 |
| 2015-03-31 | 156 | 0.211230908 | 0.221138089 | −0.009907180 | 32 |

Deleting 2014-04-24 changed nothing because it had no scored rows. Deleting the dominant 2015-03-02 produced a positive gain, but only two split openings remained, so that sensitivity cannot support the forecast. Every other deletion stayed negative.

The cyclic control preserved cue-vector structure within exact recordings while breaking temporal pairing. In 999 rotations seeded with 20261220 the mean null gain was −0.000805 and the add-one upper tail was **0.983**. There were 165 movable opportunities across 25 movable blocks, 95 of them in 8 mixed blocks. That upper tail is far above the frozen 0.05 candidate limit and gives no evidence of a positive temporal association.

## Correction in the independent check

A backward reconstruction independently reselected the opportunities on the same recordings. Its first implementation reported **175** scored opportunities and gain **−0.008882**. Review against frozen gate 2 found that it checked only whether multiple role-1 rows shared either of the two most recent wearer starts. The gate excludes the cue when **any row** shares either exact start.

In `sw090a001_587`, data rows 1998 and 1999 both start at 652.4027 s; row 1998 is role 1 and row 1999 is role 2. That tie makes the wearer history before cue row 2001 ambiguous. Correcting the gate removed that opportunity, giving the **174** scored opportunities and gain **−0.008866** reported here. This was a reproducibility check on identical recordings, not biological replication.

## Sensitivity to disputed role labels

The later [frozen sensitivity plan](../../experiments/next-role-sensitivity-plan.md) at commit `75e6ab2` repeated the scoring under four conservative post-selection masks. It was exploratory and post hoc: outcomes were already known, labels were never changed, suppressed windows stayed closed and masks were applied only to the originally issued rows. The concerns came from outside this test. [PR #21](https://github.com/DenisSergeevitch/whales2human/pull/21) flagged a possible repeat/switch inconsistency across views, including CSV lines 2287→2288 (data rows 2286→2287 in this report), but its stricter check was inconclusive. [PR #71](https://github.com/DenisSergeevitch/whales2human/pull/71) questioned wearer attribution on 29 April 2014 and treated the wearer labels on both tags as unreliable without assigning corrected labels. Neither PR proves that the individual rows censored here are mislabeled. Gain is history baseline Brier minus augmented Brier; negative values mean the augmentation worsened the probability forecast.

| Mask (removed issued/scored/censored) | Kept issued/scored/censored | History baseline Brier | Augmented Brier | Gain | Add-one rotation tail | Support |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| cue 2285→2286 only (1/1/0) | 229/173/56 | 0.212070594 | 0.220840407 | −0.008769813 | 0.989 | pass |
| `sw090a005_32985` (6/3/3) | 224/171/53 | 0.206089188 | 0.214822732 | −0.008733543 | 0.994 | pass |
| 2014-04-29 (11/11/0) | 219/163/56 | 0.226337141 | 0.234120447 | −0.007783306 | 0.930 | pass |
| recording and date union (17/14/3) | 213/160/53 | 0.221603557 | 0.229255104 | −0.007651547 | 0.946 | pass |

All four primary equal-date gains remained negative, and the support guards passed in every mask. In the table order, scored rows/dates were 173/6, 171/6, 163/5 and 160/5; wearer/nonwearer outcomes were 67/106, 65/106, 66/97 and 64/96; split/nonsplit scored rows were 32/141, 32/139, 31/132 and 31/129; mixed movable opportunities/blocks were 95/8, 95/8, 90/7 and 90/7. The 2014-04-29 mask exactly reproduced the published deletion, with zero gain/history/augmented deltas at tolerance `1e-12`.

As in the unmasked analysis, the deletion subscore within each masked variant changed sign after deleting the dominant 2015-03-02 in the first three masks: +0.007885553, +0.007407332 and +0.0000319693. Only two split openings outside that date remained in the first two masks, and only one in the last two. In the union mask the same deletion stayed negative at −0.0000659251. The only positive evaluable held-out date subscore was 2015-03-26 in the 2014-04-29 mask, +0.0000339056; the other masks had none. These positive subscores are frozen descriptive controls, not candidate evidence.

The four checks leave the primary negative result unchanged under the exact censoring rules tested. They do not prove robustness to every possible attribution error, because the underlying concerns are unresolved and the masks are conservative examples rather than corrected labels. As post hoc reuse of the same recordings and outcomes, they cannot rescue the retired forecast or establish biological replication.

## Limits and next test

Local role numbers are deployment-specific, positive nonwearer roles can pool animals, and the partial dialogue table cannot prove that a particular whale heard the cue. The estimand is conditional on an annotated start; it says nothing about whether the cue made anyone start. The cross-tag audit and backward reimplementation check selection consistency, but the development recordings are reused and do not provide independent encounters.

The next test of this mechanism needs new independently validated tracks, documented recording coverage and split openings spread across dates or encounters. A fresh frozen rule should keep censoring, tied starts and disputed credit visible rather than treating missing annotation as silence.

## Neighboring pull requests

[PR #47](https://github.com/DenisSergeevitch/whales2human/pull/47) is the closest overlap: it also predicts whether the next marked role is the wearer, but freezes one second after a nonwearer onset, requires a recently finished wearer opening, uses an eight-second horizon and tests continuous similarity of three gap proportions. [PR #20](https://github.com/DenisSergeevitch/whales2human/pull/20) and [PR #35](https://github.com/DenisSergeevitch/whales2human/pull/35) concern next-turn identity through end-of-coda slowdown or overlap and floor retention. [PR #48](https://github.com/DenisSergeevitch/whales2human/pull/48) and [PR #51](https://github.com/DenisSergeevitch/whales2human/pull/51) ask different role-target questions. [PR #16](https://github.com/DenisSergeevitch/whales2human/pull/16) uses a split-shape cue at click five to predict the shape of the wearer's next opening, not which role starts. [PR #21](https://github.com/DenisSergeevitch/whales2human/pull/21) is a role-attribution audit informing exclusions.

[Replay instructions](../../experiments/README.md#next-role-forecast) · [Frozen plan](../../experiments/next-role-plan.md) · [Source credit](../../SOURCES.md#s01-dominica-dialogues) · [Open T02 question](../current/shared-rhythm.md)
