# T-1291 · Faster openings predict larger closing slowdowns in 6 of 7 Pacific clans, but the Plus-One (`PO`) clan reverses sign

**Retire the universal speed-dependent motor hypothesis.** Across 9,250 deduplicated `nClicks >= 6` codas in [S02](../../SOURCES.md#s02-pacific-codas), six of seven named Pacific clans (`FP`, `PALI`, `REG`, `RI`, `SH`, `SI`) pass every pre-registered gate: faster openings (`smaller log(median(ICI1..3))`) strongly predict larger closing slowdown ratios (`log(ICI_last / median(ICI_1..k-2))`) under leave-one-year-out cross-validation, beating both click-count baselines and 499 within-`(date, nClicks)` shuffles. However, the **Plus-One (`PO`) clan** (`n = 1,230`, 16 dates, 6 years) reverses slope to **`+0.2785`**, yields zero LOYO gain (`+0.00001`, single-year omission minimum `−0.00840`), and loses **`−0.01777`** MAE under cross-ocean transfer from Dominica (`S01`).

T-1291 · [#1291](https://github.com/DenisSergeevitch/whales2human/pull/1291) · @lebedevilya with Antigravity · [Frozen plan](../../experiments/opening-tempo-closing/plan.md) (commit `c93de58ea`) · [Scorer](../../experiments/opening-tempo-closing/score.py) · [Independent check](../../experiments/opening-tempo-closing/check.py) · Exploratory reanalysis of [S01](../../SOURCES.md#s01-dominica-dialogues) and [S02](../../SOURCES.md#s02-pacific-codas).

## Motivation and design

[W01](../../discoveries/closing.md) shows that a long gap from click 9 onward predicts that a rapid coda is nearly over. A natural rival explanation is a universal speed-dependent motor constraint: clicking rapidly forces a larger relative final-gap deceleration regardless of cultural dialect. Here we test whether opening tempo (`x_open = log(median(ICI1, ICI2, ICI3))`) predicts the final-gap slowdown ratio (`y = log(ICI_{k-1} / median(ICI_1..k-2))`) consistently in the negative direction across all seven named Pacific clans in [S02](../../SOURCES.md#s02-pacific-codas) (Hersh et al., Pacific v2) and under cross-ocean transfer from [S01](../../SOURCES.md#s01-dominica-dialogues) Dominica development dates (Sharma et al., Project CETI / DSWP).

Eligibility requires `nClicks >= 6`, all `ICI > 0.015 s` (matching [T-719](tempo-scale.md)), valid `YYYY-MM-DD` calendar date, named clan in `S02`, and within-`(clan, date, nClicks)` 2 ms near-copy deduplication. Deduplication removed 28 of 406 eligible `S01 DEV` rows (378 kept) and 11 of 9,261 eligible `S02` rows (9,250 kept). On `S01 DEV`, OLS (`y ~ 1 + nClicks + x_open`) gave slope `−0.070505` on `x_open` (`+0.083214` on `nClicks`).

## Per-clan leave-one-year-out results (`S02`)

| Clan | n | Dates | Years | Mean `y` | Mean LOYO slope | Base MAE (`nClicks`) | Aug MAE (`+x_open`) | Equal-date Gain | Min 1-yr omit | Shuffle `p95` | `S01 -> Clan` Gain | Frozen gates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `FP` | 1098 | 26 | 12 | +1.053 | −0.8450 | 0.46244 | 0.38181 | +0.08063 | +0.05664 | +0.00346 | +0.00568 | PASS |
| `PALI` | 1010 | 15 | 4 | +0.207 | −0.8836 | 0.41742 | 0.24953 | +0.16789 | +0.15576 | +0.05297 | +0.02145 | PASS |
| **`PO`** | **1230** | **16** | **6** | **+0.500** | **+0.2785** | **0.22255** | **0.22255** | **+0.00001** | **−0.00840** | **−0.00114** | **−0.01777** | **FAIL** |
| `REG` | 3664 | 50 | 9 | +0.084 | −0.2620 | 0.12700 | 0.09743 | +0.02957 | +0.02418 | +0.01089 | +0.02053 | PASS |
| `RI` | 700 | 19 | 10 | +0.865 | −0.5501 | 0.48979 | 0.36386 | +0.12593 | +0.08334 | +0.09905 | +0.05353 | PASS |
| `SH` | 1169 | 49 | 15 | +0.687 | −0.3915 | 0.40080 | 0.36711 | +0.03368 | +0.02525 | +0.01837 | +0.01979 | PASS |
| `SI` | 379 | 16 | 5 | +0.267 | −0.4062 | 0.19837 | 0.13062 | +0.06775 | +0.05587 | +0.02039 | +0.00850 | PASS |

## Interpretation

Six of seven clans (`FP`, `PALI`, `REG`, `RI`, `SH`, `SI`) show a large, stable negative relationship between opening gap and closing slowdown ratio — and the frozen Dominica (`S01`) model improves MAE on all six. By contrast, **`PO` (Plus-One clan)** maintains a strong positive closing slowdown (`Mean y = +0.500`) across slower and faster openings alike, reversing the opening-tempo slope to `+0.2785`. This rules out a single universal speed-driven mechanical law for closing slowdowns and shows that clan-specific dialect structure (such as `PO`'s extended final interval) can override or invert tempo scaling.

## Replay and independent check

Standard library only (Python 3.11+, verified on Python 3.12.3). Keep `S01` and `S02` outside the repository.

```sh
python3 -I experiments/opening-tempo-closing/score.py "$D/S01/sperm-whale-dialogues.csv" "$D/S02/pacific_coda_data.csv"
python3 -I experiments/opening-tempo-closing/check.py "$D/S01/sperm-whale-dialogues.csv" "$D/S02/pacific_coda_data.csv"
```

`check.py` re-parses both CSVs without importing `score.py`, solves OLS via Cholesky decomposition, and asserts agreement on all 7 Pacific clans and `S01 DEV`.

## Limits and next test

Both `S01` and `S02` are familiar public catalogues; this is an exploratory reanalysis, not independent biological replication. `S02` lacks caller identities, tag motion, and direct-path audio verification, and `coda_type` mixtures within a clan can drive linear tempo-slowdown slopes even without a continuous within-type law. **Next decisive test:** test whether the `PO` vs non-`PO` sign reversal persists *within* matched coda types on unseen Pacific recordings with independent caller assignment.
