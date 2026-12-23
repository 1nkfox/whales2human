# T-2434 · Does another whale's within-coda tempo slope predict the tag wearer's next coda slope?

**Exploratory lead (reused Dominica dates; shared-bout repertoire drift not excluded).** When another whale finishes a coda (`Focal == 0`) with an accelerating or decelerating internal log-ICI slope (`s_A`) strictly before the tag wearer's next coda (`B_next`), adding `s_A` to a leave-one-date-out ridge forecast of `s_Bnext` (beyond the wearer's own previous coda `B_prev`) reduced equal-date MSE by **+6.44%** (`0.144323 -> 0.135023`, `ΔMSE = +0.009301`, 95% CI +2.13% to +18.43%, exact date sign-flip *p* = .0122) across **409 cross-tag-deduplicated triples on 12 Dominica dates**. The fitted slope coefficient was positive in **12 of 12 folds**, beat 1,000 within-date shifted `A` permutations (*p*_shift = .0020), survived dropping every single date including the largest (`2015-03-02`, +7.09%), and beat a causal reverse-time future-`A` placebo across the 12 dates (+7.11% vs +2.50%, paired date *p* = .0154).

**Why this remains an exploratory lead, not a confirmed listener effect.** Post hoc attacks show that (1) most of the absolute MSE reduction comes from the **83 coda-type-switch triples** (+15.20%, *p* = .065), whereas the **326 same-type triples** show a much smaller, non-significant gain (+4.47%, *p* = .094, *p*_shift = .064), and (2) when restricting to **IPI-verified distinct callers** (`|med_IPI(A) - med_IPI(B_next)| >= 0.30` ms, 147 triples on 10 dates), the past cue is strong (+17.20%, *p* = .0068, *p*_shift = .0020), **but the future-`A` placebo is nearly as strong** (`+0.0175` vs `+0.0211`), indicating that shared-bout repertoire drift explains a large share of the coupling.

