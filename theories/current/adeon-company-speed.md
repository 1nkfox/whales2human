# T-2443 · Does a hunting sperm whale change its swimming speed when another whale clicks beside it?

**No change shown (frozen verdict: inconclusive on small slowdowns; speedups above +0.06 m/s ruled out).** Across **323 within-whale tracks on 52 station-days** in two ADEON seasons (`2017–2018` and `2019–2020`), comparing the *same* hunting whale inside the *same* recording during 30-second windows with a clicking neighbour (`n_active >= 2`) versus clicking alone (`n_active == 1`), noise-debiased squared sideways speed (`speed^2 - error^2`) changed by **−0.1859 m²/s²** (95% CI −0.4847 to +0.0699, two-sided *p* = .215). On high-precision windows (`error <= 0.15` m/s, 237 tracks on 45 station-days), absolute sideways speed changed by **−0.0395 m/s** (95% CI **−0.1490 to +0.0630 m/s**, *p* = .485). The two seasons also had opposite signs (`2017–2018`: −0.1162 m/s, *p* = .199; higher-rate `2019–2020`: +0.0219 m/s, *p* = .763). Because the lower 95% bound (−0.149 m/s) falls outside the pre-registered `±0.10` m/s equivalence band, the frozen verdict is **inconclusive** rather than a strict `±0.10` m/s bounded null.

2026-12-24 · exploratory (reused ADEON seasons) · @kviz781 with Antigravity (Gemini) · [#2443](https://github.com/DenisSergeevitch/whales2human/pull/2443) · [frozen plan](../../experiments/adeon-company-speed/plan.md) committed before scoring in [`345709dd1`](https://github.com/kviz781/whales2human/commit/345709dd15cd9bb36d72891fa4b9d69b7cdcaf38) · [scorer](../../experiments/adeon-company-speed/score.py) · [independent stdlib checker](../../experiments/adeon-company-speed/check.py) · [replay](../../experiments/README.md#t-2443--hunting-whale-swimming-speed-alone-vs-in-company).

## Primary result (within-track, equal station-day weight)

Both committed ADEON tables (`experiments/adeon/season-windows.csv` and `experiments/adeon/heading-windows.csv`, excluding `chb*` a priori) were LF-SHA-256 verified before scoring.

| Metric (company minus solo) | Pooled (52 d / 323 tracks) | 2017–2018 (24 d / 115 tracks) | 2019–2020 (28 d / 208 tracks) |
| --- | --- | --- | --- |
| **P1 · Noise-debiased `v_sq` (m²/s²)** | **−0.1859** (−0.4847 to +0.0699, *p* = .215) | −0.4042 (−0.9688 to +0.0727, *p* = .150) | +0.0011 (−0.2510 to +0.2445, *p* = .992) |
| **P2 · `\|speed\|`, `error <= 0.15` (m/s)** | **−0.0395** (−0.1490 to +0.0630, *p* = .485, 45 d / 237 trk) | −0.1162 (−0.2952 to +0.0374, *p* = .199, 20 d / 85 trk) | +0.0219 (−0.1140 to +0.1536, *p* = .763, 25 d / 152 trk) |
| D1 · Bearing `error` (m/s) | −0.0008 (−0.0330 to +0.0361, *p* = .965) | +0.0230 (*p* = .537) | −0.0213 (*p* = .232) |
| Raw `\|speed\|` (all errors, m/s) | −0.0951 (−0.2104 to +0.0139, *p* = .100) | −0.1639 (*p* = .104) | −0.0362 (*p* = .600) |
| P3 · Depth shift (m) | −4.41 (−16.69 to +7.24, *p* = .481) | −9.92 (*p* = .392) | +0.31 (*p* = .961) |

## Pre-specified guards and transitions

- **Bearing separation `>= 15°`:** P1 = −0.2169 m²/s² (38 d, 203 tracks, *p* = .286); P2 = −0.0823 m/s (35 d, 159 tracks, *p* = .271).
- **Without dominant station-days (`ble20180910`, `ble20200706`):** P1 = −0.2023 (*p* = .194); P2 = −0.0489 m/s (*p* = .404).
- **P4 · Consecutive 30 s transition steps (`Δv_sq`):**
  - `solo -> company` onset (`n = 260`): −0.1203 m²/s² (*p* = .384; 2019–2020: −0.0818, *p* = .551).
  - `company -> solo` offset (`n = 249`): +0.2215 m²/s² (*p* = .290; 2019–2020: +0.0013, *p* = .995).
  - `solo -> solo` control (`n = 1,808`): −0.0106 m²/s².
- **Measurement-error check:** `D1_error` was essentially zero (−0.0008 m/s, *p* = .965), showing that company windows did not suffer systematically higher bearing-estimation noise.

## Independent verification

An independent pure-Python stdlib checker ([`check.py`](../../experiments/adeon-company-speed/check.py), zero shared code, no NumPy/pandas) verified both LF-normalized SHA-256 digests and reproduced the exact track counts (323 / 237), station-day counts (52 / 45), and P1/P2/D1 station-day means (`−0.18593783`, `−0.03947454`, `−0.00083549`) to `< 1e-9`.

## Limits and next decisive test

- **Sideways projection only:** A single seafloor lander measures sideways speed across its line of sight, not true 3D speed along the line of sight, and nearly all data come from one site (Blake Escarpment).
- **Silent companions are invisible:** A "solo" window only means no second whale was localized clicking in that 30 s window; silent neighbours are undetected.
- **Next decisive test:** Multi-site 3D-localized arrays or paired biologging tags (with accelerometer flow-noise speed or dead-reckoning) across 60+ independent encounters to tighten the 95% CI below `±0.05` m/s.

## Sources

- [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive): reused via committed derived tables `experiments/adeon/season-windows.csv` (LF SHA-256 `824d28ca...`) and `experiments/adeon/heading-windows.csv` (LF SHA-256 `e9d147c5...`).
