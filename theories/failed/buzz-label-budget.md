# T01 · A feeding-buzz label budget for the retired movement forecast

**Exploratory robustness bound, not a forecast and not a new animal test.** Owner @hey-dmitri with ChatGPT, [PR #1337](https://github.com/DenisSergeevitch/whales2human/pull/1337), 2026-12-22. [Frozen plan](https://github.com/hey-dmitri/whales2human/blob/a62c321fee4ec700a572a59e5bd8a6889f21457b/experiments/buzz-label-budget-plan.md). Follow [#1038](buzz-time-direction.md) and [#1296](buzz-issue-gates.md). A similar oracle ceiling on a **different** stroke/depth maneuver is [#1279](buzz-ceiling.md).

The original movement forecast lost to prior movement even after relaxing future-dependent issuance gates. Could errors in the previous-minute feeding-buzz flag hide a substantial benefit? This audit answers a limited, exactly calculable question: with the previous joint-history forecasts fixed, how much improvement could a group-specific additive positive step achieve if its coefficients and up to a specified fraction of binary flags were chosen with the **actual outcomes visible**? It is deliberately more permissive than a real predictor. It does not estimate label error, reconstruct true starts, or suggest relabeling observations to fit behavior.

## Frozen input and outcome

[S160W](../../SOURCES.md#s160w-norway-2019-paired-tags), Wensveen, Isojunno, Kvadsheim, Lam, Curé, von Benda-Beckmann and Miller (2025), [Distance matters to sperm whales](https://doi.org/10.1016/j.marpolbul.2025.117742), 3S-2019-OPS original deployment and annotation teams. Replay exact parent cohort and leave-whole-pair-out ridge coefficients from the pinned input `Supplementary_data.Rdata` at revision 0a36e4c7cccc514bf19796b3ae5f087bda9d4904, SHA-256 aba021b76f73f759ac98bc435e85faaca4320812a3526502917365b6cbdbd7b8. Article CC BY 4.0; separate source repository file licence not explicit. No data copied and no downloaded R code executed. Input and parent script digests checked.

A = donor tag's last completed eligible minute, end at least 60 s before B's forecast issue. Cue is the annotated A feeding-buzz **start** flag, not a verified social call or sound arrival at B. B = independent tag wearer's next pressure sample minus its pressure at issue, signed positive toward A's last measured layer. One measured outcome per opportunity, no implication about turn timing inside the minute or causal direction. The prior-history and joint movement/context models are fixed as in #1296. Recovered **1,767 issued, 1,766 measured, 1 unmeasurable**; no eligibility change or new recordings. Four used distinct-wearer pairs on Aug 29, Sep 2, Sep 12, Sep 16 2019 (overlap starts, whole deployment retained, including overnight); only 241 has documented sustained proximity per [#401](norway-pair-separation.md). Prior behavior and shared dive conditions are rival explanations. Actual reception, relative orientation, prey and propagation are unavailable. 248 and 250 were two tags on a single animal each, excluded from distinct-wearer forecasts.

The previously published [#164 same-whale check](two-tags.md) found agreement for 558/558 nearest flags on 248 with coincident minute intervals, but 133/1,144 disagreements (~11.6%) on 250 where the nearest intervals overlapped only 35.2 seconds. That is a grid-origin/measurement comparison, not observed ground-truth error. In particular these differences could exist without any incorrect labels in their own bins. Neither calibrates actual misclassification for the four distinct-wearer pairs. We use 12% only as a transparent sensitivity budget. We found no accessible independent paired movement/arrival records in this round; for example Tønnesen and Gero's [camera-tag study](https://doi.org/10.1016/j.dsr.2023.104200) supplies data by request, while the [Where's Whaledo sample tracks](https://doi.org/10.5061/dryad.c866t1gfj) are Cuvier's beaked whales, not sperm whales. Neither is used for scoring.

## Upper-bound comparison

For each recipient direction separately, residual r = measured displacement − frozen joint forecast. First grant an oracle intercept equal to that direction's mean residual. The bias-only reference is therefore already outcome-informed: equal-pair, equal-direction RMSE **36.948730 m**, compared with the genuinely held-pair predictions (own history **36.562568 m**, joint **37.112835 m**, joint + donor flag **37.173030 m**). Report the cue's additional oracle benefit over bias-only; do not credit it for repairing the intercept. Fit separate offsets for labels 0 and 1, with nonnegative difference for the hypothesized toward-donor effect; also allow either sign as a sensitivity. Means and labels can depend on held-out outcomes here. Allow up to floor(q*n) flag flips separately per direction; no feature, target, or baseline change. No assumption of equal or independent errors in nature.

**Exact bound:** center r by its direction mean. For a fixed number u of former zeros made positive and v of former ones made negative, the new group of positives has size m. Largest possible centered sum S comes from adding the u largest residuals among old zeros and removing the v smallest among old positives. Smallest comes from opposite ranks. The reduction in mean squared loss relative to intercept only is S²/[m(n−m)], zero if m is 0 or n, or if the positive-effect constraint has S≤0. Thus sorting and enumerating u,v within each flip budget gives the exact maximum (unrestricted sign considers both extremes). A direct recomputation using original residuals and group means verifies each witness; no fitting of this oracle on other pairs or inference from a p-value. Equal weight to directions within pair and to pairs, taking the square root after pooling MSE. All independent full-group bound curves and exact subset tests agree (below).

| Max fraction flipped per direction | Positive step oracle RMSE (m) | Relative gain vs bias only | Either-sign oracle RMSE (m) | Relative gain |
| ---: | ---: | ---: | ---: | ---: |
| 0% | 36.887 | 0.167% | 36.828 | 0.328% |
| 1% | 36.791 | 0.427% | 36.658 | 0.787% |
| 2% | 36.647 | 0.816% | 36.431 | 1.402% |
| **5%** | **35.882** | **2.888%** | 35.417 | 4.145% |
| 10% | 34.171 | 7.519% | 33.458 | 9.447% |
| 12% | 33.412 | 9.573% | 32.604 | 11.758% |
| 20% | 30.351 | 17.856% | 29.343 | 20.585% |

The zero-flip positive ceiling is **0.167%**, only 0.062 m below the debiased comparison, even though separate corrections were chosen after seeing every target. At 5%, the positive-step oracle uses 84 outcome-targeted flips and cannot get to the 5% gain floor; neither can the unrestricted-sign oracle. The frozen robustness claim holds **for this specific correction class**. At 5% cap, omit largest pair 241 without refitting remaining oracles: positive gain 2.265%; either-sign 4.126%. No sample-independence interpretation.

## How many specially selected changes suffice?

Enumerate all integer breakpoints k/n across the eight recipient directions. The minimum uniform per-direction fraction cap giving a 5% oracle gain is:

- Positive step: **16/217 = 7.373%**, 128 altered flags (7.248% of 1,766 overall) in a maximizing witness. RMSE 35.086998 m, gain 5.039%. Immediately previous cap 29/394 gives only 4.975%; no smaller cap qualifies. Omitting 241 at this cap reduces the gain to 4.223%.
- Either sign: **23/394 = 5.838%**, 100 altered flags in a maximizing witness. RMSE 35.094213 m, gain 5.019%. Immediately previous cap 4/69 gives 4.980%; no smaller cap qualifies.

Neither is a minimum *total* number of flips allocated arbitrarily across directions. They are minimum **uniform cap fractions** under independent recipient-direction budgets with maximal gains in each. The numbers of actual flips are the witnesses' totals, not estimates of erroneous labels. Algebraic maxima choose errors precisely according to eventual movement, with no requirement of event-level continuity; true errors need not correlate with outcome residuals. A 7.373% arbitrary or randomized error rate is emphatically not sufficient in general.

| Pair | Measured rows (directions) | Bias-only RMSE | 0% positive oracle | 5% positive oracle | At 16/217 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 241 | 394 / 368 | 42.231 | 42.154 | 40.464 | 39.384 |
| 244/245 | 140 / 138 | 34.521 | 34.521 | 33.983 | 33.313 |
| 255 | 217 / 219 | 34.606 | 34.436 | 33.396 | 32.507 |
| 259 | 146 / 144 | 35.890 | 35.889 | 35.249 | 34.739 |

For 241, the only pair with sustained proximity evidence, positive oracle gains are 0.182%, 4.185% and 6.742% at the same three budgets. Still no verified reception, only one reused pair. At the positive minimum cap the maximizing allocation uses respectively 29/394, 27/368, 10/140, 10/138, 16/217, 16/219, 10/146, 10/144 changes; within each direction 0→1 counts are 16, 14, 5, 5, 5, 13, 4, 5. (Row-level hypothetical labels are not shared because they are intentionally false/oracular labels, not corrected observations.)

## Replay

Python 3.11+ with NumPy; tested on 3.12.16 and NumPy 2.3.5. Run from repository root; the existing merged #1296 scripts are dependencies with pinned checksums. Download only the data file to a directory outside the checkout:

```sh
D=$(mktemp -d)
curl -fLsS https://raw.githubusercontent.com/PaulWens/sperm-whale-RL-v-Distance/0a36e4c7cccc514bf19796b3ae5f087bda9d4904/Supplementary_data.Rdata -o "$D/movement.Rdata"
python3 experiments/buzz_label_budget.py "$D/movement.Rdata" --details "$D/budget.csv"
python3 experiments/check_buzz_label_budget.py "$D/movement.Rdata" "$D/budget.csv"
```

The checker independently solves the regularized joint ridge by augmented least squares, confirming all 1,766 target/flag locators and a maximum held joint prediction absolute difference of 2.35e−12 m. It enumerates all feasible swap counts in original residual coordinates with independent group SSE formulas and matches every primary budget curve, the previous exact breakpoint and both minima. For the positive minimum it verifies all direction-specific budgets and all witness offsets directly. Both implementations match exhaustive subset enumeration on 192 seeded small test configurations (including both slope constraints and constant flags), not a claim about additional animal data. No tuning or outcome-dependent changes before defining the test. The additional validation code does not change the hypothesis.

**Decision:** retain the retirement of the original fixed additive buzz update. The 5% uniform adversarial label-budget robustness claim survives; it cannot by itself rule out a useful response to true reception under a different model, context interaction, altered baseline fit or unspecified error process. No discovery or progress check changed. Needed next: new close distinct-wearer encounters with verified direct sound reception and independently timed starts, quantified cue ambiguity, continuous receiver movement and prior behavior. The counterfactual labels must never be treated as observations.
