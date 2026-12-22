# T-1417 · Continuous positive control across S23, S148M (2016–2017), and S160W (2019)

2026-12-22 · `@meowfield` · [PR #1417](https://github.com/DenisSergeevitch/whales2human/pull/1417) · Exploratory methodological calibration (published exposures with known effects) · Parents: [T-89](positive-control.md), [T-478](sonar-rate.md), open [#449](https://github.com/DenisSergeevitch/whales2human/pull/449) · [Frozen plan](../../experiments/continuous-pos-control-plan.md) (`7906f610`) · [Archive SHA-256](../../experiments/continuous-pos-control-archives.sha256) · [Primary scorer](../../experiments/continuous_pos_control.py) · [Independent check](../../experiments/continuous_pos_control_check.py) · [Episode table](../../experiments/continuous-pos-control-rows.tsv) · [Placebo and power table](../../experiments/continuous-pos-control-placebo.tsv) · [Offline replay](../../experiments/continuous_pos_control_replay_table.py)

**Frozen verdict: `FAIL_DETECTION` (all four gates evaluated as frozen).** Removing prior-state eligibility and local ±120 min baselines raised coverage from **1/31** ([T-89](positive-control.md)) to **98/99 active runs (97/97 observable starts, 100%) and 19/19 controls** across three non-overlapping Norwegian exposure datasets (**43 unique tagged whales, 33 experiment clusters, 3,422 active minutes**). Replacing T-478's flat 5-min-stratum rate with a 1-min-ahead out-of-cluster autoregressive and depth-kinematic model (`H0`) **eliminated the regression-to-the-mean placebo artifact** across 386 unexposed 41-min windows (**O/E 0.936 / 0.923 / 1.041** vs T-478's **2.515 / 0.700 / 0.485**; pooled quiet-period FPR **0/1000**). Yet over full flat exposure windows (including low-dose ramp-ups), the pooled reduction was only **−6.8%** (`O/E 0.9316`, `p = 0.0419`, bootstrap 95% CI `0.8155–1.0229`, `ΔLL = −0.00195`), far below the calibrated **MDE80 = 25.3%** at 28 clusters.

This leaves the repository's **calibration and power gap closed** for the 1-step forecasting instrument, while showing why flat-pass exposure scoring fails even on 28 clusters when brief high-dose responses are averaged across long low-dose approaches. No discovery or progress-bar check moves.

## Design (frozen before reading outcomes)

Plan and primary scorer were committed at `7906f610ef98d1afaf9b0f9d5a79898a1d2d3fd9` and opened as draft PR #1417 before computing any behavioral outcome on any dataset. Neither file was altered after scoring.

