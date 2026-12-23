# T-2472 · Intra-train search-click acceleration forecasts imminent feeding buzzes beyond 3D body kinematics (S299R Norway)

**Verdict:** **Exploratory Stage 3 biosonar forecast skill supported (`SUPPORTED_EXPLORATORY`).** Across `4,791` baseline regular search-click trains (`1,330` ending in `BUZZ`, `3,461` ending in `RC`) on all `15` Norway tags (`12` distinct day-clusters, merging paired tags `sw16_134a/b`, `sw17_182a/b`, `sw17_186a/b`), adding search-train acoustics (`ln ICI_med`, `ln ICI_first - ln ICI_med`, `zpeak0`) to a full 3D-kinematic baseline (`depth_last`, `vspeed_mean`, `pitch_mean`, `odba_rms`, `fluken`, `ln duration`) improved out-of-day LODO log loss by **`ΔLL = +0.02768` nats/train** (`0.52237 -> 0.49469`, `95% CI [+0.01061, +0.04822]`, **`p = .0081`**, **10/12 day-clusters positive**; AUROC `0.7422 -> 0.7704`). Single-channel ablations show that **raw median click pace adds zero skill (`−0.00030`, `p = .695`)**, while **intra-train acceleration (`ln ICI_first − ln ICI_med`, starting slower and speeding up during the train)** carries the entire timing gain (**`+0.01689` nats/train, `p = .0135`, 9/12 day-clusters positive, `ΔAUROC = +0.0241`**) and survives controlling for prior buzz history (`+0.01574`, `p = .0196`; `+0.02233` on trains not preceded by a buzz).

- **PR:** [#2472](https://github.com/DenisSergeevitch/whales2human/pull/2472) · **Owner:** @kviz781 · **Date:** 2026-12-24
- **Frozen plan:** [experiments/s299r-search-to-buzz/plan.md](../../experiments/s299r-search-to-buzz/plan.md)
- **Primary scorer:** [experiments/s299r-search-to-buzz/score.py](../../experiments/s299r-search-to-buzz/score.py)
- **Independent L-BFGS-B checker:** [experiments/s299r-search-to-buzz/check.py](../../experiments/s299r-search-to-buzz/check.py) (agrees to `2.189e-09 < 1e-6` across all 6 LODO models)
- **Stage / scope:** Exploratory Stage 3 caller-own biosonar forecast on reused `S299R` baseline data (no social call or listener claim). `README.md` discovery table and `assets/progress.json` unchanged.

## Primary LODO results and ablations (frozen)

Leave-One-Day-Cluster-Out (`12` day-clusters, L2 logistic ridge `lambda = 1.0`, unpenalized intercept, z-scored inside each training fold; 10,000-flip sign-flip `p` and bootstrap 95% CI, seed `20261224`):

| Model comparison | Equal-day `LL` (`base -> full`) | Equal-day `ΔLL` | 95% CI | `p` (sign-flip) | Pos / Neg days | Pooled `ΔLL` | `ΔAUROC` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Primary: `M_kin` -> `M_full`** | `0.52237 -> 0.49469` | **+0.02768** | [+0.01061, +0.04822] | **.0081** | **10 / 2** | +0.02993 | +0.0282 |
| **Guard: Timing only (`pace + accel`, no `zpeak0`)** | `0.52237 -> 0.50662` | **+0.01575** | [+0.00591, +0.02571] | **.0150** | 9 / 3 | +0.01541 | +0.0234 |
| **Ablation: `+ pace` (`ln ICI_med`) only** | `0.52237 -> 0.52267` | −0.00030 | [−0.00171, +0.00100] | .6948 | 6 / 6 | −0.00049 | +0.0017 |
| **Ablation: `+ accel` (`ln ICI_first - ln ICI_med`) only** | `0.52237 -> 0.50548` | **+0.01689** | [+0.00644, +0.02735] | **.0135** | 9 / 3 | +0.01728 | +0.0241 |
| **Ablation: `+ level` (`zpeak0`) only** | `0.52237 -> 0.50645` | +0.01591 | [−0.00436, +0.03776] | .1959 | 7 / 5 | +0.02200 | +0.0068 |
| **Guard: No `ln_dur` (`M_kin_nodur` -> `+ AC`)** | `0.52135 -> 0.49379` | **+0.02756** | [+0.01177, +0.04542] | **.0047** | **10 / 2** | +0.03013 | +0.0240 |
| **Guard: No `ln_dur` (`M_kin_nodur` -> `+ timing`)** | `0.52135 -> 0.50532` | **+0.01603** | [+0.00616, +0.02589] | **.0131** | 9 / 3 | +0.01571 | +0.0212 |

Full-sample standardized logistic slopes (`M_full`): `fluken = −0.680`, `vspeed_mean = +0.584`, `zpeak0 = +0.504`, `ln_accel = +0.392`, `odba_rms = +0.256`, `pitch_mean = +0.242`, `ln_dur = −0.193`, `depth_last = +0.161`, `ln_ici_med = −0.103`.

## Post hoc adversarial attack: previous-buzz history control

Because feeding buzzes occur in bouts and post-buzz recovery can alter `ICI_first`, we added `prev_is_buzz` and `ln(prev_gap)` to `M_kin` post hoc:
- `M_kin + hist -> + AC_COLS`: **`ΔLL = +0.02889` (`p = .0110`, 10/12 day-clusters positive, `ΔAUROC = +0.0216`)**.
- `M_kin + hist -> + ln_accel`: **`ΔLL = +0.01574` (`p = .0196`, 8/12 positive, `ΔAUROC = +0.0178`)**.
- Strictly restricting to trains **not preceded by a buzz** (`prev_is_buzz == 0`, `n = 3,993`): `+ ln_accel` gave **`ΔLL = +0.02233` (`p = .0242`, 9/12 positive)**.

## Verification and next step

- `score.py --self-test` passed on synthetic noise (`ΔLL = −0.00041`) and signal (`ΔLL = +0.09360`).
- Independent `scipy.optimize.minimize` (L-BFGS-B) checker `check.py` verified the `S299R` SHA-256 digest, row/buzz counts (`4,791` / `1,330`), and all 6 LODO models to `max_abs_diff = 2.189e-09 < 1e-6`.
- **Next step:** Freeze the `ln_accel` predictor (`ln ICI_first - ln ICI_med`, strictly out-of-sample, no refitting) and test zero-shot transfer onto independent non-Norway foraging deployments (e.g., `S744A` Azores 2017 `sw17_196a` regular-train segments before buzzes vs. pauses) and non-`S299R` Norway tags.
