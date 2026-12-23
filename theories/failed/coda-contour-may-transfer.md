# T-2441 · Frozen May 2018 (S04) transfer test of within-coda tempo slope contagion

**Transfer failed.** Freezing the exact ridge models (`M0` and `M1`, `lambda = 1.0`, `beta_A = +0.079031`) fitted on the 409 clean 2014–2016 Dominica triples from [T-2434](https://github.com/DenisSergeevitch/whales2human/pull/2434) and scoring them **unchanged** on **85 strictly causal triples** across the 27 launch May 2018 ([S04](../../SOURCES.md#s04-may-recordings)) workbooks **increased** forecast error on both dates and all three tags: equal-date MSE rose from `0.097821` to `0.105351` (`ΔMSE = −0.007530`, **−7.70%**; pooled `−0.005422`, **−6.50%**).

2026-12-24 · failed transfer · @kviz781 with Antigravity (Gemini) · [#2441](https://github.com/DenisSergeevitch/whales2human/pull/2441) · parent [#2434](https://github.com/DenisSergeevitch/whales2human/pull/2434) · [frozen plan](../../experiments/coda-contour-may-transfer/plan.md) committed before scoring in [`d2c4674c1`](https://github.com/kviz781/whales2human/commit/d2c4674c180a9f3896f2a0a23744a612ecf67cc3) · [scorer](../../experiments/coda-contour-may-transfer/score.py) · [independent checker](../../experiments/coda-contour-may-transfer/check.py) · [replay](../../experiments/README.md#t-2441--may-2018-transfer-of-within-coda-tempo-slope-contagion).

## Primary frozen transfer result

Training used all 409 clean 2014–2016 triples from [S19A](../../SOURCES.md#s19a-retagged-deployment) (`sw133b` excluded, cross-tag duplicates screened). Testing used the 27 SHA-256-verified launch workbooks from [S04](../../SOURCES.md#s04-may-recordings) (excluding the 3 overlap-diagnostic duplicate workbooks `sw140b_Coda_19`, `21`, `26`), with zero refitting.

| Slice | Triples (dates) | M0 MSE | M1 MSE | Equal-date ΔMSE (rel %) | Pooled ΔMSE (rel %) |
| --- | --- | ---: | ---: | ---: | ---: |
| **Primary (all 27 launch workbooks)** | 85 (2) | 0.097821 | 0.105351 | **−0.007530 (−7.70%)** | **−0.005422 (−6.50%)** |
| Date `2018-05-20` (`sw140a`, `sw140b`) | 58 (1) | 0.058397 | 0.060148 | −0.001752 (−3.00%) | −0.001752 (−3.00%) |
| Date `2018-05-23` (`sw143a`) | 27 (1) | 0.137246 | 0.150554 | −0.013307 (−9.70%) | −0.013307 (−9.70%) |
| Tag `sw140a` | 12 (1) | 0.061549 | 0.068367 | −0.006818 (−11.08%) | −0.006818 (−11.08%) |
| Tag `sw140b` | 46 (1) | 0.057574 | 0.058005 | −0.000430 (−0.75%) | −0.000430 (−0.75%) |
| Tag `sw143a` | 27 (1) | 0.137246 | 0.150554 | −0.013307 (−9.70%) | −0.013307 (−9.70%) |

## Pre-specified controls and sensitivities

| Check | Triples (dates) | Equal-date ΔMSE (rel %) | Pooled ΔMSE (rel %) |
| --- | --- | ---: | ---: |
| Within-date shifted `A` null (1,000 perms) | 85 (2) | median −0.015654 (p95 −0.008391, *p*_shift = .036) | — |
| Same click count (`n_prev == n_next`) | 60 (2) | **−0.016945 (−44.43%)** | −0.013162 (−31.63%) |
| IPI-distinct callers (`\|ΔIPI\| >= 0.30` ms) | 34 (2) | −0.012450 (−7.98%) | −0.006337 (−5.61%) |
| Excluding `sw140a` (1 tag per date) | 73 (2) | −0.006869 (−7.05%) | −0.005193 (−5.97%) |
| Matched reverse-time subset: **past `A`** | 77 (2) | −0.006691 (−6.45%) | −0.005119 (−5.97%) |
| Matched reverse-time subset: **future `A` placebo** | 77 (2) | −0.009187 (−8.86%) | −0.008502 (−9.91%) |

**Interpretation of the failure.** Although real `s_A` lost less badly than randomly permuted `s_A` (`−0.0075` vs median `−0.0157`, *p*_shift = `.036`) and slightly less badly than `A_future` (`−6.45%` vs `−8.86%`), adding `s_A` at the frozen 2014–2016 weight **hurt prediction accuracy on every date, every tag, and every subset**—most sharply inside same-click-count runs (`−44.43%`). The 2014–2016 ridge weight (`beta_A = +0.079`) does not generalize out-of-year to May 2018.

## Independent verification

An independent checker ([`check.py`](../../experiments/coda-contour-may-transfer/check.py), Python stdlib + `xlrd` only, no NumPy/pandas, Gaussian-elimination ridge solver) verified all 29 SHA-256 digests (`S19A`, `S01`, and 27 `S04` workbooks) and reproduced the 409 training triples, frozen `beta_A = +0.079031`, 85 May test triples, and equal-date `ΔMSE = −0.00752967` to `< 1e-9`.

## Limits and next step

May 2018 supplies only two dates (`2018-05-20` and `2018-05-23`) from the same Dominica population, and `S04` workbooks do not carry independent localization. This failure retires the frozen 2014–2016 ridge rule for within-coda slope contagion; any future test would need a smaller shrinkage rule frozen on a new population or independently localized multi-whale exchanges.

## Sources

- [S19A](../../SOURCES.md#s19a-retagged-deployment): Assayag, Gero, Paradise & Diamant (2026) / DSWP (`dswp-2014-2016-retagged-maor-2025.csv`, SHA-256 `17b37605...`).
- [S01](../../SOURCES.md#s01-dominica-dialogues): Sharma et al. (2024) / Project CETI / DSWP (`DominicaCodas.csv`, SHA-256 `53dd44fb...`, training dates only).
- [S04](../../SOURCES.md#s04-may-recordings): Gubnitsky, Mevorach, Gero, Gruber & Diamant (2025) / DSWP / CETI / Haifa (27 launch May 2018 `.xls` workbooks verified against `experiments/inputs.sha256`).
