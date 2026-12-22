# T-1444 · 3D spatial approach toward neighbor feeding buzzes on wide-baseline S09 arrays

- **Track:** `T-1444` (Stage 4 Listener; parent: [T01 · Dive intentions](dive-intention.md), [T02 · Shared rhythm](shared-rhythm.md))
- **Owner:** `@meowfield`
- **Verdict (frozen Cycle 1):** **Inconclusive (underpowered)** — `0` scored buzz-approach pairs across `10` wide-baseline held-out dates (`555.4 min = 9.26 h` of 4-buoy 100 kHz audio, `35.6 GB` streamed across `2,224` locally SHA-256-hashed chunks), below the pre-registered floor of `25` events across `4` qualifying dates.
- **No discovery or progress-bar check changes.**
- **Artifacts:** [Frozen plan & post-review addendum](../../experiments/s09-buzz-approach-plan.md) (`fc67a8e71`) · [Primary script](../../experiments/s09_buzz_approach.py) · [Independent checker](../../experiments/s09_buzz_approach_check.py) · [Offline replay](../../experiments/s09_buzz_approach_replay_table.py) · [Derived row table](../../experiments/s09-buzz-approach-rows.tsv) · [Per-date summary](../../experiments/s09-buzz-approach-dates.tsv) · [17 buzz candidates](../../experiments/s09-buzz-candidates.tsv) · [15 rejected buzz pairs](../../experiments/s09-buzz-rejected-pairs.tsv) · [Official archive SHA-256s](../../experiments/s09-buzz-approach-archives.sha256)

## Why we ran this test

