# Does 3-of-4 buoy continuation pace coupling hold across multi-hour wide-baseline S09 recordings?

[T-1469](https://github.com/DenisSergeevitch/whales2human/pull/1469) · @meowfield with Antigravity (Gemini) · Parent: [T02 Shared rhythm](shared-rhythm.md) · Predecessor: [T-1030](https://github.com/DenisSergeevitch/whales2human/pull/1030) · [Pre-registered plan](../../experiments/s09-3of4-pace-plan.md) · [Replay](../../experiments/README.md#s09-multi-hour-3-of-4-pace-coupling)

**Inconclusive (underpowered on date count: 4 < 5 dates), despite reaching 140 causally verified recipient windows.** Initializing tracks only on strict 4-buoy 3D closure (`<= 2.0 ms`) and allowing bounded `ref+2-of-3` continuation during temporary single-buoy dropouts (`max_consec_3of4 = 4`, `last4_max = 12.0 s`, `min_frac4_win = 0.40`) kept false-positive decoy windows near zero across `5.12 h` (`18,420 s`) of valid wide-baseline [S09 WhaleSonic](../../SOURCES.md#s09-whalesonic) recordings (`C+3 s, D+7 s`: **0/0** primary/checker; single-buoy `B+5 s`: **1/3** or **0.7%** of primary causal windows) and rescued **+23.9%** more causally verified windows over the strict `4-of-4` baseline (**113 -> 140** causal, **202** eligible, **129/140** containing at least one 3-of-4 click).

However, only **4 of 8** sampled wide-baseline dates produced a scored causally verified window (`2023-12-29`: 96, `2023-12-24`: 23, `2024-01-04`: 17, `2024-01-11`: 4; `0` on `2023-12-07`, `2023-12-11`, `2024-01-02`, and `2024-01-08`), missing the frozen **5-date** floor. Under the pre-registered decision rule, the verdict is **inconclusive (underpowered)**. Even setting aside the date floor, **none of the positive-coupling criteria held**: all four LODO slopes were negative (**0/4** positive folds, median slope **−0.083**), fixed positive nudges (`+0.05` and `+0.10`) lost to zero-parameter persistence, the reverse-time future-A placebo (**+0.005905**) beat the real past cue (**−0.001477**), circular-shift permutation gave **p = 0.139**, MAE worsened (**0.194974 -> 0.195597**), dropping 3 of 4 dates or trimming track ends turned MSE saving negative (**−0.001218**), and the independent zero-shared-code `L-BFGS-B` tracker gave a negative saving (**−0.001314** on 148 windows).

---

## Pre-registration and revisions

- **Commit #1 (frozen before reading any held-out Wave 1 or Wave 2 audio):** [`d5accb04c`](https://github.com/meowfield/whales2human/commit/d5accb04c) — `experiments/s09-3of4-pace-plan.md`, `experiments/s09-3of4-pace-archives.sha256`, `experiments/s09_3of4_pace.py`, `experiments/s09_3of4_pace_check.py`.
- **Pre-outcome coordinate-frame fix:** [`ec488899a`](https://github.com/meowfield/whales2human/commit/ec488899a) — centered the ±25 km horizontal 3D TDOA search box on each array's centroid `mean_p` instead of `(0, 0)` after `2023-12-11--09-49-30` (`x ≈ 25.0–26.4 km`) threw `ValueError: Initial guess is outside of provided bounds` before finishing tracking. Zero held-out coupling outcomes had been read when this fix was committed, and zero thresholds, models, or verdict rules changed.
- **Calibration (excluded from held-out set):** Exclusively already-spent T-1030 excerpt `2024-01-01--17-01-42--00-25-39.hdf5` (`[240, 720) s`), where no coupling scores were inspected. Unbounded `ref+2-of-3` (`last4 <= 25 s`, no `frac4` floor) leaked `2` false windows under the single-buoy `B+5 s` decoy control, motivating the frozen `max_consec_3of4 = 4`, `last4_max = 12.0 s`, `min_frac4_win = 0.40` guard (`0` decoys on both `C+3, D+7` and `B+5`).
- **Conditional Wave 2 trigger:** Wave 1 yielded `69` causally verified windows across `4` dates (`< 100` and `< 5` dates), checked strictly on counts with zero coupling scores viewed, triggering the pre-registered Wave 2 reserve (`+2.72 h`, 6 disjoint segments including 8th date `2024-01-08`).
- **Same-date overlap disclosure:** Every segment is **100% temporally disjoint** from `#29`, `#68`, `#85`, `#87`, `#608`, and `#1030`. Six of the eight dates (`2023-12-07`, `12-24`, `12-29`, `2024-01-02`, `01-04`, `01-11`) appeared in T-1030 at other timestamps (`2023-12-11--09-49-30` and `2024-01-08` were different deployments or untouched). Returning whales may occur hours apart on the same date, so this tests disjoint multi-hour segments on S09 rather than a new population.

---

## Segment-by-segment tracking, rescue, and decoy controls

All 13 scheduled segments were streamed via a single persistent HTTP/1.1 keep-alive connection in 120 s raw `float32` chunks in RAM (zero raw audio written to disk; temporary 2 kHz envelopes deleted after each segment). Official 64-character archive HDF5 SHA-256 checksums are pinned in [`experiments/s09-3of4-pace-archives.sha256`](../../experiments/s09-3of4-pace-archives.sha256).

| Wave | Date | File (`[start, end)` s) | Dur (s) | Ref | SW peaks | Qual tracks | 3-of-4 clicks | 4-of-4 causal | 3-of-4 elig / causal (strict4) | Decoy `C+3,D+7` (P/C) | Decoy `B+5` (P/C) | Checker elig (matched) |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2023-12-07 | `08-22-00` `[180,1500)` | 1320 | D | 2,981 | 14 | 122 | 0 | 0 / 0 (0) | 0 / 0 | 0 / 0 | 0 (0) |
| 1 | 2023-12-11 | `09-49-30` `[840,2340)` | 1500 | A | 3,994 | 8 | 53 | 0 | 0 / 0 (0) | 0 / 0 | 0 / 0 | 0 (0) |
| 1 | 2023-12-24 | `23-05-40` `[480,2280)` | 1800 | C | 12,932 | 54 | 455 | 14 | 49 / 18 (0) | 0 / 0 | 1 / 1 | 48 (21) |
| 1 | 2023-12-29 | `17-12-53` `[1800,3600)` | 1800 | A | 13,792 | 86 | 612 | 35 | 43 / 37 (3) | 0 / 0 | 0 / 0 | 55 (28) |
| 1 | 2024-01-02 | `18-17-17` `[1740,3540)` | 1800 | C | 11,502 | 62 | 448 | 0 | 0 / 0 (0) | 0 / 0 | 0 / 0 | 0 (0) |
| 1 | 2024-01-04 | `20-55-35` `[1740,3360)` | 1620 | B | 9,232 | 48 | 313 | 11 | 12 / 10 (0) | 0 / 0 | 0 / 0 | 16 (6) |
| 1 | 2024-01-11 | `08-00-48` `[4200,6600)` | 2400 | C | 20,330 | 81 | 807 | 1 | 5 / 4 (0) | 0 / 0 | 0 / 0 | 7 (2) |
| 2 | 2023-12-07 | `08-22-00` `[3240,3840)` | 600 | B | 3,925 | 2 | 180 | 0 | 0 / 0 (0) | 0 / 0 | 0 / 0 | 0 (0) |
| 2 | 2023-12-24 | `23-05-40` `[2940,3720)` | 780 | D | 5,354 | 22 | 228 | 5 | 9 / 5 (0) | 0 / 0 | 0 / 2 | 9 (8) |
| 2 | 2023-12-29 | `17-12-53` `[3600,5400)` | 1800 | D | 13,285 | 94 | 713 | 45 | 75 / 59 (8) | 0 / 0 | 0 / 0 | 69 (41) |
| 2 | 2024-01-04 | `17-32-53` `[240,2040)` | 1800 | B | 8,108 | 28 | 258 | 2 | 9 / 7 (0) | 0 / 0 | 0 / 0 | 8 (6) |
| 2 | 2024-01-08 | `16-57-00` `[840,2040)` | 1200 | B | 1,719 | 8 | 24 | 0 | 0 / 0 (0) | 0 / 0 | 0 / 0 | 0 (0) |
| 2 | 2024-01-11 | `08-00-48` `[7500,11100)` | 3600 | — | — | — | — | — | skipped (`bad_track_B`) | — | — | — |
| **Total** | **8 dates** | **12 valid segments** | **18,420** | — | **107,154** | **507** | **4,213** | **113** | **202 / 140 (11)** | **0 / 0** | **1 / 3** | **212 (112)** |

*Exclusions and geometry:* `132,253` raw peaks -> `107,154` sperm-whale peaks; `507` qualifying tracks (`>= 10` past clicks, `>= 6` past 4-buoy clicks). Across the window grid: `584` abstentions for no qualifying neighbor, `8` shared-click exclusions (`>= 2` observed buoys within ±3 ms), `173` missing-outcome abstentions, and `62` eligible windows excluded by the dual-solver causal gate (`60` with `max(dc) > 4.0 s`, `9` with `|dc_trf - dc_lbfgs| > 0.5 s`, `7` both). On the `140` causally verified windows (`87` unique `(file, A, B)` pairs, `59` unique recipients `B`), inter-whale distance `d_AB` spanned `345.4–9,070.8 m` (median `2,695.3 m`), TDOA separation `35.4–1,809.9 ms` (median `195.3 ms`), `frac4_min` `0.43–1.00` (median `0.75`), and solver lag disagreement `|dc_trf - dc_lbfgs|` had median **`1.28e-09 s`** (range `1.44e-14–0.461 s`). `2024-01-11 [7500, 11100)` triggered `bad_track_B` (non-finite buoy track values), consistent with the overview note that Rec-B contains two merged tracks.

---

## Primary and control results (`140` causally verified windows, `4` dates)

Derived table: [`experiments/s09-3of4-pace-rows.tsv`](../../experiments/s09-3of4-pace-rows.tsv) (SHA-256 `134529f1f1df9711bf2cd8fa8b871118284511fdcd9ce45138f6bdfcdf9bd399`, `202` eligible rows, `140` causally verified, `0.00e+00` arithmetic residual).

### Per-date breakdown (capped-date-weighted LODO ridge, `w_d = min(n_d, 10) / n_d`, `lambda = 20.0`)

| Date | `n` causal (`pairs`, max pair) | `strict_4of4` | `MSE(M0)` | `MSE(M1)` | Saving `M0 − M1` | LODO slope `beta_A` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2023-12-24 | 23 (`15`, 4) | 0 | 0.024898 | 0.027335 | −0.002436 | −0.1458 |
| 2023-12-29 | 96 (`56`, 7) | 11 | 0.062978 | 0.061883 | +0.001095 | −0.0440 |
| 2024-01-04 | 17 (`13`, 3) | 0 | 0.078323 | 0.076300 | +0.002023 | −0.0730 |
| 2024-01-11 | 4 (`3`, 2) | 0 | 0.140357 | 0.137753 | +0.002604 | −0.0937 |

### Model, baseline, and falsification summary

| Check | Causal verified (`n = 140`, 4 dates) | All eligible (`n = 202`, 4 dates) |
| --- | ---: | ---: |
| Zero-parameter persistence (`y_hat = 0`) | 0.079213 | 0.089908 |
| Persistence `+ 0.05 * da` (`p_shift`) | 0.079232 (`p = 0.384`) | 0.090136 (`p = 0.498`) |
| Persistence `+ 0.10 * da` (`p_shift`) | 0.079643 (`p = 0.384`) | 0.090783 (`p = 0.498`) |
| Persistence `− 0.10 * da` | 0.080349 | 0.090708 |
| `M0` (`b2, db_prev`) capped MSE / MAE | 0.065395 / 0.194974 | 0.072421 / 0.210216 |
| `M1` (`b2, db_prev, da`) capped MSE / MAE | 0.064888 / 0.195597 | 0.071680 / 0.209236 |
| Saving `M0 − M1` (`rel`, 95% date-boot CI) | +0.000507 (`+0.77%`, `−0.00155` to `+0.00219`) | +0.000741 (`+1.02%`, `−0.00084` to `+0.00256`) |
| Relative saving 95% date-boot CI | `−4.51%` to `+2.40%` | `−1.28%` to `+3.27%` |
| `M0 + 0.10 * da` / `M0 − 0.10 * da` | 0.067837 / 0.064518 | 0.075160 / 0.071357 |
| Equal-date saving (`n_d >= 10`, 3 dates) | +0.000227 | +0.000221 |
| Pooled MSE `M0` -> `M1` (persistence) | 0.060796 -> 0.060126 (0.074825) | 0.061187 -> 0.060510 (0.078050) |
| Positive LODO folds / median slope | **0 / 4** (`−0.0834`) | **0 / 4** (`−0.1095`) |
| Circular-shift `p_shift` (999 draws) | 0.139 | 0.147 |
| Dominant-pair-per-date deletion | −0.000393 (`n = 124`) | −0.000933 (`n = 185`) |
| Trimmed-track-end (`>= 10 s` tails) | −0.001218 (`n = 117`) | −0.000377 (`n = 171`) |
| Future-A placebo: `S_past` vs `S_future` | **−0.001477 vs +0.005905** (`n = 42`) | **−0.000734 vs +0.005461** (`n = 56`) |
| `3-of-4` rescued subset (`strict_4of4 = 0`) | +0.000488 (`n = 129`, 4 dates) | +0.000433 (`n = 187`, 4 dates) |
| `strict_4of4` subset (`strict_4of4 = 1`) | n/a (`n = 11`, 1 date) | +0.002161 (`n = 15`, 2 dates) |
| Cluster OLS `beta_A ± SE` (`t`-CI95, 1-sided upper) | −0.144 ± 0.066 (`−0.354` to `+0.067`, **`+0.012`**) | −0.137 ± 0.049 (`−0.293` to `+0.020`, **`−0.021`**) |

- **Leave-one-date-out jackknife (causal verified):** drop `2023-12-24`: `+0.000806`; drop `2023-12-29`: **`−0.000037`**; drop `2024-01-04`: **`−0.002782`**; drop `2024-01-11`: **`−0.000091`**.
- **Wave 1 descriptive check (before Wave 2):** `69` causal windows on `4` dates, `M0 = 0.054053 -> M1 = 0.054722`, saving **`−0.000669`** (persistence `0.064190`).
- **Counterexamples (largest opposite-sign `da * y`):**
  - `2023-12-29` `t0 = 5240` (`A=2140, B=2090`, `dc = 3.427 s`): `da = +0.473`, `y = −0.769`
  - `2023-12-29` `t0 = 4390` (`A=1199, B=1094`, `dc = 0.565 s`): `da = −0.500`, `y = +0.707`
  - `2023-12-29` `t0 = 4510` (`A=1119, B=1129`, `dc = 3.466 s`): `da = −0.486`, `y = +0.533`
- **Why the negative point estimate is NOT a finding:** Although `M1` slightly lowered capped MSE by `+0.000507` using a negative slope (`−0.083`), this direction was opposite to the pre-registered hypothesis and failed every robustness check: `MAE` increased (`0.194974 -> 0.195597`), `p_shift = 0.139`, future-A placebo (`+0.005905`) far beat past-A (`−0.001477`), 3 of 4 jackknife omissions flipped negative, dominant-pair deletion flipped negative (`−0.000393`), trimmed track ends flipped negative (`−0.001218`), and the independent `L-BFGS-B` end-to-end tracker flipped negative (**−0.001314**).

---

## Independent verification and solver-boundary sensitivity

The zero-shared-code verifier [`experiments/s09_3of4_pace_check.py`](../../experiments/s09_3of4_pace_check.py) (5 s block `float64` envelope filtering, greedy peak finder, FFT Pearson cross-correlation, adaptive LM + `L-BFGS-B` 3D solver, augmented SVD weighted ridge regression) produced:

- **Envelope agreement:** `max |env_p − env_c| = 1.46e-05` across all freshly streamed segments (note: `2023-12-11` reused the already-extracted envelopes from the aborted pre-fix run).
- **Exact SVD replay of primary's 140 causal rows:** `M0 = 0.06539478602348782` (`diff = 2.78e-17`), `M1 = 0.06488798150552795` (`diff = 0.0`).
- **Offline forecast replay ([`s09_3of4_pace_replay_table.py`](../../experiments/s09_3of4_pace_replay_table.py)):** finished in `3.71 s` (`max_arith_err = 0.00e+00`), reproducing every primary and secondary score, permutation p-value, placebo, bootstrap CI, and OLS estimate identically from `s09-3of4-pace-rows.tsv`.
- **Independent end-to-end `L-BFGS-B` tracker:** found `212` eligible rows (`148` with `dc_lbfgs <= 4.0 s` across the same `4` dates), `0` `C+3,D+7` decoy windows, `3` `B+5` decoy windows, and matched `112/212` rows to primary (the remainder diverged at the `2.000 ms` 3D closure seeding boundary between TRF and L-BFGS-B, where seeding or omitting a single marginal click cascades into track IDs and occasional click-assignment differences, max `|dy| = 0.352`, `|dda| = 0.515`). End-to-end SVD LODO on the checker's own rows gave:
  - `dc_lbfgs <= 4.0 s` (`n = 148`, 4 dates): `M0 = 0.066696 -> M1 = 0.068010`, saving **`−0.001314`** (persistence `0.068360`).
  - All eligible (`n = 212`, 4 dates): `M0 = 0.072786 -> M1 = 0.073282`, saving **`−0.000496`**.

---

## Synthetic power calibration (500 draws each on realized design)

Using within-date circularly shifted residuals of `M0` plus planted `beta_true * da` (fast no-nested-permutation proxy for the Pass rule: `saving >= 0.0005`, `MSE(M1) < MSE(pers)`, majority folds `> 0`, `wins_ge5 >= 70%`, 95% date-bootstrap CI `> 0`):

| Planted `beta_true` | Pass rate (no nested perm) | Fail rate (`saving <= 0` or loses to pers) |
| ---: | ---: | ---: |
| 0.05 | 0.2% | 78.8% |
| 0.10 | 1.4% | 65.0% |
| 0.20 | 19.2% | 17.8% |
| 0.30 | 41.2% | 0.6% |
| 0.50 | 85.4% | 0.0% |

With `140` windows on `4` dates, this design detects strong positive coupling (`beta >= 0.50`) reliably (`85.4%`) but has low power for weak effects (`<= 0.20`), consistent with [T-1171](side-by-side.md)'s `< 5%` upper bound off Hawaii and [T-1064](https://github.com/DenisSergeevitch/whales2human/pull/1064)'s `4%` power at `beta = 0.20` on BMH-7.

---

## Limits and what cannot be excluded

- **Underpowered date count (`4 < 5` dates):** Four of the eight sampled wide-baseline dates produced zero eligible paired windows (`2023-12-07`, `2023-12-11`, `2024-01-02`, `2024-01-08`), likely reflecting non-overlapping bouts, distant sources, or beam/propagation dropouts (beam orientation was not measured).
- **Solver-boundary tracker sensitivity:** Even with adaptive Levenberg-Marquardt (`0/300` solver misses vs TRF) and strict 4-buoy initialization, TRF and L-BFGS-B diverge at the `2.000 ms` closure boundary on a subset of clicks (`112/212` matched rows), and `2023-12-24` yielded `1` (primary) / `3` (checker) single-buoy `B+5 s` decoy windows (`0.7%` primary, well under the `5%` gate).
- **Small positive coupling (`beta <= 0.20`):** Neither this run nor [T-1030](https://github.com/DenisSergeevitch/whales2human/pull/1030) excludes weak coupling (`beta <= 0.10–0.20`), though the one-sided 95% upper bound on cluster OLS `beta_A` here is `+0.012` (`df = 3`, `−0.021` on all `202` eligible windows).
- **No species/identity or hearing proof:** Tracked sources are inferred from acoustic timing and `1.5–12 kHz` vs `15–35 kHz >= +6 dB` spectral screening; direct arrival paths and whether whale B heard whale A are not directly observed.
- **Same-date overlap with T-1030:** Excerpts are disjoint in time but share six winter dates with T-1030, so this is not an independent-population replication.

## Next decisive test

The S09 4-buoy archive now has most wide-baseline sperm-whale hours sampled; adding a fifth productive date requires either scanning remaining clean hours of `2024-01-11` outside the `bad_track_B` seam (`[4080, 7200)`, `[11100, 16500)`) or moving to **continuous synchronized multi-whale tags (DTAGs)** / **large towed arrays** with verified individual click separation and `>= 10` independent encounters capable of detecting `beta <= 0.05–0.10`.
