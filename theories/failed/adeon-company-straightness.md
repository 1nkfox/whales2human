# T-2445 · Does a hunting sperm whale swim straighter when another whale clicks beside it?

**Failed (no straighter swimming in company; an unfiltered variance jump is a noise-stratum artifact).** Across **98 within-whale tracks on 31 station-days** in two ADEON seasons (`2017–2018` and `2019–2020`), hunting sperm whales did **not** reverse direction less often when another whale clicked beside them (`P2_rev = +0.0609`, 95% CI −0.1159 to +0.2380, two-sided *p* = .519; on `error <= 0.15` m/s pairs: **−0.0112**, *p* = .915). On unfiltered noise-debiased speed-change variance (`P1_dv_sq`), company pairs initially looked *higher* (less straight) by `+1.1016` m²/s² (95% CI +0.2974 to +1.9347, *p* = .0129), triggering the scorer's sign-only low-error gate (`SUPPORTED_EXPLORATORY` in the *opposite* direction). **However, our pre-registered low-error guard (`error <= 0.15` m/s) collapsed the effect by 94% to `+0.0657` m²/s² (*p* = .798)**, and a post hoc stratum check confirmed that company and solo pairs have virtually identical `dv_sq` inside *both* the low-error stratum and the high-error stratum (`> 0.15` m/s: `3.8965` vs `3.8869` m²/s²). We therefore reject the unfiltered jump as a noise-stratum composition artifact and retire the straight-rank hypothesis.

2026-12-24 · failed prediction (exploratory reuse on ADEON) · @kviz781 with Antigravity (Gemini) · [#2445](https://github.com/DenisSergeevitch/whales2human/pull/2445) · [frozen plan](../../experiments/adeon-company-straightness/plan.md) committed before scoring in [`23e2c26e9`](https://github.com/kviz781/whales2human/commit/23e2c26e914562e3eb71d94080f3bce3e12e43e0) · [scorer](../../experiments/adeon-company-straightness/score.py) · [independent stdlib checker](../../experiments/adeon-company-straightness/check.py) · [replay](../../experiments/README.md#t-2445--hunting-whale-course-straightness-alone-vs-in-company).

## Primary result (within-track, equal station-day weight)

Both committed ADEON tables (`experiments/adeon/season-windows.csv` and `experiments/adeon/heading-windows.csv`, excluding `chb*` a priori) were LF-SHA-256 verified before scoring.

| Metric (company-company minus solo-solo) | Pooled | 2017–2018 | 2019–2020 |
| --- | --- | --- | --- |
| **P1 · `dv_sq` (all errors, m²/s²)** | +1.1016 (+0.2974 to +1.9347, *p* = .0129, 98 trk / 31 d) | +1.5656 (*p* = .078, 27 trk / 12 d) | +0.8085 (*p* = .110, 71 trk / 19 d) |
| **P1 · `dv_sq`, `error <= 0.15` m/s (guard)** | **+0.0657** (−0.4082 to +0.5379, ***p* = .798**, 44 trk / 25 d) | +0.0931 (*p* = .790, 15 trk / 9 d) | +0.0502 (*p* = .883, 29 trk / 16 d) |
| **P2 · Well-resolved reversals `rev`** | **+0.0609** (−0.1159 to +0.2380, ***p* = .519**, 74 trk / 28 d) | +0.2104 (*p* = .315, 16 trk / 9 d) | −0.0099 (*p* = .927, 58 trk / 19 d) |
| **P2 · Reversals, `error <= 0.15` m/s (guard)** | **−0.0112** (−0.2003 to +0.1923, ***p* = .915**, 36 trk / 23 d) | +0.0458 (*p* = .877, 11 trk / 7 d) | −0.0361 (*p* = .745, 25 trk / 16 d) |
| P1 · Bearing separation `>= 15°` | +1.0760 (*p* = .072, 65 trk / 23 d) | +1.8032 (*p* = .685) | +0.8740 (*p* = .073) |
| P2 · Bearing separation `>= 15°` | +0.0422 (*p* = .626, 51 trk / 21 d) | +0.2407 (*p* = .507) | +0.0091 (*p* = .922) |

## Why the unfiltered `P1_dv_sq` jump (+1.10 m²/s²) is a measurement-noise artifact

The scorer's automated flag printed `SUPPORTED_EXPLORATORY` solely because its `low_ok` guard checked only the *sign* of `P1_low_err` (`+0.0657 > 0`), not its magnitude or significance. Post hoc stratification by `error` exposes the exact cause:
- **High-error pairs (`error > 0.15` m/s, `n = 2,454`):** mean `dv_sq` is `3.8965` m²/s² in company versus `3.8869` m²/s² solo (median `1.5304` vs `1.5232`) — virtually identical.
- **Low-error pairs (`error <= 0.15` m/s, `n = 2,653`):** within-track `P1_low_err = +0.0657` m²/s² (*p* = .798; median `0.3677` vs `0.2887`).
- Because high-error pairs have ~4× larger `dv_sq` than low-error pairs (`3.89` vs `0.95` m²/s²) even after subtracting `error^2`, a modest imbalance in the share of high-error windows between company and solo inside mixed tracks produces a spurious `+1.10` m²/s² average difference that vanishes within each precision stratum.

## Independent verification

An independent pure-Python stdlib checker ([`check.py`](../../experiments/adeon-company-straightness/check.py), zero shared code, no NumPy/pandas) verified both LF-SHA-256 digests and reproduced the exact track counts (98 / 74), station-day counts (31 / 28), and P1/P2 means (`+1.10156544`, `+0.06090316`) to `< 1e-9`.

## What to preserve

- Subtracting `error^2` alone is **not** sufficient to remove high-error variance inflation on ADEON 30 s speed differences; future ADEON kinematic tests must stratify or restrict to `error <= 0.15` m/s.
- Together with [T-2443](https://github.com/DenisSergeevitch/whales2human/pull/2443) (no speed change) and [PR #2389](https://github.com/DenisSergeevitch/whales2human/pull/2389) (no click pace/level change), hunting sperm whales at depth show no detectable change in short-term horizontal course stability when a neighbour clicks beside them.

## Sources

- [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive): reused via committed derived tables `experiments/adeon/season-windows.csv` (LF SHA-256 `824d28ca...`) and `experiments/adeon/heading-windows.csv` (LF SHA-256 `e9d147c5...`).
