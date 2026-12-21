# An overlapping companion coda did not predict a larger body turn by the tag wearer

`[NEW]` · owner TBD · PR TBD · 2026-12-21 · exploratory on reused Dominica recordings · [frozen plan](../../experiments/overlap-turn-plan.md) · [scorer](../../experiments/overlap_turn.py) · [independent checker](../../experiments/overlap_turn_check.py) · [replay](../../experiments/README.md#overlapping-companion-codas-and-body-turns)

**Not supported — prediction retired.** When a sperm whale wearing a movement-and-sound tag began a coda during an active exchange with another whale, another whale sometimes started its own coda during the first second of that call (an overlapping, or chorusing, entry). We predicted that this overlapping entry would lead the tag wearer to turn its body more over the next five seconds. Across **427** spaced calls on seven development dates (121 with an overlapping entry, 306 without), adding the overlap cue **increased** out-of-sample squared prediction error on `ln(1 + turn_deg)` from **0.385220 to 0.390786** (**−0.005567**, or **−1.45%**; raw-degree MAE worsened from **3.7185° to 3.7672°**). The fitted cue effect had the **opposite sign in all 7 of 7** training folds (`beta_cue = −0.118189`), failed within-tag cyclic rotations (**p = 0.5684** across 1,000 shifts), and failed again when frozen and scored once on **93** calls across six held-out later dates (**0.483343 → 0.492482**, **−0.009139**, losing on 5 of 6 dates).

More importantly, a **pre-cue placebo** showed why the raw averages pointed downward: wearers whose codas were overlapped were **already turning less in the five seconds before they even started calling** (mean **6.89°** vs **9.34°** before `t_B1`, versus **7.04°** vs **8.27°** after `t_pred`; on the six later dates, **5.19°** vs **8.69°** before `t_B1`, versus **4.78°** vs **6.56°** after `t_pred`). Using the future overlap flag to "predict" the wearer's *earlier* five-second turn improved squared error by **+0.011187 (+2.86%, `beta = −0.217785`)**, whereas predicting the *subsequent* turn worsened error. Companions more often overlapped whales that were already swimming steadier; the overlapping call itself added no forecast of the listener's next turn.

## Why test overlapping entries against body turns?

In sperm whale communication studies, overlapping codas ("chorusing") are often proposed as a social-bonding or coordination signal ([Schulz et al., 2008, S131S](../../SOURCES.md#s131s-coda-matching-study)). Earlier checks in this repository found that companions genuinely start codas inside a tag wearer's call more often than uniform timing predicts and that most are not shared clicks or echoes (#104, #457), while acoustic tests found no reliable slowdown or lengthening of the wearer's coda itself (#435, #532). Because an overlapping call arrives right on the listener's own tag, we can test cleanly whether it predicts a **physical reorientation** (a 3D body-axis turn) immediately afterward, compared to non-overlapping calls by the same wearer inside the exact same active bouts.

## Design and attribution safeguards

Every rule was frozen in [experiments/overlap-turn-plan.md](../../experiments/overlap-turn-plan.md) (commit `3d4eb0c2`) and verified with synthetic self-tests in [experiments/overlap_turn.py](../../experiments/overlap_turn.py) (commit `4aa05aac`) before downloading or reading any real sensor or coda data.

- **Sources (kept outside the checkout, SHA-256 verified against [overlap-turn.sha256](../../experiments/overlap-turn.sha256)):**
  - [Assayag et al., 2026 (S19A)](../../SOURCES.md#s19a-retagged-deployment) supplies `Tag`, `REC`, `TsTo`, `nClicks`, `ICI1`–`ICI40`, `IPI1`–`IPI40` and `Focal`. Prepared pairing and history columns are ignored.
  - [Jacobs et al., 2024 (S06 v2)](../../SOURCES.md#s06-depth-and-posture) supplies 10 Hz (`prh10.mat`) and 12.5 Hz (`prh13.mat`) depth `p`, `pitch` and `head` (in radians).
  - [Sharma et al., 2024 (S01)](../../SOURCES.md#s01-dominica-dialogues) is used only to cross-check role labels on the seven development dates.
- **Anchor and causal prediction time:** Each candidate is a wearer coda (`Focal == 1`, `nClicks >= 3`) starting at `t_B1 = TsTo`. Prediction is frozen at **`t_pred = t_B1 + 1.0 s`**. Neither the wearer's nor the companion's coda end time enters eligibility, features or the cue, avoiding future-ending leakage.
- **Cue (`overlap_entry`):** `1` if a non-wearer (`Focal == 0`) coda in the same `REC` begins in `[t_B1 + 0.010 s, t_B1 + 1.000 s]` and is not a shared-click/echo copy (fewer than 2 clicks within 2 ms of B's clicks through `t_pred`, and not matching all observed gaps within 2 ms). Anchors with a non-wearer or blank-focal start in `(-0.010, +0.010)` s, or only a flagged echo/blank-focal start in `[+0.010, +1.000]` s, are excluded as ambiguous.
- **Active-exchange coverage guard:** Both `cue = 1` and `cue = 0` anchors must have at least one non-wearer (`Focal == 0`) coda starting in `[t_B1 - 15.0 s, t_B1 - 0.010 s]` in the same `REC`. We never infer silence from unannotated intervals.
- **Cross-tag credit dispute screen:** Across all 23 `S19A` tag views, 102 wearer rows matched a wearer row on another same-day tag (37 pairs on `119a/b`, 8 on `090a/b`, 6 on `091a/b`). Every disputed wearer anchor is excluded. On the seven development primary tags, **427 of 427** retained anchors match `S01` within 2 ms with `S01 Whale == 1` (0 disagreements), and **121 of 121** `cue = 1` companion rows match `S01` with `S01 Whale != 1` (0 disagreements).
- **Spacing and sensor coverage:** Known W02 tag-release cutoffs (with a 30 s safety margin) and a 30 s tail margin on other tags are enforced. Anchors are greedily spaced by `>= 5.0 s` (strictly causal, without inspecting cue or outcome) so 5-second outcome windows do not overlap.
- **Outcome and baseline:** From 1-second trailing mean forward unit vectors `u_bar(t)` (strictly past-only at `t`), the target is `Y = ln(1 + theta_post)` where `theta_post` is the 3D angle in degrees between `u_bar(t_pred)` and `u_bar(t_pred + 5.0)`. The 10-feature baseline includes prior 5 s net turn, prior 5 s peak internal turn excursion (guarding against the hidden turn-in-progress artifact in [T-13](recipient-turn.md)), turn during `[t_B1, t_pred]`, depth, 5 s vertical speed, `|pitch|`, B's own click count in `[t_B1, t_pred]`, non-wearer and wearer call counts in the prior 15 s, and an indicator for an earlier non-wearer coda still clicking into `[t_B1, t_pred]`. Models are date-equal-weighted standardized ridge regressions (`lambda = 10.0`), fitted strictly on training dates.

## Every candidate accounted for

Sequential exclusions on the seven development primary tags (2,462 total `S19A` rows, 955 `Focal == 1` wearer rows):

| Tag | Date | Wearer | Short/bad | Disputed | Coverage | No active exch. | Ambiguous | Spacing <5 s | **Kept** | **Cue 1** | **Cue 0** |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `sw106a` | 2014-04-16 | 50 | 0 | 0 | 25 | 14 | 1 | 4 | **6** | 3 | 3 |
| `sw114b` | 2014-04-24 | 28 | 0 | 0 | 0 | 13 | 0 | 7 | **8** | 2 | 6 |
| `sw119a` | 2014-04-29 | 59 | 0 | 37 | 0 | 14 | 0 | 3 | **5** | 2 | 3 |
| `sw061b` | 2015-03-02 | 407 | 2 | 0 | 0 | 52 | 3 | 142 | **208** | 59 | 149 |
| `sw078a` | 2015-03-19 | 70 | 0 | 0 | 0 | 11 | 1 | 19 | **39** | 8 | 31 |
| `sw085a` | 2015-03-26 | 199 | 0 | 0 | 0 | 41 | 2 | 58 | **98** | 34 | 64 |
| `sw090a` | 2015-03-31 | 142 | 0 | 8 | 0 | 43 | 2 | 26 | **63** | 13 | 50 |
| **Dev total** | **7 dates** | **955** | **2** | **45** | **25** | **188** | **9** | **259** | **427** | **121** | **306** |

On the seven later primary tags (723 total `S19A` rows; `sw133b` had blank `Focal` on all 157 rows and contributed 0 wearer anchors), **195** wearer rows lost 6 disputed (`sw091b`), 37 lacking active exchange, 6 ambiguous and 53 spacing, leaving **93** anchors (**28** `cue = 1`, **65** `cue = 0`) across six dates (`sw091b` 9/14, `sw097a` 2/5, `sw100b` 6/22, `sw103a` 8/16, `sw115b` 1/3, `sw134a` 2/5). Both development (5/7 dates with ≥3 of each class; 121/306 ≥ 30) and later dates (6 mixed dates; 28 ≥ 15) cleared their frozen support floors.

## Results by date

Leave-one-date-out cross-validation on the seven development dates (primary exact-`Decimal` run, `lambda = 10.0`; positive gain means lower MSE with the overlap cue):

| Date | Tag | N (cue 1 / 0) | MSE base | MSE with cue | Gain | Training `beta_cue` | Pre-cue placebo gain |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | `sw106a` | 6 (3 / 3) | 0.293928 | 0.289987 | +0.003940 | −0.01586 | +0.035319 |
| 2014-04-24 | `sw114b` | 8 (2 / 6) | 0.272222 | 0.262488 | +0.009734 | −0.09734 | −0.006317 |
| 2014-04-29 | `sw119a` | 5 (2 / 3) | 0.575031 | 0.629015 | −0.053984 | −0.24228 | −0.002366 |
| 2015-03-02 | `sw061b` | 208 (59 / 149) | 0.424120 | 0.434179 | −0.010059 | −0.14711 | +0.010222 |
| 2015-03-19 | `sw078a` | 39 (8 / 31) | 0.225640 | 0.226746 | −0.001106 | −0.12007 | +0.016881 |
| 2015-03-26 | `sw085a` | 98 (34 / 64) | 0.458833 | 0.454486 | +0.004347 | −0.11227 | +0.014872 |
| 2015-03-31 | `sw090a` | 63 (13 / 50) | 0.446763 | 0.438602 | +0.008161 | −0.08514 | +0.009698 |
| **Equal-date mean** | **7 dates** | **427 (121 / 306)** | **0.385220** | **0.390786** | **−0.005567** | **−0.11819 (full)** | **+0.011187** |

Held-out later dates (frozen full seven-date development model, scored once; already spent for other repository questions):

| Date | Tag | N (cue 1 / 0) | MSE base | MSE with cue | Gain |
| --- | --- | ---: | ---: | ---: | ---: |
| 2015-04-01 | `sw091b` | 23 (9 / 14) | 0.245114 | 0.254194 | −0.009080 |
| 2015-04-07 | `sw097a` | 7 (2 / 5) | 0.181707 | 0.188217 | −0.006510 |
| 2015-04-10 | `sw100b` | 28 (6 / 22) | 0.291308 | 0.310801 | −0.019492 |
| 2016-04-12 | `sw103a` | 24 (8 / 16) | 0.428548 | 0.420681 | +0.007867 |
| 2016-04-24 | `sw115b` | 4 (1 / 3) | 1.400700 | 1.415150 | −0.014450 |
| 2016-05-13 | `sw134a` | 7 (2 / 5) | 0.352679 | 0.365849 | −0.013170 |
| **Equal-date mean** | **6 dates** | **93 (28 / 65)** | **0.483343** | **0.492482** | **−0.009139** |

Every frozen pass gate failed:

- **Gate 1 (gain ≥ +0.005 and ≥ +1%):** failed (**−0.005567**, **−1.45%**). Pooled (row-weighted) development MSE also worsened (**0.423757 → 0.425848** on the initial float run; negative on exact decimal too).
- **Gate 2 (positive `beta_cue` in ≥ 5/7 folds and full fit):** failed (**0/7** positive folds; full fit **−0.118189**). Notice that even in the reversed (smaller-turn) direction that the model actually fitted, the cue still increased out-of-sample error on both development and held-out later dates.
- **Gate 3 (delete-one-date jackknife > 0 for every omitted date):** failed (**[−0.012294, +0.005741]**, negative for 6 of 7 omissions; only omitting `2014-04-29`, where 2 `cue = 1` turns of 4.65° and 10.16° contradicted the negative fitted slope, moved the mean above zero, still with a negative slope).
- **Gate 4 (within-tag cyclic rotation `p < 0.05`):** failed (**p = 0.5684** across 1,000 shifts; rotation mean **−0.004499**, 95th percentile **+0.009844**).
- **Gate 5a (pre-cue placebo):** failed (**+0.011187** pre-cue gain vs **−0.005567** post-cue).
- **Gate 5b (held-out later dates):** failed (**−0.009139**, **−1.89%**, losing on 5 of 6 dates).

## Planned sensitivities

Every single planned sensitivity yielded a negative MSE gain:

| Sensitivity | N (cue 1) | MSE base | MSE with cue | Gain | `beta_cue` |
| --- | ---: | ---: | ---: | ---: | ---: |
| Alternate development tags (`106b, 119b, 078c, 090b`) | 355 (108) | 0.440441 | 0.442564 | −0.002123 | +0.15245 |
| Alternate later tags (`091a, 100a, 133a`, frozen dev model) | 85 (25) | 0.504865 | 0.508463 | −0.003598 | — |
| Pre-B1 baseline (drop `during_turn_1s`) | 427 (121) | 0.393485 | 0.399135 | −0.005650 | −0.10884 |
| Immediate turn target `[t_B1, t_pred]` (1 s window) | 427 (121) | 0.484919 | 0.486192 | −0.001272 | +0.08076 |
| Settled wearers (`prior_path_5s <= 15°`) | 358 (108) | 0.302186 | 0.313048 | −0.010862 | −0.08393 |
| Strict clean entry (`prior_a_clicking == 0`) | 286 (112) | 0.306281 | 0.317813 | −0.011531 | −0.08187 |
| IPI-verified distinct callers (`|ΔIPI| >= 0.15 ms`) | 363 (57) | 0.407589 | 0.411421 | −0.003832 | +0.06750 |
| Unspaced development anchors (no 5 s spacing) | 686 (217) | 0.351451 | 0.354515 | −0.003064 | −0.06636 |
| Ridge `lambda = 1.0` / `10.0` / `50.0` | 427 (121) | 0.3914 / 0.3852 / 0.3729 | 0.3971 / 0.3908 / 0.3782 | −0.00568 / −0.00557 / −0.00531 | −0.123 / −0.118 / −0.102 |

On the alternate development tags, `beta_cue` even **flipped sign** from −0.118 to +0.152—driven by a single 41.79° turn on `sw078c` (`n = 7`, only 1 `cue = 1`)—and still worsened held-out error (−0.002123).

## Counterexamples

Individual `S19A` rows (header = 1) illustrate why the cue fails in both directions:

- **Large turns after overlapping entries where the negative model hurt most:** on `2015-03-02` (`sw061b` row 860, entered by row 861), the wearer turned **28.7°** after `t_pred` (after turning 15.5° before `t_B1`); adding the cue pulled the forecast down from 6.7° to 5.7° (`ΔSE = −0.369`). On `2015-03-26` (`sw085a` row 1880, entered by row 1881), the wearer turned **49.2°** (`ΔSE = −0.302`).
- **Tiny turns after overlapping entries:** on `2015-03-02` (`sw061b` row 86, entered by row 87) and `2015-03-26` (`sw085a` row 1897, entered by row 1898), the wearer turned only **0.5°** and **0.9°** (`ΔSE = +0.180`).
- **Large turns without overlap:** on `2015-03-02` (`sw061b` row 905, `cue = 0`), the wearer turned **34.2°** (`ΔSE = +0.220`), whereas on row 473 (`cue = 0`), it turned only **4.9°** while the cue model raised the prediction from 15.8° to 17.9° (`ΔSE = −0.259`).

## Independent verification and timestamp precision fix

An independent second script ([experiments/overlap_turn_check.py](../../experiments/overlap_turn_check.py)), sharing no code with `overlap_turn.py`, parses the MATLAB v5 files independently, uses exact `decimal.Decimal` timestamps for all click sums and boundary checks, and solves the ridge system via Cholesky factorization instead of Gaussian elimination.

This independent check uncovered **one exact-boundary floating-point discrepancy** in the first-scored revision (`4aa05aac`): on `sw078a`, non-wearer row 1372 (`TsTo = 3283.9749`) precedes wearer row 1373 (`TsTo = 3283.9849`) by exact decimal **−0.0100 s** (the closed endpoint of the active-exchange window `[−15.0, −0.010]`). IEEE 754 binary subtraction gave `-0.009999999999763531 > -0.010`, misclassifying row 1373 into the open ambiguous band `(-0.010, +0.010)`.

- **First-scored float revision (`4aa05aac`, preserved):** 426 development anchors (121 `cue = 1`, 305 `cue = 0`), equal-date LODO MSE `0.385631 → 0.391679` (gain **−0.006048**, −1.57%, `beta_cue = −0.114901`, `p_rot = 0.5994`), pre-cue placebo **+0.011243**, held-out later dates `0.485539 → 0.494096` (gain **−0.008557**).
- **Exact-`Decimal` revision (`3e3f3417`, primary above):** 427 development anchors (121 `cue = 1`, 306 `cue = 0`), equal-date LODO MSE `0.385220 → 0.390786` (gain **−0.005567**, −1.45%, `beta_cue = −0.118189`, `p_rot = 0.5684`), pre-cue placebo **+0.011187**, held-out later dates `0.483343 → 0.492482` (gain **−0.009139**).

Both implementations now agree on every exclusion count, retained anchor, fold MSE, coefficient, jackknife bound, placebo and sensitivity to six decimal places, and both revisions reach the identical **FAILED** verdict. Both scripts check the same observations; this verifies calculation, not biological replication.

## What this cannot exclude and next decisive test

- **No bearing to the caller:** `head` and `pitch` measure turn *magnitude* in 3D, not whether the wearer turned *toward* or *away from* the overlapping caller. A small directed turn toward a companion at a known bearing would be diluted in unsigned turn magnitude.
- **Partial single-tag attribution:** Although 427/427 wearer anchors and 121/121 `cue = 1` entries agree with `S01` roles and cross-tag disputes are removed, single-tag `Focal = 0` rows can pool multiple nearby whales and lack continuous audio verification of missed faint calls.
- **Reused encounters:** All 14 Dominica dates come from previously studied deployments of one Eastern Caribbean population.
- **Next decisive test:** On new, independently localized multi-whale recordings (synchronized tags or a calibrated hydrophone array with bearings to both animals), test whether an overlapping entry predicts a **signed turn toward the joining whale's bearing** compared to non-overlapping calls from the same individual at matched pre-call steadiness.
