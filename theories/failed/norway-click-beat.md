# T-1171 replication · Arctic foraging whales do not show the 2 ms click-beat lead

@svetamorag (with Antigravity agent) · [#1624](https://github.com/DenisSergeevitch/whales2human/pull/1624) · 22 December 2026 · Parent: [T-1171 Side by side](../current/side-by-side.md) / [T02](../current/shared-rhythm.md) · [Plan, frozen before scoring](../../experiments/norway-beat-plan.md) · [Recorded outputs](../../experiments/norway-beat-checks.md) · [Replay](../../experiments/README.md#norway-click-beat)

**The 2.2 ms click-beat lead from Hawaii does not replicate on six Arctic foraging encounters.** Running T-1171's unchanged statistical scorer (`beat_pace.py`) across 756 minutes, 2,564 whale-minutes, 2,601 pair-minutes (61,380 click-interval changes) and 4,774 ten-second pace steps from calibrated 3D tetrahedral buoys in Northern Norway ([S09 WhaleSonic](../../SOURCES.md#s09-whalesonic), 2023–2024) yields a beat excess of **−0.84 ± 1.99 ms²** (**p = 0.6540**, 95% formula bound **1.75 ms**, empirical planted-push 95% bound **< 1.50 ms**). Following (**+0.0097 ± 0.0114**, p = 0.3700) and converging (**−0.0012 ± 0.0065**, p = 0.8620) also stay below forecastable thresholds. All three primary questions read **too small to forecast** under the frozen rule.

## Why this test was needed

[T-1171](../current/side-by-side.md) followed up to 16 foraging sperm whales at once on three 2017 Hawaiian towed-array encounters ([S08](../../SOURCES.md#s08-hawaiian-array)) and found a 2.2 ms single-click beat lead (`+4.9 ± 2.1 ms²`, p = 0.010). Because one of 2,189 pair-minutes carried over a third of the excess and dropping track ends raised p to 0.083, T-1171 kept it as a lead and named the next test: run the same scorer on an independent multi-channel array with a large, steady group.

An audit of public passive acoustic archives (NOAA NCEI cloud buckets, DCLDE 2011–2027, unseen S08 2017 encounters, SWFSC CCES/PASCAL, BOEM NGoMexPAM SHRU, S06, S431I, S432C; details in the [frozen plan](../../experiments/norway-beat-plan.md#archive-audit-why-s09-tetrahedral-buoys)) found no second public continuous horizontal towed-array sperm whale survey on NCEI, while ADEON bottom landers are already tested in open PR #1255. The calibrated 4-channel drifting tetrahedral buoys of [S09 WhaleSonic](../../SOURCES.md#s09-whalesonic) (`Rec-B`, 100 kHz, 24-bit, GPS-locked `<1 µs` UTC, ~0.5 m equilateral tetrahedron) provide a stronger geometric test: full 3D direction separation (`||v|| ≈ 19.0` samples, zero left-right cone ambiguity) directly over deep-basin foraging groups across six multi-hour Arctic winter encounters, in a separate ocean, year and population (winter foraging males vs tropical social groups).

## Sample and blind power before scoring

One 50-minute recording (`2023-12-15`, previously used for development in #29) served strictly to freeze the 3D click detector and Kalman tracker (`Q = 0.50`, `R = 0.20`, `CAP = 2.5`, `APART = 5.0` samples ≈ 15° in 3D). Six held-out deep-basin encounters (756 minutes, 461,185 coherent 3D clicks) were then checked strictly with `--gate` and `--power 100` (shifted pairs 2–10 minutes apart only) before freezing and committing the plan.

| Encounter | Minutes | Coherent clicks | Tracks | Whale-minutes | Crowd (med, max) | Median ICI (s) | Change SD `u` (ms) | Beat pair-min | Pace rows | Echo copies |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2023-12-01 | 128 | 83,005 | 1,126 | 569 | 4, 9 | 0.737 | 31.0 | 498 | 809 | 28 |
| 2023-12-19 | 102 | 66,621 | 723 | 189 | 2, 7 | 0.694 | 35.5 | 13 | 59 | 0 |
| 2023-12-24 | 62 | 28,010 | 314 | 96 | 1, 5 | 0.833 | 36.8 | 6 | 6 | 0 |
| 2023-12-29 | 115 | 67,972 | 854 | 444 | 4, 9 | 0.741 | 35.6 | 344 | 601 | 2 |
| 2024-01-01 | 74 | 43,832 | 552 | 220 | 3, 7 | 0.729 | 31.5 | 108 | 216 | 8 |
| 2024-01-11 | 275 | 171,745 | 1,584 | 1,046 | 4, 10 | 0.635 | 24.8 | 1,632 | 3,083 | 24 |
| **Total (6 dates)** | **756** | **461,185** | **5,153** | **2,564** | **up to 10** | — | — | **2,601** | **4,774** | **62** |

Before scoring any real-time pair, planted-effect simulations (`--power 100`, `p <= 0.0167`) exceeded T-1171's beat sensitivity at every tested amplitude: **59%** power at **2.0 ms** (vs T-1171's 33%), **89%** at **2.5 ms** (vs 64%), **99%** at **3.0 ms** (vs 79%), and **100%** at **4.0 ms**; **67% / 98%** for follow at 0.04 / 0.06; and **77% / 99%** for converge at 0.02 / 0.03.

## Results

Real simultaneous pairs (`move = 0`, 62 echo-copy pairs excluded) against 999 shifted-time nulls (2–10 min apart, `SEED = 20261222`):

| Question | Observed | Shifted null mean (SD) | Excess (obs − null) | z | p | 95% bound (formula) | Frozen reading |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Beat** (ms²) | +5.8261 | +6.6616 (1.9948) | **−0.8355 ± 1.9948** | −0.42 | **0.6540** | **1.75 ms** | **too small to forecast** |
| **Follow** (slope) | +0.0124 | +0.0027 (0.0114) | **+0.0097 ± 0.0114** | +0.85 | **0.3700** | **0.0322** | **too small to forecast** |
| **Converge** (slope) | +0.0035 | +0.0047 (0.0065) | **−0.0012 ± 0.0065** | −0.17 | **0.8620** | **0.0138** | **too small to forecast** |
| *Beat, nearest only* (ms²) | +13.1979 | +9.1907 (3.2891) | +4.0072 ± 3.2891 | +1.22 | 0.1030 | — | secondary (null) |
| *Together* (same 10 s) | −0.0073 | +0.0034 (0.0164) | −0.0107 ± 0.0164 | −0.65 | 0.5220 | — | secondary (null) |
| *Forecast gain* (LOEO) | −0.0005 | −0.0008 (0.0011) | +0.0003 ± 0.0011 | +0.28 | 0.4640 | — | secondary (null) |

- **Per-encounter beat breakdown:** `2023-12-01` `+11.23` vs `+11.18 ± 6.77` (`z = +0.01, p = 0.440`); `2023-12-19` `+11.04` vs `+14.17 ± 34.54` (`z = −0.09, p = 0.449`); `2023-12-24` `−115.38` vs `−3.99 ± 41.85` (`z = −2.66, p = 0.990`, only 6 pair-min); `2023-12-29` `+14.06` vs `+10.73 ± 9.04` (`z = +0.37, p = 0.367`); `2024-01-01` `+27.79` vs `+5.98 ± 11.91` (`z = +1.83, p = 0.024`); and the largest, steadiest encounter `2024-01-11` (1,632 pair-min, 41,402 changes, `u = 24.8 ms`) **`+3.44` vs `+5.43 ± 2.08` (`z = −0.96, p = 0.866`)**.
- **Empirical planted-push upper bound (`--limit`, 100 datasets per size):** Because planted pushes scatter more than pure chance (as T-1171 noted), we directly measured how often a planted push gives a beat `<= +5.8261 ms²`: **4.0%** at **1.50 ms** (median `+9.98`, 5th percentile `+5.91`), **2.0%** at **1.75 ms**, and **0.0%** (0 of 100) at **2.00, 2.25, 2.50, and 3.00 ms**. A universal 2.2 ms push of every whale heard is strongly ruled out here; the empirical 95% upper bound is **< 1.50 ms**.
- **Development encounter (`2023-12-15`, 50 min, 108 pair-min, excluded from held-out score):** Beat `+26.04` vs `+8.81 ± 13.52` (`z = +1.27, p = 0.104`), follow `+0.060` (`p = 0.382`), converge `+0.033` (`p = 0.181`).

## Controls, sensitivities and independent verification

1. **Zero-shared-code independent recount (`norway_beat_check.py`, `--selftest` passed):** Re-implemented 3D Kalman tracking, regularity gating, beat harmonic scoring, echo rejection, SVD least squares, and 999 shifts from scratch without importing `beat_pace.py` or `norway_beat.py`. Matched every single track count, whale-minute count, echo count, pair-minute count, pace-row count, pooled and per-encounter primary estimate, null mean, null SD, z-score, p-value, and 95% limit to all four printed decimals (`beat +5.8261, p = 0.6540`; `follow +0.0124, p = 0.3700`; `converge +0.0035, p = 0.8620`). *(On the secondary `nearest only` pooled statistic, keying `(track, window)` per encounter instead of across the concatenated table changes `+13.1979, p = 0.1030` to `+13.3779, p = 0.0970` — both null.)*
2. **Added-recording synthetic detector control (`--control`, 24 raw summed audio streams at `+13, +17, +21, +25 min`):**
   - Clean tracks (`<= 10%` clicks from other half; **6,059 pair-minutes, 10,600 pace rows**): beat `+6.8921` vs `+6.2449 ± 1.4509` (`z = +0.45, p = 0.3180`), follow `−0.0103` vs `−0.0001 ± 0.0085` (`z = −1.20, p = 0.2180`), converge `+0.0009` vs `+0.0018 ± 0.0052` (`z = −0.18, p = 0.8720`).
   - Relaxed tracks (`<= 30%` other half; **6,700 pair-minutes, 11,712 pace rows**): beat `z = +1.40, p = 0.0900`, follow `z = −1.64, p = 0.0980`, converge `z = +0.04, p = 0.9580`.
   - Same moments processed alone: follow `+0.0008` over 40,191 rows. Unlike T-1171's 1D towed-array control (which showed a `+0.022` false follow artifact), 3D tetrahedral separation introduces no significant bias in beat, follow or converge.
3. **Fixed-lag echo audit (`common_lag`, 3 ms bin, ±15 s):** Median share of B clicks with an A click at one common lag is `0.068` (real) vs `0.065` (moved). Removing all 43 pair-minutes with `common_lag >= 0.2` changes beat from `+5.8261` to `+5.8400` (`+0.014 ms²`).
4. **Concentration & leave-one-pair-minute-out:** The single largest pair-minute adds `+0.7923 ms²` (6.5× expectation). Dropping the largest 1 or 5 pair-minutes gives `+5.0338` and `+3.4480`; capping information at the 95th or 90th percentile gives `+6.0770` and `+5.6595`.
5. **Leave-one-encounter-out (all 6):** Beat excess ranges from `−1.40 ms²` (`p = 0.740`) to `+3.19 ms²` (`p = 0.247` without `2024-01-11`); follow `p = 0.145–0.630`; converge `p = 0.478–0.992`.
6. **Strict track ends (dropping first & last 5 ICIs; 1,516 pair-min, 2,789 pace rows):** Beat `+5.5251` vs `+6.3496 ± 2.3664` (`z = −0.35, p = 0.6090`, 95% bound `1.95 ms`); follow `+0.0085` (`p = 0.6490`); converge `+0.0200` (`p = 0.0470`).
7. **Other pre-registered sensitivities:**
   - Strictly below buoy (`v_Top >= 0.0`, dropping upward surface reflections; 1,897 pair-min): beat `z = −0.53, p = 0.7320`; follow `p = 0.8830`; converge `p = 0.9220`.
   - 30 ms coincidence exclusion instead of 15 ms (2,075 pair-min): beat `z = −0.62, p = 0.7190`; follow `p = 0.3700`; converge `p = 0.8620`.
   - 8.0-sample (~24°) 3D separation instead of 5.0 (2,345 pair-min): beat `z = −1.01, p = 0.8570`; follow `p = 0.5510`; converge `p = 0.8320`.
   - Excluding all minutes ever touched by prior PRs (#29, #68, #70; 2,583 pair-min, 4,724 pace rows): beat `+5.8400` vs `+6.6309 ± 2.0033` (`z = −0.39, p = 0.6470`); follow `p = 0.3260`; converge `p = 0.9820`.

## What this does and does not rule out

- **What it retires / bounds:** A general ~2 ms single-click phase push (or >3% 10 s pace following / >1.4% convergence) between foraging sperm whales heard simultaneously on a multi-channel array does not replicate in Arctic winter foraging groups (`< 1.50 ms` empirical 95% upper bound). Together with T-1171's own sensitivity drop (`p = 0.083` without track ends, single-pair-minute dominance), T-1171's 2.2 ms lead is best treated as an unconfirmed local lead rather than a general foraging-click coupling effect.
- **What remains open:** These six encounters record high-latitude foraging males in a Norwegian fjord (median ICI `0.635–0.833 s`), not tightly cohesive tropical matrilineal social units off Hawaii (`0.528–0.611 s`). Inter-whale 3D distances are unknown on a single buoy, so a very short-range push limited to nearest neighbours within a few hundred metres could still be diluted (nearest-in-direction beat was `+4.01 ± 3.29 ms²`, `p = 0.103`). Multi-buoy 3D localization on S09's four synchronized buoys (`Rec-A..D`) or a future newly released tropical towed-array survey can test range-stratified nearest-neighbour coupling directly.