2026-12-24 · exploratory (reused Dominica dates) · @kviz781 with Antigravity (Gemini) · [#2434](https://github.com/DenisSergeevitch/whales2human/pull/2434) · [frozen plan](../../experiments/coda-contour-contagion/plan.md) committed before scoring in [`c99ffaa7c`](https://github.com/kviz781/whales2human/commit/c99ffaa7c23c1f2afa00243379725e82324689d0) · [scorer](../../experiments/coda-contour-contagion/score.py) · [independent stdlib checker](../../experiments/coda-contour-contagion/check.py) · [replay](../../experiments/README.md#t-2434--within-coda-tempo-slope-contagion).

## Primary frozen result

On [S19A](../../SOURCES.md#s19a-retagged-deployment) (excluding `sw133b`), 660 rows were flagged as cross-tag duplicates (same date, same `nClicks`, every `ICI` within `<= 2` ms on another tag). Removing triples with any flagged row leaves **409 strictly causal triples** (`TsTo(A) + sum(ICI_A) <= TsTo(B_next)`) across **12 dates** (483 triples on 13 dates unscreened).

| Test | Triples (dates) | M0 MSE | M1 MSE | Equal-date ΔMSE (rel %) | Exact *p* | Positive β_A folds |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| **Primary (clean, LODO)** | 409 (12) | 0.144323 | 0.135023 | **+0.009301 (+6.44%)** | **.0122** | **12 / 12** |
| Within-date shifted `A` null (1,000 perms) | 409 (12) | — | — | median +0.000811 (p95 +0.004265) | *p*_shift = .0020 | — |
| Same click count (`n_prev == n_next`) | 324 (12) | — | — | +0.003811 (+3.69%) | .0596 | 12 / 12 |
| Same coda type (`guy_coda_type`) | 326 (12) | 0.01494 | — | +0.000669 (+4.47%) | .0942 | 12 / 12 |
| Unscreened (incl. cross-tag duplicates) | 483 (13) | — | — | +0.005511 (+6.49%) | .0829 | 13 / 13 |
| Matched future-`A` subset: **past `A`** | 368 (12) | — | — | **+0.009656 (+7.11%)** | **.0134** | 12 / 12 |
| Matched future-`A` subset: **future `A` placebo** | 368 (12) | — | — | +0.003396 (+2.50%) | .2302 | 12 / 12 |

## Date breakdown (primary clean pool)

| Date | Triples | M0 MSE | M1 MSE | ΔMSE | β_A |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 27 | 0.11015 | 0.08562 | +0.02452 | +0.06607 |
| 2014-04-24 | 12 | 0.00334 | 0.00188 | +0.00146 | +0.07925 |
| 2015-03-02 | 163 | 0.26296 | 0.25762 | +0.00534 | +0.07891 |
| 2015-03-19 | 32 | 0.03552 | 0.02979 | +0.00573 | +0.07868 |
| 2015-03-26 | 83 | 0.04666 | 0.05823 | −0.01157 | +0.10385 |
| 2015-03-31 | 19 | 0.01020 | 0.01078 | −0.00058 | +0.08075 |
| 2015-04-01 | 8 | 0.80607 | 0.78768 | +0.01839 | +0.07898 |
| 2015-04-07 | 8 | 0.04905 | 0.04345 | +0.00561 | +0.07892 |
| 2015-04-10 | 31 | 0.23310 | 0.22236 | +0.01075 | +0.07549 |
| 2016-04-12 | 14 | 0.14400 | 0.10209 | +0.04191 | +0.06969 |
| 2016-05-12 | 6 | 0.02540 | 0.01683 | +0.00857 | +0.07928 |
| 2016-05-13 | 6 | 0.00542 | 0.00394 | +0.00148 | +0.07942 |

10 of 12 dates improved; counterexamples were `2015-03-26` (`−0.01157`, 83 triples) and `2015-03-31` (`−0.00058`, 19 triples). Leave-one-date-out relative gains stay positive across all 12 deletions (+4.05% to +8.91%; dropping the largest date `2015-03-02` gives +7.09%, *p* = .0664).

## Post hoc attacks (trying to break the lead)

- **Paired past vs. future across dates:** On the 368 matched triples, `ΔMSE(A_past) - ΔMSE(A_future)` was positive on 9 of 12 dates (mean `+0.006260`, exact sign-flip *p* = .0154).
- **Type switches drive 90% of the variance:** Splitting the 409 triples by whether `guy_coda_type` changed from `B_prev` to `B_next` gives `MSE0 = 0.46631`, `ΔMSE = +0.07088` (+15.20%, *p* = .065) on the 83 type-switch triples (where `A` already matched `B_next`'s coda type in 21/83 = 25.3%), versus `MSE0 = 0.01494`, `ΔMSE = +0.00067` (+4.47%, *p* = .094, *p*_shift = .064; past `+0.000681` vs future `+0.000308`) on the 326 same-type triples.
- **IPI-verified distinct callers (`|med_IPI(A) - med_IPI(B_next)| >= 0.30` ms):** On 147 triples across 10 dates where `A` is unlikely to be a mislabeled wearer coda, `ΔMSE = +0.01718` (+17.20%, *p* = .0068, 10/10 folds, *p*_shift = .0020). However, on the 134 matched triples with a future `A`, the **future placebo reached `+0.017501` versus `+0.021062` for past `A`**, showing that shared-bout repertoire drift accounts for most of the gain on distinct-caller pairs.

## Independent verification

An independent pure-Python stdlib checker ([`check.py`](../../experiments/coda-contour-contagion/check.py), zero shared code, solving ridge normal equations by Gaussian elimination without NumPy/pandas) reproduced the 409 clean triples (483 unscreened), `ΔMSE = +0.00930059`, exact *p* = `0.012207`, and `12/12` positive folds to `< 1e-9`.

## What would settle it

Freeze this exact ridge model (`s(A)` + M0) and test it on **untouched, independently localized multi-whale exchanges** (for example, May 2018 [S04](../../SOURCES.md#s04-may-recordings) or new synchronized multi-tag/array encounters) with two strict requirements: (1) verified distinct callers, and (2) `ΔMSE(A_past) > ΔMSE(A_future)` inside **same-coda-type** runs so repertoire switching cannot explain the slope match.

## Sources

- [S19A](../../SOURCES.md#s19a-retagged-deployment): Assayag, Gero, Paradise & Diamant (2026) / DSWP (`dswp-2014-2016-retagged-maor-2025.csv`, SHA-256 `17b37605...`).
- [S01](../../SOURCES.md#s01-dominica-dialogues): Sharma et al. (2024) / Project CETI / DSWP (`DominicaCodas.csv`, SHA-256 `53dd44fb...`, dates only).
