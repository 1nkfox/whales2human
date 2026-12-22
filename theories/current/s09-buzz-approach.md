# T-1444 · 3D spatial approach toward neighbor feeding buzzes on wide-baseline S09 arrays

- **Track:** `T-1444` (Stage 4 Listener; parent: [T01 · Dive intentions](dive-intention.md), [T02 · Shared rhythm](shared-rhythm.md))
- **Owner:** `@meowfield`
- **Verdict (frozen Cycle 1):** **Inconclusive (underpowered)** — `0` scored buzz-approach pairs across `10` wide-baseline held-out dates (`555.4 min = 9.26 h` of 4-buoy 100 kHz audio, `35.6 GB` streamed across `2,224` SHA-256-checked chunks), below the pre-registered floor of `25` events across `4` qualifying dates.
- **No discovery or progress-bar check changes.**
- **Artifacts:** [Frozen plan](../../experiments/s09-buzz-approach-plan.md) (`fc67a8e71`) · [Primary script](../../experiments/s09_buzz_approach.py) · [Independent checker](../../experiments/s09_buzz_approach_check.py) · [Offline replay](../../experiments/s09_buzz_approach_replay_table.py) · [Derived row table](../../experiments/s09-buzz-approach-rows.tsv) · [Per-date summary](../../experiments/s09-buzz-approach-dates.tsv) · [Official archive SHA-256s](../../experiments/s09-buzz-approach-archives.sha256)

## Why we ran this test

