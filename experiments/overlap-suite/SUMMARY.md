# Overlap-Suite Master Summary (65 Tests: Iterations 01–11 + Tasks T01–T50)

Machine-generated directly from verified on-disk results (`results/t01.json`–`t50.json`, `results/fwer_summary.json`, and `iter02`–`iter11` reports). Replay all 50 tasks with `python3 -I experiments/overlap-suite/run_all.py <inputs_root>` and independently verify cross-pillar parity with zero shared code via `python3 -I experiments/overlap-suite/verify_50.py <inputs_root>`.

## Executive Counts & Multiple-Testing Control (`T50`)

- **Total tests executed:** **65** (1 frozen Iteration 1 test in `3d4eb0c2` + 15 **exploratory** sub-tests across Iterations 02–11 whose plans, scorers, and reports were committed together in `5e9db9e3c` + 49 tasks `T01`–`T49` and FWER meta-audit `T50` whose plan `PLAN_50.md` was committed in `b7ed9d9f1` before running `T01`–`T50`, noting `PLAN_50.md` quoted `Iter02`'s exploratory result for `T30` — **62 scored hypothesis tests** + **3 empirical power simulations**, all on reused Dominica dates).
- **Combined verdicts (`M = 62` hypotheses):** **52 FAILED**, **9 INCONCLUSIVE (underpowered)**, **0 forward CANDIDATE POSITIVE**, **1 exploratory open lead on seen data** (`Iter08`: reverse-causality follow-up prompted by `Iter01`'s placebo on the same 427 calls, not prospective; 4 documented boundary caveats and fails FWER: `p_holm = 1.000` across `M = 62`, `0.140` across the 4 reverse tests).
- **Holm-Bonferroni FWER (`alpha = 0.05`):** **0 / 62** survivors combined (`min p_holm = 0.124`), **0 / 58** forward-only (`min p_holm = 0.116`), **0 / 46** in T01–T46 (`min p_holm = 0.092`), **0 / 4** in reverse-causality (`min p_holm = 0.140`).
- **Benjamini-Hochberg FDR (`q = 0.05`):** **0 / 62** survivors combined (`min q_bh = 0.062`), **0 / 58** forward-only (`min q_bh = 0.058`). (In T01–T46 alone, 3 nominal hits — `T22`, `T36`, `T18` — reach `q_bh = 0.046`, and **all 3 failed their per-task falsification gates**.)
- **Empirical ~80%-power sensitivity estimates (`T47`–`T49`; real-anchor synthetic positive injections, 40 cyclic-rotated draws — ~80% power measures detection probability and does not exclude effects of those sizes):**
  - **T47 (5 s 3D turn, `N = 427`):** ~80% power at **`+3.26°`** (`97.5%` power at `+4.0°`, `100%` at `>= +6.0°`).
  - **T48 (5 s ODBA effort, `N = 427`):** ~80% power at **`+0.0295 g`** (`82.5%` power at `+0.03 g`, `100%` at `>= +0.05 g`).
  - **T49 (10 s signed depth shift, `N = 293`):** ~80% power at **`+1.23 m`** (`100%` power at `>= +1.5 m`).

## Part 1: Iteration 01 (Frozen Plan `3d4eb0c2`) & Iterations 02–11 (15 Exploratory Sub-Tests in `5e9db9e3c`)

| ID | Test | Dir | Verdict | Dev N (cue=1) | Dev Gain (Rel) | `p_rot` | `p_holm` (M=62) | Placebo | Later Gain | Key Takeaway |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Iter01 | overlap-turn (5 s 3D turn) | Forward | **FAILED** | 427 (121) | -0.005567 (-1.45%) | 0.5684 | 1.000 | +0.011187 | -0.009139 | 0/7 pos folds; pre-cue placebo +0.0112; later 5/6 worse |
| Iter02a | turn_2s (2 s 3D turn) | Forward | **FAILED** | 683 (216) | +0.001274 (+0.46%) | 0.0939 | 1.000 | +0.004659 | -0.002399 | 0/7 pos folds (beta=-0.200); placebo > post; later negative |
| Iter02b | turn_15s (15 s 3D turn) | Forward | **FAILED** | 227 (63) | +0.044376 (+6.43%) | 0.0040 | 0.236 | -0.002532 | +0.050795 | Opposite sign (beta=-0.464); collapses & flips sign on DEV_ALT (T30: -0.004985, beta=+0.037) |
| Iter03 | arc_5s (5 s cumulative 3D arc) | Forward | **FAILED** | 427 (121) | -0.000481 (-0.21%) | 0.2777 | 1.000 | +0.003838 | -0.000870 | 0/7 pos folds; 0.2 s finer arc -0.005531 |
| Iter04a | yaw_5s (5 s horizontal yaw) | Forward | **FAILED** | 340 (90) | -0.007001 (-1.70%) | 0.5954 | 1.000 | +0.000480 | +0.000015 | Causal \|pitch\|<=60 deg; jackknife [-0.0210, -0.0029] |
| Iter04b | pitch_5s (5 s vertical pitch) | Forward | **FAILED** | 427 (121) | -0.010301 (-1.80%) | 0.6533 | 1.000 | +0.001265 | -0.005071 | 0/7 pos folds (beta=-0.241); placebo positive |
| Iter05 | roll_5s (5 s circular body roll) | Forward | **FAILED** | 427 (121) | -0.028091 (-2.50%) | 0.8432 | 1.000 | +0.003414 | +0.008457 | Jackknife [-0.0459, -0.0061]; pre-cue roll placebo +0.0034 |
| Iter06 | odba_5s (5 s causal ODBA) | Forward | **FAILED** | 427 (121) | -0.002651 (-2.42%) | 0.8711 | 1.000 | -0.001365 | +0.000908 | 0/7 pos folds; DEV_ALT -0.00326; Aw -0.00302; IPI -0.00343 |
| Iter07a | dz_10s (10 s signed depth) | Forward | **FAILED** | 293 (83) | -0.028032 (-2.85%) | 0.8412 | 1.000 | +0.030297 | +0.001811 | Pre-cue depth placebo +0.0303; shallow/deep split tested in T21-T23 |
| Iter07b | dv_10s (10 s \|Δvspeed\|) | Forward | **FAILED** | 293 (83) | -0.008211 (-1.40%) | 0.7343 | 1.000 | +0.000037 | -0.000775 | Fails all gates |
| Iter08 | rev_prior_turn_5s -> overlap | Reverse | **OPEN LEAD (exploratory)** | 427 (121) | +0.004477 (+2.11%) | 0.0350 | 1.000 | -0.008443 | +0.003276 | Follow-up on seen 427 calls (prompted by Iter01 placebo, not prospective); shallow<=20m only; collapses on IPI distinct (+0.00013) & LATER_ALT (-0.0020); fails FWER (p_holm=1.000, 0.140 in M=4) |
| Iter09a | tight_035s (<=0.35 s entry) | Forward | **FAILED** | 427 (60) | -0.003715 (-0.96%) | 0.5485 | 1.000 | +0.003132 | -0.007126 | Fails all 6 gates |
| Iter09b | click_dose (overlap click count) | Forward | **FAILED** | 427 (121) | -0.007643 (-1.98%) | 0.6404 | 1.000 | +0.011380 | -0.012716 | Fails all 6 gates; placebo +0.0114 |
| Iter10 | rhythm_matched (Schulz 2008) | Forward | **INCONCLUSIVE** | 427 (24) | -0.006020 (-1.56%) | 0.5904 | 1.000 | +0.003212 | -0.011400 | Underpowered (24<25, 2/7 mixed) and negative on every gate; exact type -0.0057 |
| Iter11a | pair_align_5s (two-tag 3D align) | Forward | **FAILED** | 136 (38) | -0.7433 (-0.32%) | 0.4276 | 1.000 | +8.0714 | -4.97% | Pre-cue 5 s convergence placebo +8.07 (+3.02%, 5/5 folds -5.92 deg)! |
| Iter11b | pair_vsep_5s (two-tag vert sep) | Forward | **FAILED** | 136 (38) | -0.0478 (-1.31%) | 0.7692 | 1.000 | +0.0121 | -3.10% | Fails all gates |

## Part 2: 50-Task Expansion (T01–T50)

| ID | Name | Pillar | Verdict | Dev N (c1) | Dev Gain (Rel) | `p_rot` | `p_holm` (M=62) | `q_bh` (M=62) | Placebo | Later Gain |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T01 | `b_enters_a` | Pillar A | **FAILED** | 427 (141) | -0.017836 (-4.86%) | 1.0000 | 1.000 | 1.000 | -0.006887 | -0.000078 |
| T02 | `a_faster_overlap` | Pillar A | **INCONCLUSIVE** | 427 (20) | -0.011429 (-2.97%) | 0.9600 | 1.000 | 0.992 | -0.000680 | -0.021118 |
| T03 | `a_slower_overlap` | Pillar A | **FAILED** | 427 (42) | -0.007669 (-1.99%) | 0.6124 | 1.000 | 0.942 | -0.009751 | -0.001648 |
| T04 | `a_more_clicks` | Pillar A | **INCONCLUSIVE** | 427 (7) | +0.005435 (+1.41%) | 0.1269 | 1.000 | 0.605 | -0.001910 | -0.070626 |
| T05 | `a_fewer_clicks` | Pillar A | **FAILED** | 427 (62) | -0.004921 (-1.28%) | 0.7183 | 1.000 | 0.964 | -0.004980 | -0.000094 |
| T06 | `a_113_prefix` | Pillar A | **INCONCLUSIVE** | 427 (22) | -0.003408 (-0.89%) | 0.5215 | 1.000 | 0.942 | +0.006624 | +0.000228 |
| T07 | `a_regular_prefix` | Pillar A | **FAILED** | 427 (29) | -0.002155 (-0.56%) | 0.4006 | 1.000 | 0.942 | +0.019094 | -0.001844 |
| T08 | `a_larger_ipi` | Pillar A | **INCONCLUSIVE** | 427 (7) | -0.009298 (-2.41%) | 0.8971 | 1.000 | 0.971 | -0.009642 | +0.005439 |
| T09 | `a_smaller_ipi` | Pillar A | **FAILED** | 427 (50) | +0.003322 (+0.86%) | 0.1059 | 1.000 | 0.599 | -0.000887 | -0.008182 |
| T10 | `multi_voice_chorus` | Pillar A | **INCONCLUSIVE** | 427 (4) | -0.001042 (-0.27%) | 0.5534 | 1.000 | 0.942 | -0.002028 | -0.001187 |
| T11 | `jerk_2s_peak` | Pillar B | **FAILED** | 427 (121) | -0.005870 (-0.77%) | 0.4675 | 1.000 | 0.942 | -0.009235 | -0.000251 |
| T12 | `pitch_rms_5s` | Pillar B | **FAILED** | 427 (121) | -0.001115 (-0.57%) | 0.5075 | 1.000 | 0.942 | -0.006616 | +0.000065 |
| T13 | `arc_10s` | Pillar B | **FAILED** | 293 (83) | -0.003996 (-2.41%) | 0.8641 | 1.000 | 0.964 | -0.002633 | +0.001376 |
| T14 | `signed_pitch_5s` | Pillar B | **FAILED** | 427 (121) | -0.174989 (-0.56%) | 0.3966 | 1.000 | 0.942 | +1.031472 | -0.081150 |
| T15 | `vspeed_decel_5s` | Pillar B | **FAILED** | 427 (121) | -0.000096 (-1.72%) | 0.6434 | 1.000 | 0.942 | +0.000006 | -0.000015 |
| T16 | `acc_var_5s` | Pillar B | **FAILED** | 427 (121) | -0.082316 (-7.11%) | 0.9990 | 1.000 | 1.000 | +0.036198 | +0.001107 |
| T17 | `roll_rate_5s` | Pillar B | **FAILED** | 427 (121) | -0.010520 (-2.60%) | 0.6763 | 1.000 | 0.943 | -0.001840 | -0.012590 |
| T18 | `straightness_10s` | Pillar B | **FAILED** | 293 (83) | +0.002841 (+7.03%) | 0.0030 | 0.180 | 0.062 | -0.000432 | -0.003449 |
| T19 | `odba_burst_ratio` | Pillar B | **FAILED** | 427 (121) | -0.003209 (-2.02%) | 0.7702 | 1.000 | 0.964 | +0.001401 | +0.003365 |
| T20 | `depth_excursion_30s` | Pillar B | **FAILED** | 141 (32) | +0.658057 (+2.18%) | 0.1159 | 1.000 | 0.599 | +1.369298 | +0.904595 |
| T21 | `shallow_dz_10s` | Pillar C | **FAILED** | 183 (46) | +0.140851 (+8.03%) | 0.0949 | 1.000 | 0.599 | +0.245200 | -0.076473 |
| T22 | `deep_dz_10s` | Pillar C | **FAILED** | 110 (37) | +0.332940 (+14.25%) | 0.0020 | 0.124 | 0.062 | +0.041027 | +0.171889 |
| T23 | `depth_x_overlap_interaction` | Pillar C | **FAILED** | 293 (83) | -0.084785 (-7.45%) | 0.9540 | 1.000 | 0.992 | -0.079680 | -0.075622 |
| T24 | `surface_turn_5s` | Pillar C | **FAILED** | 164 (45) | -0.006983 (-1.07%) | 0.4925 | 1.000 | 0.942 | +0.006425 | +0.004340 |
| T25 | `descending_turn_5s` | Pillar C | **FAILED** | 106 (34) | +0.020810 (+2.91%) | 0.3506 | 1.000 | 0.942 | +0.050691 | -0.034228 |
| T26 | `ascending_turn_5s` | Pillar C | **INCONCLUSIVE** | 87 (27) | -0.003742 (-0.89%) | 0.3686 | 1.000 | 0.942 | -0.024426 | +0.005586 |
| T27 | `gliding_turn_5s` | Pillar C | **FAILED** | 173 (61) | -0.006066 (-2.26%) | 0.8332 | 1.000 | 0.964 | -0.001625 | -0.010413 |
| T28 | `stroking_turn_5s` | Pillar C | **FAILED** | 254 (60) | -0.012448 (-3.12%) | 0.6843 | 1.000 | 0.943 | +0.002658 | +0.013208 |
| T29 | `banked_turn_5s` | Pillar C | **FAILED** | 241 (65) | -0.008826 (-1.80%) | 0.6094 | 1.000 | 0.942 | +0.097651 | +0.002610 |
| T30 | `turn_15s_adversarial` | Pillar C | **INCONCLUSIVE** | 188 (55) | -0.004985 (-0.75%) | 0.2707 | 1.000 | 0.820 | -0.020500 | -0.009793 |
| T31 | `next_b_latency` | Pillar D | **FAILED** | 387 (113) | -0.001791 (-1.33%) | 0.5195 | 1.000 | 0.942 | — | +0.001116 |
| T32 | `next_b_within_5s` | Pillar D | **FAILED** | 411 (330) | -0.005122 (-3.29%) | 0.9082 | 1.000 | 0.971 | — | -0.002331 |
| T33 | `next_b_click_shift` | Pillar D | **FAILED** | 387 (113) | -0.015675 (-0.77%) | 0.5564 | 1.000 | 0.942 | — | +0.002438 |
| T34 | `next_b_tempo_shift` | Pillar D | **FAILED** | 387 (113) | -0.000230 (-0.29%) | 0.1918 | 1.000 | 0.743 | — | +0.000086 |
| T35 | `next_b_gap1_shift` | Pillar D | **FAILED** | 387 (113) | +0.000357 (+0.23%) | 0.1918 | 1.000 | 0.743 | — | -0.000238 |
| T36 | `next_voice_is_other` | Pillar D | **FAILED** | 410 (214) | +0.011820 (+3.73%) | 0.0020 | 0.124 | 0.062 | — | +0.027188 |
| T37 | `next_b_type_switch` | Pillar D | **FAILED** | 387 (73) | -0.003287 (-1.83%) | 0.7884 | 1.000 | 0.964 | — | -0.000849 |
| T38 | `rev_opening_tempo` | Pillar D | **FAILED** | 334 (37) | +0.004975 (+4.74%) | 0.1776 | 1.000 | 0.743 | — | +0.001574 |
| T39 | `rev_depth_vspeed` | Pillar D | **FAILED** | 427 (121) | +0.003636 (+1.73%) | 0.5609 | 1.000 | 0.942 | — | +0.009076 |
| T40 | `rev_roll_odba` | Pillar D | **FAILED** | 427 (121) | -0.000969 (-0.50%) | 0.2355 | 1.000 | 0.820 | — | +0.001703 |
| T41 | `pair_align_2s` | Pillar E | **FAILED** | 136 (38) | +4.670367 (+4.24%) | 0.0380 | 1.000 | 0.337 | -8.349706 | -5.0533 (3->2) |
| T42 | `pair_align_15s` | Pillar E | **FAILED** | 72 (24) | +31.361782 (+4.71%) | 0.2677 | 1.000 | 0.820 | +0.300999 | +12.2042 (3->2) |
| T43 | `pair_yaw_conv_5s` | Pillar E | **INCONCLUSIVE** | 79 (21) | +58.365951 (+9.67%) | 0.0180 | 1.000 | 0.223 | -17.744155 | +51.4054 (3->2) |
| T44 | `pair_pitch_conv_5s` | Pillar E | **FAILED** | 136 (38) | -4.670830 (-2.82%) | 0.8412 | 1.000 | 0.964 | +3.460669 | -1.8369 (3->2) |
| T45 | `pair_odba_sync_5s` | Pillar E | **FAILED** | 136 (38) | +0.000076 (+0.43%) | 0.2687 | 1.000 | 0.820 | +0.000321 | +0.0009 (3->2) |
| T46 | `pair_vspeed_sync_10s` | Pillar E | **FAILED** | 92 (32) | +0.000777 (+4.47%) | 0.1149 | 1.000 | 0.599 | +0.000278 | +0.0043 (3->2) |
| T47 | `mde_turn_5s` | Pillar E | **POWER_BOUND** | 427 | MDE = 3.263 deg | — | — | — | — | — |
| T48 | `mde_odba_5s` | Pillar E | **POWER_BOUND** | 427 | MDE = 0.0295 g | — | — | — | — | — |
| T49 | `mde_dz_10s` | Pillar E | **POWER_BOUND** | 293 | MDE = 1.2333 m | — | — | — | — | — |
| T50 | `fwer_meta_audit` | Pillar E | **NO_FORWARD_SURVIVOR** | — | FWER/FDR audit | — | — | — | — | — |

## Part 3: Every Nominal `p_rot < 0.05` Hit Audited (7 / 62)

| ID | Test | `p_rot` | `p_holm` (M=62) | `q_bh` (M=62) | Why It Does Not Establish a Forward Listener Effect |
| --- | --- | ---: | ---: | ---: | --- |
| `T22` | `deep_dz_10s` (`depth > 20 m`) | 0.0020 | 0.124 | 0.062 | Fails Gate G3 jackknife (`jk_min = -0.4243`, single-date driven); pre-cue placebo already has `beta = -0.797 m` vs `-0.962 m` post; full-sample `depth × overlap` interaction (`T23`) collapses (`-7.45%`, `p = 0.954`, later `-0.0756`). |
| `T36` | `next_voice_is_other` | 0.0020 | 0.124 | 0.062 | Fails Gate G3 jackknife (`jk_min = -0.000204`) and FWER/FDR. Negative slope (`-1.038`) reflects mechanical refractory turn-alternation: A just started a coda in `(t_B1, t_pred]`, so A is in its inter-coda refractory interval immediately after `t_pred`. |
| `T18` | `straightness_10s` | 0.0030 | 0.180 | 0.062 | Collapses and reverses sign on held-out later dates (`later_gain = -0.003449`, Gate G5b failed); fails FWER/FDR. |
| `Iter02b` | `turn_15s` (opposite sign) | 0.0040 | 0.236 | 0.062 | Exploratory sub-test (`5e9db9e3c`), opposite sign to larger-turn prediction (`beta = -0.464`). While `DEV_PRIMARY` audits survive IPI/clean/later-no-`115b` (`T30`), swapping to simultaneous alternate tags on the exact same 4 dev dates (`DEV_ALT`, `N=188`) collapses and flips sign (`-0.004985`, `beta = +0.0365`, `p = 0.2707`, `later = -0.0098`). |
| `T43` | `pair_yaw_conv_5s` | 0.0180 | 1.000 | 0.223 | Underpowered (`N = 79`, 21 cue=1, only 2 mixed dates < 3 required); fails FWER/FDR. |
| `Iter08` | `rev_prior_turn_5s` (reverse) | 0.0350 | 1.000 | 0.337 | **Exploratory open lead on seen data** (prompted by `Iter01`'s placebo on the same 427 calls, not prospective and not a forward listener reaction). Shallow-only (`<= 20 m`), collapses on IPI-verified distinct callers (`+0.00013`) and `LATER_ALT` (`-0.0020`), and fails FWER (`p_holm = 0.140` across the 4 reverse tests). |
| `T41` | `pair_align_2s` | 0.0380 | 1.000 | 0.337 | Fails Gate G3 jackknife (`jk_min = -1.858`), fails 3-dev -> 2-later transfer (`-5.053`), and has a larger-magnitude pre-cue placebo slope (`-6.22°` vs `-5.36°`). |

## Independent Zero-Shared-Code Verification (`verify_50.py`)

Running `python3 -I experiments/overlap-suite/verify_50.py <inputs_root>` (zero imports from `core.py` or `tasks/*.py`, independent MAT v5 parser + `Decimal` timestamps + Cholesky ridge & IRLS logistic) verified exact numerical parity (`<= 4.23e-7`) across all 5 pillars plus every nominal hit (`T01`, `T18`, `T22`, `T23`, `T30`, `T36`, `T39`) and independently confirmed all `M = 62` Holm-Bonferroni and Benjamini-Hochberg adjusted values in `T50`.