- **Three non-overlapping collections:**
  - **A · [S23](../../SOURCES.md#s23-norway-sonar-states)** (Isojunno et al. 2016, CC0, 2005–2010): 12 tags, 10 experiment clusters (7 with active exposures; `sw05_199a/b/c` grouped as 1 cluster after UTC overlap check via S148M timestamps), 33 active runs (31 observable transitions), 4 control runs, 4,425 pure `Baseline` minutes.
  - **B · [S148M 2016–2017](../../SOURCES.md#s148m-norwegian-minute-records)** (Isojunno et al. 2020, CC BY 4.0, `sw16_*` and `sw17_*` only — all 12 pre-2016 tags excluded to avoid overlapping S23): 16 tags, 14 clusters (12 active; `sw17_182a/b` and `sw17_186a/b` each paired into 1 cluster), 39 active sonar runs (`CAS`, `CAS2`, `MPAS`, `HPAS`), 12 `NS` control runs. `Biopsy` and `Post Biopsy` excluded.
  - **C · [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags)** (Wensveen et al. 2025, 2019; double tags `sw19_248a`, `sw19_250b` excluded): 15 unique-whale tags, 9 clusters (all 9 active), 27 active sonar runs (`SEL_max_incr > 0`), 3 `NS` control runs, 6,943 clean pre-first-event `Baseline` minutes.
- **Other sources screened (not scored as positive controls):** [S1090S](../../SOURCES.md#s1090s-samos-ship-track) (ship underway track only, no tagged listeners), [S400M](../../SOURCES.md#s400m-air-gun-timing) (PDF timing table only, no public minute series), [S09](../../SOURCES.md#s09-whalesonic) (12 overview rows mention speaker/playback/pinger, mainly array calibration or opportunistic orca/vessel encounters without controlled listener tags), and [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) (passive hourly presence, no controlled exposure log with tagged listeners).
- **Model (`H0`):** For each held-out experiment cluster `c` inside a dataset, L2-regularized logistic regression (`lambda = 1.0` on standardized slopes, unpenalized intercept) predicts `buzz_t ∈ {0, 1}` strictly from 5 consecutive prior minutes (`b1`, `b2`, `mean(b3..b5)`, `log1p(depth_{t-1})`, centered `log1p(depth_{t-1})^2`, `(d1-d2)/100`, `(d1-d5)/400`, `|d1-d2|/100`), fitted strictly on pure `Baseline` minutes of all other clusters `c' != c`. `H1_exp` adds one out-of-cluster scalar logit shift `beta` on active minutes.
- **Inference:** Experiment cluster `c` is the unit of comparison (`Z_c = (O_c - E_c) / sqrt(sum p0(1-p0))`), with exact sign-flip `p` for `K <= 16` (`100,000` seeded MC flips for `K = 28`), `10,000`-draw cluster bootstrap 95% CI on `O/E`, and leave-one-cluster-out (LOCO) range.
- **Frozen gates:** (1) Coverage ≥ 80% of runs and observable starts; (2) 41-min pure `Baseline` placebo pooled `O/E ∈ [0.90, 1.10]`, every prior-5-min stratum (`0`, `1`, `2+`) with ≥ 20 windows in `[0.80, 1.20]`, and random pseudo-exposure FPR `<= 0.08`; (3) Active `O/E < 1`, one-sided `p < 0.05`, bootstrap upper 95% bound `< 1`, LOCO max `< 1`, and `ΔLL > 0`; (4) Controls and pre-onset shifted windows do not pass those four detection conditions.

## Primary results

| Dataset | Runs scored (obs. starts) | Clusters (min) | Active `O / E` (`O/E`) | Sign-flip `p` | Boot 95% CI | LOCO range | `ΔLL` (nats/min) | Placebo `O/E` (FPR) | Gates (1/2/3/4) | Verdict |
| --- | ---: | ---: | ---: | ---: | --- | --- | ---: | --- | :---: | --- |
| **S23** | 32/33 (31/31) | 7 (766) | 80 / 108.00 (**0.7407**) | 0.03906 | 0.4331–1.0354 | 0.5494–0.8322 | −0.00167 | 1.0151 (17/1000) | T/T/F/T | `FAIL_DETECTION` |
| **S148M 16–17** | 39/39 (39/39) | 12 (1,586) | 187 / 200.91 (**0.9308**) | 0.14941 | 0.7710–1.0778 | 0.8740–0.9664 | −0.00078 | 0.9190 (0/1000) | T/T/F/T | `FAIL_DETECTION` |
| **S160W** | 27/27 (27/27) | 9 (1,070) | 324 / 325.46 (**0.9955**) | 0.44727 | 0.8418–1.0937 | 0.9566–1.0494 | −0.00390 | 0.9838 (4/1000) | T/T/F/T | `FAIL_DETECTION` |
| **Pooled A+B+C** | **98/99 (97/97)** | **28 (3,422)** | **591 / 634.37 (0.9316)** | **0.04187** | **0.8155–1.0229** | **0.9060–0.9548** | **−0.00195** | **0.9727 (0/1000)** | **T/T/F/T** | **`FAIL_DETECTION`** |

The single unscored active run across all 99 runs is `S23:sw05_199a:A01` (`SON 05`, duration 4 min at the start of the record, leaving 0 minutes with 5 prior consecutive minutes).

### Specificity checks (controls and pre-onset shifts)

| Subset | Clusters (min) | `O / E` (`O/E`) | Sign-flip `p` | Boot 95% CI | `ΔLL` |
| --- | ---: | ---: | ---: | --- | ---: |
| Controls · S23 (`Control approach`, `Noise control PB`) | 4 (133) | 7 / 15.38 (0.4552) | 0.12500 | 0.2822–0.8130 | +0.01715 |
| Controls · S148M 16–17 (`NS`) | 12 (484) | 58 / 56.44 (1.0276) | 0.61865 | 0.8493–1.2571 | −0.00121 |
| Controls · S160W (`NS`) | 3 (124) | 30 / 24.84 (1.2079) | 0.75000 | 0.0000–2.4988 | −0.00093 |
| **Controls · Pooled** | **19 (741)** | **95 / 96.66 (0.9829)** | **0.42799** | **0.7941–1.1891** | **+0.00213** |
| **Pre-onset shift (`[t0−L−10, t0−11]`) · Pooled** | **12 (502)** | **103 / 98.13 (1.0497)** | **0.64185** | **0.8347–1.2890** | **−0.00590** |

Note on `S23` controls: `Control approach` gave `3 / 9.30` (`O/E 0.323`) and `Noise control PB` gave `4 / 6.08` (`O/E 0.658`), only 4 clusters (`p = 0.125`). With only 133 minutes, a vessel-approach dip in S23 is neither ruled in nor excluded.

### Placebo calibration: eliminating the T-478 artifact

On the exact same 386 unexposed 41-min pure `Baseline` windows across A+B+C:

| Prior-5-min buzz stratum | Windows (flat `w`) | T-478 flat 5-min rate `O/E` (pooled) | Our 1-step kinematic `H0` `O/E` (pooled) | `S23` `H0` | `S148M` `H0` | `S160W` `H0` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `0` | 219 (192) | **2.5149** (`S160W`: 5.2533) | **0.9363** | 1.0137 | 0.9085 | 0.9273 |
| `1` | 55 (38) | **0.6996** (`S160W`: 0.5552) | **0.9226** | 0.9521 | 0.8167 | 1.0624 |
| `2+` | 112 (85) | **0.4845** (`S148M`: 0.3915) | **1.0411** | 1.1027 | 1.0495 | 1.0326 |
| **Total** | **386** | — | **0.9727** | **1.0151** | **0.9190** | **0.9838** |

Random quiet-period pseudo-exposure FPR (`1,000` draws, seed `0`, Gate 2 limit `<= 0.08`): `S23` **17/1000 (0.0170, Wilson 95% 0.0106–0.0271)**, `S148M 16–17` **0/1000 (0.0000, 0.0000–0.0038)**, `S160W` **4/1000 (0.0040, 0.0016–0.0102)**, **Pooled 0/1000 (0.0000, 0.0000–0.0038)**.

## Power and minimum detectable effect size (`MDE80`)

Planted buzz thinning on real untouched pure `Baseline` recordings (27 clusters, up to 41 min per tag, `500` replicates per cell, seed `0`), comparing **realistic lag-propagated thinning** (silenced buzzes enter `b1..b5` at subsequent minutes, as in real data) against **non-propagated thinning** (diagnostic only):

| Clusters `N` | `r=1.00` (FPR) | `r=0.85` (−15%) | `r=0.70` (−30%) | `r=0.55` (−45%) | `r=0.40` (−60%) | `r=0.25` (−75%) | **Propagated `MDE80`** | Non-propagated `MDE80` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 0.018 | 0.086 | 0.260 | 0.628 | 0.832 | 0.946 | **57.6%** | 48.1% |
| 8 | 0.028 | 0.176 | 0.616 | 0.938 | 0.998 | 1.000 | **38.6%** | 29.2% |
| 12 | 0.024 | 0.208 | 0.800 | 0.992 | 1.000 | 1.000 | **30.0%** | 25.3% |
| 20 | 0.010 | 0.288 | 0.934 | 1.000 | 1.000 | 1.000 | **26.9%** | 21.2% |
| 28 | 0.020 | 0.388 | 0.990 | 1.000 | 1.000 | 1.000 | **25.3%** | 14.5% |

Ignoring autoregressive lag propagation nearly halves the estimated `MDE80` at `N = 28` (**14.5% vs 25.3%**). Empirical cluster bootstrap power on the actual pooled exposures (where the flat-pass effect is only −6.8%) is **0.106** (`N=5`), **0.151** (`N=8`), **0.176** (`N=12`), **0.248** (`N=20`), and **0.321** (`N=28`).

## Pre-registered secondary readouts (no vote)

- **`S23` excluding `sw05_199` (2008–2010 only):** 6 clusters, 623 min, `O = 42, E = 76.45, O/E = 0.5494, p = 0.01562, boot95 = [0.4043, 0.6966], LOCO = [0.4529, 0.6138], dLL = +0.01667`. By contrast, the single `sw05_199` cluster (`SON 05`, 17 scored runs, 143 min, no own baseline) scored `O = 38, E = 31.55, O/E = 1.2043, dLL = −0.06517` (its `RL` medians were 89.4–105.0 dB, versus 132.1–147.3 dB for `sw08`/`sw09`).
- **Continuous dose slope (`gamma` on standardized dose within active minutes; note `low`/`high` rows in primary stdout print `+0.00000` for `dLL` because per-subset NLL was not populated):**
  - `S23` (`RL`, median `131.32` dB, `n = 765`): `mean_gamma = −0.3189, dLL = +0.00385`; low `<med` `54/54.15 (0.9973)`, high `>=med` `26/53.72 (0.4840, p = 0.03125, boot95 [0.2577, 0.6211])`.
  - `S148M 16–17` (`SELmax_incr`, median `96.28` dB, `n = 1,586`): `mean_gamma = −0.0261, dLL = −0.00098`; low `110/114.58 (0.9600)`, high `77/86.33 (0.8919, p = 0.08081)`.
  - `S160W` (`SEL_max_incr`, median `89.00` dB, `n = 1,070`): `mean_gamma = −0.2139, dLL = +0.00077`; low `195/184.57 (1.0565)`, high `129/140.89 (0.9156, p = 0.25977)`.
- **By session type (`S23` / `S148M 16–17`):** `LFAS` `1/15.32 (0.065)`, `LFAS-DS` `8/15.15 (0.528)`, `Killer whale sound PB` `5/7.36 (0.680)`, `MFAS` `28/38.62 (0.725)`, `SON 05` `38/31.55 (1.204)`; `CAS` `57/60.56 (0.941)`, `CAS2` `3/3.96 (0.758)`, `MPAS` `51/57.37 (0.889)`, `HPAS` `76/79.02 (0.962)`.
- **Buzz-only baseline (`H0_buzz`, no depth):** `S23` `0.9102 (p = 0.141)`, `S148M` `0.9428 (p = 0.133)`, `S160W` `0.9923 (p = 0.350)`. Depth kinematics sharpened `S23` from `0.910` to `0.741`.
- **Vertical-speed target (`|Δdepth|/100`):** null across all three datasets (`S23` `diff +0.0022, p2 = 0.531`; `S148M` `−0.0003, p2 = 0.630`; `S160W` `−0.0153, p2 = 0.125`).
- **Merging `sw16_134a/b` in `S148M`:** unchanged (`0.9299, p = 0.14526, dLL = −0.00076`).
- **Cross-dataset transfer warning:** Uncalibrated `H0` transferred across studies shifted 41-min pure `Baseline` placebo `O/E` to `0.8528` (`S23 → S148M`), `1.1174` (`S148M → S23`), `1.1604` (`S23 → S160W`), `1.2614` (`S148M → S160W`), `1.2840` (`S160W → S23`), and `0.9793` (`S160W → S148M`). Only `S23 → S148M` reached `p = 0.0125`, and its own placebo was `0.853` — showing why uncalibrated cross-study transfers must check target-study placebos first.

## Post hoc diagnostic: top-decile dose dilution

*Added after the frozen run; no vote on the verdict.* Breaking active minutes into dose quantiles shows why flat-pass averages across 40-min ramp-ups fell below `MDE80`:

| Dataset | Dose variable | Lower 75–90% `O/E` | Top decile (`>= q90`) | Top-decile `O / E` (`O/E`) | Sign-flip `p` (post hoc) |
| --- | --- | --- | --- | ---: | ---: |
| `S23` | `RL` (dB) | `0–101`: 1.197 · `101–131`: 0.814 · `131–152`: 0.633 · `152–158`: 0.269 | `>= 158.20` (4 cl, 77 min) | **0 / 4.12 (0.000)** | 0.06250 |
| `S148M 16–17` | `SELmax_incr` (dB) | `6–67`: 0.982 · `67–96`: 0.938 · `96–111`: 0.971 · `111–120`: 0.941 | `>= 120.16` (7 cl, 162 min) | **7 / 13.37 (0.524)** | 0.01562 |
| `S160W` | `SEL_max_incr` (dB) | `23–49`: 1.105 · `49–89`: 0.996 · `89–97`: 0.974 · `97–105`: 0.939 | `>= 104.71` (7 cl, 107 min) | **7 / 13.94 (0.502)** | 0.01562 |

Notice also the baseline buzz persistence differs across collections: raw `Baseline` buzz share and Markov `P(buzz_t=1 | buzz_{t-1}=1)` are `0.1259 / 0.359` (`S23`), `0.1339 / 0.401` (`S148M 16–17`), and `0.2774 / 0.651` (`S160W`), explaining the cross-study transfer placebo offsets above without guessing an unmeasured cause.

## Independent check and limits

- **Zero-shared-code verification:** `experiments/continuous_pos_control_check.py` (separate XDR decoder, SciPy `L-BFGS-B` instead of Newton-Raphson, independent episode/placebo logic) matched every episode count, scored minute, coverage total, sign-flip `p`, `dLL`, and placebo `O/E` across all 3 datasets (max elementwise discrepancy vs `continuous-pos-control-rows.tsv`: `1.11e-06` in `S23`, `1.05e-07` in `S148M`, `8.41e-07` in `S160W`).
- **Fast offline replay:** `python3 -I experiments/continuous_pos_control_replay_table.py` reproduces every reported primary, control, pre-onset shift, placebo, FPR, and power curve summary directly from the two committed TSVs in `< 1 s` (stdlib only).
- **Limits:** One-minute bins are coarser than 10 Hz tag kinematics; loud naval sonar and killer-whale playbacks are external stimuli and validate the statistical instrument, not conspecific coda responses; all three datasets are reused from published studies.
- **Next decisive test:** Freeze a **dose-gated** (or high-received-level) version of this calibrated 1-step kinematic `H0` design before scoring — with propagated `MDE80` reported alongside every null — and test any new listener hypothesis using **both** quiet-period stratum placebos and lag-propagated thinning power.

[Plan](../../experiments/continuous-pos-control-plan.md) · [Replay](../../experiments/README.md#continuous-positive-control) · [Log](../../LOG.md) · [S23](../../SOURCES.md#s23-norway-sonar-states) · [S148M](../../SOURCES.md#s148m-norwegian-minute-records) · [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags)