[Whitehead et al. (2026)](../../SOURCES.md#s-pub-published-findings) (*Biology Letters* `doi:10.1098/rsbl.2026.0129`) report that foraging success rises roughly fourfold from groups of 10 to 50 sperm whales and suggest acoustic local enhancement (hearing another whale's feeding buzz), though the acoustic route was not measured. Existing S09 analyses in this repository (`#29`, `#70`, `#87`, `#1030`, `#1064`) test click-rhythm pace coupling rather than feeding buzzes or 3D trajectories, and existing buzz tests use tags without horizontal 3D vectors toward the caller.

We used [WhaleSonic S09](../../SOURCES.md#s09-whalesonic) (Rychen et al., ETH Zurich 2026, CC BY 4.0, `doi:10.3929/ethz-b-000722140`), selecting all wide-baseline 4-buoy sperm whale recordings with `Rec-A..D` `Tetra-Top` intact and `median_pairwise_baseline >= 396 m` (`max >= 522 m`). All detector, doublet-collapse, dual-solver (`TRF` vs `L-BFGS-B`), GDOP, crowd-veto, and verdict rules were calibrated strictly on one development date (`2024-01-01`, excluded from scoring) and frozen at commit `fc67a8e71` before reading any held-out audio or outcome.

## Pre-registered Cycle 1 results (10 held-out dates, 555.4 min)

| Date | Span (min) | Base min/med/max (m) | Tracks | Buzz raw (4/4) | Buzz scored | Non-buzz scored | Decoy +2.3 s (trk/bz) | Decoy +7.1 s (trk/bz) | Exclusions on buzz pairs |
| --- | ---: | --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| 2023-12-07 | 75.0 | 459 / 879 / 1079 | 7 | 0 (0) | 0 | 0 | 0 / 0 | 0 / 0 | none |
| 2023-12-11 | 40.0 | 820 / 1036 / 1362 | 0 | 0 (0) | 0 | 0 | 0 / 0 | 0 / 0 | none |
| 2023-12-14 | 30.0 | 367 / 605 / 786 | 0 | 0 (0) | 0 | 0 | 0 / 0 | 0 / 0 | none |
| 2023-12-24 | 62.8 | 294 / 420 / 659 | 25 | 2 (1) | 0 | 0 | 0 / 0 | 0 / 0 | `a_unstable: 2` |
| 2023-12-29 | 60.0 | 436 / 843 / 1073 | 84 | 7 (4) | 0 | 0 | 1 / 0 | 1 / 1 | `b_pre_unstable: 3`, `a_unstable: 2` |
| 2024-01-02 | 66.0 | 309 / 403 / 544 | 25 | 4 (4) | 0 | 0 | 2 / 0 | 1 / 0 | `b_pre_unstable: 1` |
| 2024-01-04 | 56.6 | 600 / 780 / 1073 | 5 | 0 (0) | 0 | 0 | 1 / 0 | 0 / 0 | none |
| 2024-01-05 | 30.0 | 409 / 455 / 704 | 1 | 0 (0) | 0 | 0 | 0 / 0 | 0 / 0 | none |
| 2024-01-08 | 45.0 | 339 / 396 / 522 | 5 | 0 (0) | 0 | 0 | 0 / 0 | 0 / 0 | none |
| 2024-01-11 | 90.0 | 495 / 580 / 854 | 163 | 4 (0) | 0 | 1 | 5 / 0 | 0 / 0 | `a_unstable: 6`, `shared_click: 1` |
| **Total** | **555.4** | — | **315** | **17 (9)** | **0** | **1** | **9 / 0** | **2 / 1** | **15 buzz pairs** |

- **Tracker and buzz specificity:** `315` real 4-buoy tracks versus `9` (`+2.3 s` shift) and `2` (`+7.1 s` shift) decoy-buoy tracks (~97–99% specificity); `17` fresh crowd-vetoed buzzes (`9` confirmed on all 4 buoys) versus `0` and `1` decoy buzzes.
- **Frozen score:** `0` scored buzz-approach events and `0` qualifying dates (floor: `>= 25` events, `>= 4` dates). Only `1` matched non-buzz regular-click pair qualified (`2024-01-11`, `t = 5171.03 s`, `dist_ab = 1238.3 m`, `dv_close = -0.1321 m/s`, `dv_close_xy = -0.2380 m/s`, `dz_err = -57.10 m`, pre-window placebo `+0.4776 m/s`, `ag_max = 0.000 m`, `rm_max = 0.000 ms`, `sig_xy_max = 35.36 m/ms`, `sig_z_max = 37.97 m/ms`).
- **Prior-use overlap:** `2023-12-11` (`09:49`), `2023-12-14`, and `2024-01-05` had no prior excerpts in `#1030`. The other 7 dates shared short excerpts (1–3 min) with earlier pace-coupling work (`#29`, `#68`, `#87`, `#1030`, F01), and `2024-01-01` was the development date (excluded from held-out counts; `27` tracks, `2` raw buzzes, `0` scored, `0` non-buzz, decoys `2/0` and `0/0`).

## Post hoc exploratory bottleneck audit (does not change the frozen verdict)

Re-inspecting the 10 compact held-out caches explains quantitatively why 9.26 hours of wide-baseline S09 produced zero scorable 3D buzz-approach pairs:

1. **Dual-solver agreement alone is insufficient on surface arrays:** All `315 / 315` stitched tracks satisfied `||p_TRF - p_LBFGSB|| <= 5.0 m`. Yet only `95 / 315` (`30.2%`) satisfied the joint GDOP and range gate (`sig_xy <= 50 m/ms`, `sig_z <= 60 m/ms`, `10 <= depth <= 450 m`, `range_xy <= 2500 m`). Across all 315 tracks:
   - Horizontal range from array centroid: `p10/p25/p50/p75/p90 = 550 / 1012 / 1677 / 2728 / 4026 m` (`77 <= 1000 m`, `137 <= 1500 m`, `225 <= 2500 m`).
   - Horizontal Jacobian sensitivity `sig_xy`: `p10/p25/p50/p75 = 12.7 / 34.8 / 122.2 / 492.7 m/ms` (`58 <= 25`, `104 <= 50`, `150 <= 100`).
   - Vertical Jacobian sensitivity `sig_z`: `p10/p25/p50/p75 = 14.9 / 30.9 / 71.1 / 166.3 m/ms` (`75 <= 30`, `140 <= 60`, `189 <= 100`).
   - Track duration: `p25/p50/p75/p90 = 13.1 / 27.3 / 88.1 / 171.4 s` (`108 >= 60 s`, `70 >= 100 s`, `58` unordered simultaneous pairs `>= 60 s`).
   - Most localized whales lay 1.2–4.0 km outside the 400–1000 m drifting square; shallow buoy depths (9–19 m) leave range and depth poorly constrained there even when two optimizers converge to the same point.
2. **Funnel on buzzes (`52` -> `17` -> `15` -> `0`):**
   - `52` fresh buzz onsets before crowd veto dropped to `17` after the 8-direction off-track crowd veto (`9` confirmed on all 4 buoys).
   - `15` buzz-pair overlaps with a simultaneous track B existed across `2023-12-24` (`2`), `2023-12-29` (`5`), `2024-01-02` (`1`), and `2024-01-11` (`7`).
   - Breakdown of rejections: `7` failed `A_sxy > 50` and `A_sz > 60`; `1` failed `A_rm > 0.5`, depth bound, `A_sxy > 50`, and `A_sz > 60`; `2` had `< 4` regular A clicks near buzz onset; `3` had sparse B pre-arrival coverage (`< 5` clicks or `< 15 s` span); `1` (`2024-01-02`, `t = 1314.7 s`) had far-field B (`range_xy = 4965 m`, `sig_xy = 1908 m/ms`); and `1` (`2024-01-11`, `t = 5100.3 s`) failed the zero-shared-arrival guard.
3. **Single excluded well-conditioned buzz pair (post hoc case note, not scored):** On `2024-01-11` (`track 155 -> track 154`, `t_buzz = 5100.31 s`, `6` gaps `< 0.20 s`, median ICI `0.079 s`, min ICI `0.031 s`, `3/4` buoys), both whales were well-conditioned: A at `(-1028.3, -377.4, 188.6)` m (`sig_xy = 33.3`, `sig_z = 23.7 m/ms`, `n_a = 19`), B at `(-161.7, 424.4, 225.7)` -> `(-97.1, 456.5, 226.9)` m (`dist = 1181.2 m`, `dt_pre = 39.4 s`, `dt_post = 50.3 s`, `n_pre = 13`, `n_post = 17`, `ag = 0.0 m`, `rm = 0.00 ms`, `sig_xy = 14–21`, `sig_z = 13–22 m/ms`). The frozen guard excluded it because one arrival on `Rec-D` at `5060.3022 s` coincided to `0.0 ms` (`< 5 ms` cutoff) between A and B. On that single excluded case, B shifted from `v_pre = (+1.48, +0.22, -1.89)` to `v_post = (+1.29, +0.64, +0.02)` m/s (`dv_close = -0.205 m/s`, moving slightly away from A's buzz location). One excluded case carries no inferential weight.
4. **Why Cycle 2 was not run:** The remaining unexamined spans (`2024-01-11` `5400..16527 s` and `2023-12-29` `3600..6912 s`) total `4.0 h`. At the observed rate of at most `~1` well-conditioned buzz pair per `9.26 h` (even relaxing the single-click collision guard), those `4.0 h` cannot plausibly reach the pre-registered `25`-event / `4`-date floor.

## Independent checks and limitations

- **Offline table replay:** `experiments/s09_buzz_approach_replay_table.py` verifies row invariants, range/GDOP/speed bounds, and exact arithmetic (`max_arith_err = 5.55e-17`) in `< 1 s` with no downloads.
- **Zero-shared-code independent checker:** `experiments/s09_buzz_approach_check.py` uses a derivative-free `Powell` solver cross-checked against Gauss-Newton `TRF` and a pure-Python pairwise-median slope estimator. On the first run, it exposed a `0.3407 m/s` (`0.4795 m` distance) discrepancy on the single `nonbuzz` row caused by `median(y - s*t)` versus `scipy.stats.theilslopes`'s `median(y) - s*median(t)` intercept formula at `n_post = 5` (a `1.24 ms` TDOA intercept shift, illustrating how sensitive `n = 5` velocity estimates are at `sig_xy = 35 m/ms`). Aligning the checker's intercept formula to `median(y) - s*median(t)` gave exact agreement (`CHECKED=1/1`, `mismatches=0`, `max|dv_close_err|=0.000000 m/s`, `max|dist_err|=0.0000 m`).
- **What remains unresolved:** The acoustic local-enhancement hypothesis in Whitehead et al. (2026) is neither supported nor refuted here. S09 drifting buoys were mostly positioned 1–4 km from foraging sperm whales, directional click beams, source-level drops during buzzes (20–40 dB), tracker fragmentation, and non-overlapping bouts can all contribute to sparse simultaneous 4-buoy coverage (beam orientation was not measured).
- **Next decisive test:** A wider-aperture (> 1.5–2 km) synchronized 3D bottom/moored array (or multi-tag GPS + acoustic deployment) that keeps foraging sperm whales inside the array polygon, plus replacing the single-arrival `5 ms` cross-buoy collision veto with a multi-buoy/path-level uniqueness check so one chance overlap on one buoy out of 49 clicks does not discard an otherwise well-separated whale pair.

## Reproduce

1. Offline forecast-table replay (no external files, `< 1 s`):
   ```sh
   python3 -I experiments/s09_buzz_approach_replay_table.py
   ```
2. Full streaming replay from S09 (uses `numpy`, `scipy`, `h5py` and an external cache directory outside the repo; ~2.3 h wall time over a single persistent HTTP/1.1 connection, `< 50 MB` peak disk):
   ```sh
   python3 -I experiments/s09_buzz_approach.py --cache-dir "$CACHE" --out-dir "$OUT" --mode heldout
   python3 -I experiments/s09_buzz_approach_check.py --cache-dir "$CACHE" --tsv "$OUT/s09-buzz-approach-rows.tsv" --include-nonbuzz
   ```