[Whitehead et al. (2026)](../../SOURCES.md#s-pub-published-findings) (*Biology Letters* `doi:10.1098/rsbl.2026.0129`) report that foraging success rises roughly fourfold from groups of 10 to 50 sperm whales and suggest acoustic local enhancement (hearing another whale's feeding buzz), though the acoustic route was not measured. Existing S09 analyses in this repository (`#29`, `#68`, `#70`, `#85`, `#87`, `#1030`, `#1064`) tested click-rhythm pace coupling or single-buoy surface-echo paths rather than feeding buzzes or 3D approach trajectories, and existing buzz tests use tags without horizontal 3D vectors toward the caller.

We used [WhaleSonic S09](../../SOURCES.md#s09-whalesonic) (Rychen et al., ETH Zurich 2026, CC BY 4.0, `doi:10.3929/ethz-b-000722140`), selecting all wide-baseline 4-buoy sperm whale recordings with `Rec-A..D` `Tetra-Top` intact and `median_pairwise_baseline >= 396 m` (`max >= 522 m`). All detector, doublet-collapse, dual-solver (`TRF` vs `L-BFGS-B`), GDOP, crowd-veto, and verdict rules were calibrated strictly on one development date (`2024-01-01`, excluded from scoring) and frozen at commit `fc67a8e71` before reading any held-out audio or outcome. The frozen primary script (`experiments/s09_buzz_approach.py`) has not been modified since `fc67a8e71`.

## Pre-registered Cycle 1 results (10 held-out dates, 555.4 min)

| Date | Span (min) | Base min/med/max (m) | Track fragments | Buzz raw (4/4) | Buzz scored | Non-buzz scored | Decoy +2.3 s (trk/bz) | Decoy +7.1 s (trk/bz) | Exclusions on buzz pairs |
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

- **Tracker and buzz specificity:** `315` real 4-buoy track fragments versus `9` (`+2.3 s` shift) and `2` (`+7.1 s` shift) decoy-buoy tracks; `17` fresh crowd-vetoed buzzes (`9` confirmed on all 4 buoys; note `B05` and `B06` on `2023-12-29` at `1030.81 s` are the same acoustic buzz attached to two fragmented tracks `26` and `27`) versus `0` and `1` decoy buzzes.
- **Frozen score:** `0` scored buzz-approach events and `0` qualifying dates (floor: `>= 25` events, `>= 4` dates). Only `1` matched non-buzz regular-click pair qualified (`2024-01-11`, `track 155 -> 154`, `t = 5171.03 s`, `dist_ab = 1238.3 m`, `dv_close = -0.1321 m/s`, `dv_close_xy = -0.2380 m/s`, `dz_err = -57.10 m`, pre-window placebo `+0.4776 m/s`, `ag_max = 0.000 m`, `rm_max = 0.000 ms`, `sig_xy_max = 35.36 m/ms`, `sig_z_max = 37.97 m/ms`, `n_post = 5`). That single control row illustrates the velocity noise: B's inferred 3D velocity turns **`139.4°`** (`121.2°` horizontal) from `v_pre = (+1.94, -0.93, -1.93) m/s` (`2.89 m/s`) to `v_post = (-0.18, +1.82, +2.16) m/s` (`2.83 m/s`).
- **Prior-use overlap (including `#85`):** No date in this 10-date split was untouched by prior S09 work in this repository. `#85` ([experiments/pulse-path.md](../../experiments/pulse-path.md), manifests `pulse_path.sha256`, `pulse_direction.sha256`, `pulse_early.sha256`) used the first `180 s` of `8` exact files in this study — the development file `2024-01-01--17-01-42` (`Rec-B, D`) plus `7` held-out files (`2023-12-07`, `2023-12-24`, `2023-12-29`, `2024-01-02`, `2024-01-05`, `2024-01-08`, `2024-01-11`) — and separate files on the remaining `3` dates (`2023-12-11--22-17-30`, `2023-12-14--01-07-10`, `2024-01-04--17-32-53`). Earlier pace-coupling work (`#29`, `#68`, `#87`, `#1030`, F01) also used short `1–3 min` excerpts on `7` held-out dates plus dev `2024-01-01` (`27` track fragments, `2` raw buzzes, `0` scored, `0` non-buzz, decoys `2/0` and `0/0`).

## Post hoc exploratory bottleneck audit (does not change the frozen verdict)

Re-inspecting the held-out caches explains quantitatively why 9.26 hours of wide-baseline S09 produced zero scorable 3D buzz-approach pairs:

1. **Poor 3D position precision drives most track-fragment failures:** All `315 / 315` stitched track fragments satisfied dual-solver agreement `||p_TRF - p_LBFGSB|| <= 5.0 m`, yet only `95 / 315` (`30.2%`) passed the joint GDOP and range gate (`sig_xy <= 50 m/ms`, `sig_z <= 60 m/ms`, `10 <= depth <= 450 m`, `range_xy <= 2500 m`). Across all `315` track fragments (not individual whales):
   - Horizontal range **from the array centre**: `p10/p25/p50/p75/p90 = 550 / 1,012 / 1,677 / 2,728 / 4,026 m` (`77 <= 1,000 m`, `137 <= 1,500 m`, `225 <= 2,500 m`; only `90 / 315` (`28.6%`) exceed `2,500 m`).
   - Horizontal Jacobian sensitivity `sig_xy`: `p10/p25/p50/p75 = 12.7 / 34.8 / 122.2 / 492.7 m/ms` (`58 <= 25`, `104 <= 50`, `150 <= 100`; `211 / 315` (`67.0%`) fail `sig_xy <= 50 m/ms`).
   - Vertical Jacobian sensitivity `sig_z`: `p10/p25/p50/p75 = 14.9 / 30.9 / 71.1 / 166.3 m/ms` (`75 <= 30`, `140 <= 60`, `189 <= 100`; `175 / 315` (`55.6%`) fail `sig_z <= 60 m/ms`).
   - Track-fragment duration: `p25/p50/p75/p90 = 13.1 / 27.3 / 88.1 / 171.4 s` (`108 >= 60 s`, `70 >= 100 s`, `58` unordered simultaneous pairs `>= 60 s`).
   - Most failures therefore stem from **poor position precision** on the shallow (`9–19 m` depth), `400–1,000 m` drifting surface square rather than simply from exceeding `2,500 m` — and that poor position precision also makes the estimated ranges themselves uncertain even when two optimizers converge to the same point.
2. **Funnel on buzzes (`52` -> `17` -> `15` -> `0`), fully tabulated:** Every one of the `17` crowd-vetoed buzzes and `15` rejected pairs is committed with its four arrival times, local array-relative buoy coordinates, baselines, and exact gate values in [s09-buzz-candidates.tsv](../../experiments/s09-buzz-candidates.tsv) and [s09-buzz-rejected-pairs.tsv](../../experiments/s09-buzz-rejected-pairs.tsv):
   - `52` fresh buzz onsets before crowd veto dropped to `17` after the 8-direction off-track crowd veto (`9` confirmed on all 4 buoys: `B01`, `B03`, `B05`, `B06`, `B07`, `B10–B13`).
   - `15` buzz-pair overlaps with a simultaneous track B existed across `2023-12-24` (`P01–P02`), `2023-12-29` (`P03–P07`), `2024-01-02` (`P08`), and `2024-01-11` (`P09–P15`).
   - Breakdown by primary rejection stage (with full multi-gate failures recorded in `all_failed_gates`): `10` failed at `a_unstable` — `7` (`P06, P07, P10–P14`) failed `A_sig_xy > 50` and `A_sig_z > 60`, `1` (`P01`) failed `A_resid = 7.25 ms > 0.5`, `A_z = 2.0 m`, `A_sig_xy = 334.1`, and `A_sig_z = 218.8`, and `2` (`P02` with `n_a = 3`, `P09` with `n_a = 1`) failed `n_a < 4` plus GDOP/range gates; `4` failed at `b_pre_unstable` — `3` (`P03, P04` with `n_b_pre = 3, span = 2.81 s`, `sig_xy = 52.3`, and `P05` with `n_b_pre = 5, span = 12.35 s < 15 s`) had sparse B pre-arrival coverage, and `1` (`P08`, `2024-01-02`, `t = 1314.69 s`) had far-field B (`B_pre_range_xy = 5,200.2 m`, `B_pre_sig_xy = 1,956.2 m/ms`, `dist_ab = 4,963.3 m`, also `shared_click` on `Rec-A`); and `1` (`P15`, `2024-01-11`, `t = 5100.31 s`) failed only the zero-shared-arrival guard.
3. **Single excluded well-conditioned buzz pair (post hoc case note, not scored):** On `2024-01-11` (`P15` / `B17`, `track 155 -> track 154`, `t_buzz = 5100.31 s`, `6` gaps `< 0.20 s`, median ICI `0.079 s`, min ICI `0.031 s`, `3/4` buoys), both anchors were well-conditioned: A at `(-1028.3, -377.4, 188.6)` m (`sig_xy = 33.3`, `sig_z = 23.7 m/ms`, `n_a = 19`), B pre at `z = 225.7 m` (`sig_xy = 13.6`, `sig_z = 13.0 m/ms`, `dist_ab = 1181.2 m`, `n_pre = 13`, `n_post = 17`). The frozen guard excluded it because one arrival on `Rec-D` at `5060.302230 s` coincided to `0.00 ms` (`< 5 ms` cutoff) between A and B. On that single excluded case, B shifted from `v_pre = (+1.48, +0.22, -1.89)` to `v_post = (+1.29, +0.64, +0.02)` m/s (`dv_close = -0.205 m/s`, moving slightly away from A's buzz location). One excluded case carries no inferential weight.
4. **Why Cycle 2 was not run:** The remaining unexamined spans (`2024-01-11` `5400..16527 s` and `2023-12-29` `3600..6912 s`) total `4.0 h`. At the observed rate of at most `~1` well-conditioned buzz pair per `9.26 h` (even relaxing the single-click collision guard), those `4.0 h` cannot plausibly reach a powered support floor.

## Design limitations and plan-vs-script audit (post-review)

Review of PR #1444 identified design flaws and script-vs-plan departures in the frozen Cycle 1 setup. None of them alters the `0` scored buzz-approach pairs or the `INCONCLUSIVE (underpowered)` verdict, and all are documented here (and in the [post-review addendum](../../experiments/s09-buzz-approach-plan.md#post-review-disclosure-addendum-2026-12-22)) so any future cycle fixes them before opening new data:

1. **Four dates cannot reach `p <= 0.05`:** The smallest exact one-sided date sign-flip `p`-value with `4` qualifying dates is `1 / 16 = 0.0625 > 0.05`. Reaching `p <= 0.05` requires at least `5` qualifying dates (`1 / 32 = 0.03125`).
2. **Uncalibrated event floor and listener multiplicity:** The `25`-event floor was not calibrated by a power calculation and counted `(caller A, listener B)` pairs rather than distinct buzzes (one buzz with three listeners counted as three events). With ~`15 m` anchor error over `40 s` windows (~`0.9 m/s` per-event noise), `25` independent events at a true `+0.10 m/s` shift still yield a negative sample mean ~`29%` of the time (which the frozen rule would call `FAILED`).
3. **Frozen script (`s09_buzz_approach.py`) departures from the plan text:**
   - *Shifted-time null (`lines 919–938`):* draws up to `100` random shifts per buzz event reseeded per date (not `1,000` with seed `20261222`) and passes the shifted time `t_q` into `evaluate_pair_window`, which shifts A's position `p_A` as well rather than holding `p_A_buzz` fixed.
   - *Non-buzz controls (`lines 896, 1175`):* excludes only `all_buzzes` (buzzes surviving quietness and crowd veto), so crowd-vetoed or quietness-rejected buzzes can enter the non-buzz control pool; and `line 1175` averages non-buzz controls over all dates rather than matching the exact pairs and dates of scored buzzes.
   - *Sensitivity subsets:* the four pre-registered sensitivity subsets are computed in `s09_buzz_approach_replay_table.py` rather than scored inside `s09_buzz_approach.py`.
   - *Decoy stopping rate:* decoy-buoy counts (`+2.3 s`, `+7.1 s`) were logged without a pre-registered stopping rate.
   - *Chunk hashing:* `s09_buzz_approach.py` hashes each decoded audio chunk locally with SHA-256 (`chunks.sha256`) but compares those chunk digests against nothing external; only the full HDF5 archive digests in `s09-buzz-approach-archives.sha256` match S09's official `SHA256SUMS.txt`.

## Independent checks and limitations

- **Pure-stdlib offline table replay (`< 1 s`):** `experiments/s09_buzz_approach_replay_table.py` verifies `s09-buzz-approach-rows.tsv` invariants and arithmetic (`Rows verified: total=1 buzz=0 nonbuzz=1 max_arith_err=5.55e-17`, `REPLAY VERDICT: INCONCLUSIVE (underpowered)`), plus cross-table consistency across `s09-buzz-approach-dates.tsv`, `s09-buzz-candidates.tsv` (`17` buzzes, `9` at `4/4`), and `s09-buzz-rejected-pairs.tsv` (`15` rejected pairs, `0` passing).
- **Offline independent 3D TDOA/GDOP re-solve (`< 1 s`, zero shared code):** `experiments/s09_buzz_approach_check.py --mode offline` re-solves every anchor in all `17` buzzes and `15` rejected pairs directly from their committed four arrival times, local buoy coordinates, and `c_med` using derivative-free `Powell` cross-checked against Gauss-Newton `TRF` and a finite-difference Jacobian. It confirms `15/15` rejected pairs (`passing_buzz_pairs=0`), with non-singular max solve differences `|dz| = 0.1786 m`, `|drange_xy| = 0.8348 m`, `|dsig_xy| = 5.7417 m/ms`, `|dsig_z| = 1.8306 m/ms` (and both solvers confirm `sig > 10^4 m/ms` on the `2` caustic anchors `B08` and `P01_B`).
- **Full-cache independent buzz + crowd-veto + pair check:** Running `s09_buzz_approach_check.py --mode full-cache` across the `4` buzz-bearing dates (`2023-12-24`, `2023-12-29`, `2024-01-02`, `2024-01-11`) with an independent tracker, independent symmetric buzz detector, independent 8-offset crowd veto, Powell+TRF solver, and pure-Python pairwise-median Theil-Sen reproduces `17` buzzes (`9` at `4/4`), `15` rejected pairs (`0` passing), and matches the `1` control row (`dv_close = -0.132137 m/s`, `err = 0.000000 m/s`, `dist = 1238.3255 m`, `err = 0.0000 m`, `turn_3d = 139.44°`). Earlier during development, the checker also caught a `0.3407 m/s` discrepancy between `median(y - s*t)` and SciPy's `median(y) - s*median(t)` intercept formula at `n_post = 5`.
- **Direct raw-audio independent check from S09 HDF5 (zero primary-script cache):** `s09_buzz_approach_check.py --mode raw-audio` streams `2,978.8 MB` across `13` merged `[t - 90 s, t + 90 s]` windows (`44.4 min`) directly from S09 and runs a completely separate zero-phase FFT bandpass (`3–22 kHz`), cumulative-sum RMS envelope, greedy local-max peak finder, 4-buoy tracker, symmetric buzz detector with 8-offset crowd veto, and pair-gate verifier. It independently re-detects `9/17` distinct buzzes in 1-to-1 matching (`7/7` on `2023-12-29`, `1` at `1314.18 s` on `2024-01-02`, `1` at `2231.30 s` on `2024-01-11`, with `9/9` `4/4` tier agreement; the other `8` are `B10/B11` sharing the `1314 s` event, 1-node `6–12 s` tracks on `2023-12-24`, `> 5 km` far-field tracks on `2024-01-02`, or borderline `5–6`-gap `3/4` buzzes on `2024-01-11` sensitive to FFT vs Butterworth filter skirts), confirms **`0` passing buzz pairs**, and shifts the single `n_post = 5` non-buzz control row from `dv_close = -0.1321 m/s` (`2.89 / 2.83 m/s`, `139.4°` turn) to `+1.1819 m/s` (`1.41 / 1.04 m/s`, `77.8°` turn) — a `+1.31 m/s` swing from changing the bandpass filter alone, underscoring sparse-click velocity noise.
- **What remains unresolved:** The acoustic local-enhancement hypothesis in Whitehead et al. (2026) is neither supported nor refuted here. Directional click beams, source-level drops during buzzes (`20–40 dB`), track fragmentation, poor GDOP precision on shallow surface squares, and non-overlapping bouts all limit simultaneous 4-buoy coverage (beam orientation was not measured).
- **Next decisive test:** A wider-aperture (`> 1.5–2 km`) synchronized 3D bottom/moored array (or multi-tag GPS + acoustic deployment) that keeps foraging sperm whales inside the array polygon, at least `5` independent dates with a power-calibrated distinct-buzz support floor and explicit decoy stopping rate, and a multi-buoy/path-level collision check instead of a single-arrival `5 ms` veto.

## Reproduce

1. Offline forecast-table replay and independent 3D TDOA/GDOP re-solve of all 17 buzzes and 15 rejected pairs (`< 1 s`, no downloads):
   ```sh
   python3 -I experiments/s09_buzz_approach_replay_table.py
   python3 -I experiments/s09_buzz_approach_check.py --mode offline
   ```
2. Direct raw-audio independent verification of all 17 buzzes, 15 rejected pairs, and the 1 control row from S09 (~10–15 min, streams `~3.0 GB` across `13` candidate excerpts, zero primary-script cache used; requires `numpy`, `scipy`, `h5py`):
   ```sh
   python3 -I experiments/s09_buzz_approach_check.py --mode raw-audio
   ```
3. Full 10-date streaming replay from S09 (~2.3 h wall time over a single persistent HTTP/1.1 connection, `< 50 MB` peak disk outside the repo):
   ```sh
   python3 -I experiments/s09_buzz_approach.py --cache-dir "$CACHE" --out-dir "$OUT" --mode heldout
   python3 -I experiments/s09_buzz_approach_check.py --mode full-cache --cache-dir "$CACHE"
   ```
