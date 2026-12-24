# T-2674 · Post-Buzz Recovery in Regular Search-Click Pace (`S299R` Norway Pre-Exposure Baseline)

- **Verdict:** **`NOT_SUPPORTED`** (frozen decision rule: adding `prevLabel == 'BUZZ'` **worsened** held-out LODCO MSE on `ln(ICI_first)` by `−0.489%` equal-cluster / `−0.807%` pooled, `4/12` positive clusters, `p_shift = 0.9860`, 95% CI `[−0.862%, −0.142%]`, and worsened both `ln(ICI_med)` and `ln_accel` as well as both guards)
- **Stage:** Stage 3 (within-whale acoustic state dynamics across consecutive foraging events; zero listener claim)
- **Frozen plan:** [experiments/s299r-post-buzz-recovery/plan.md](../../experiments/s299r-post-buzz-recovery/plan.md) (committed at `d3b0c0ae0` before scoring)
- **Code & independent verification:** [score.py](../../experiments/s299r-post-buzz-recovery/score.py) (`--self-test` PASS: noise cue `−0.341%`, planted cue `+15.402%`, `p_shift = 0.0099`) · [check.py](../../experiments/s299r-post-buzz-recovery/check.py) (pure-Python stdlib Gaussian elimination, 6/6 LODCO evaluations verified, max abs diff `3.225e-14 < 1e-9`)

## 1. Motivation & Method

Complementing [T-2472](../current/s299r-search-to-buzz.md) (which tested whether a regular search train's acoustics forecast an *imminent* feeding buzz `nextLabel == 'BUZZ'`), we tested the reverse causal direction on strictly pre-exposure baseline rows (`ExposureType == 'BP'`) of `S299R` (`s299r_supplement.csv`, SHA-256 `6727f0d724cfdc52c54b620380b85d944ce3f41bfdc4be2b305550523005587d`): does having just completed a feeding buzz (`prevLabel == 'BUZZ'` vs `prevLabel == 'RC'`) systematically reset the **next** regular search train's initial click pace (`ln ICI_first`), median pace (`ln ICI_med`), or intra-train acceleration (`ln ICI_first - ln ICI_med`) beyond concurrent 3D body kinematics and pause duration (`M0 = [depth_first, pitch_first, vspeed_mean, odba_rms, fluken, ln(duration), ln(prev_gap + 1)]`)?

Across `12` day-clusters (`4,571` eligible regular trains with `0 <= prev_gap <= 300 s`: `775` post-`BUZZ`, `3,796` post-`RC`), we evaluated Leave-One-Day-Cluster-Out (LODCO) L2-regularized ridge regression (`lambda = 1.0`, unpenalized intercept, fold-internal z-scoring with `ddof = 1`), exact day-cluster sign-flip `p_cluster` (`2^12 = 4,096` flips), `2,000`-resample cluster bootstrap 95% CI, and a `500`-shift circular-shift null (`p_shift`) preserving per-tag buzz rates and bout autocorrelation.

## 2. Results (LODCO Ridge, `lambda = 1.0`)

| Target / Analysis | Trains | Clusters | `M0` MSE | `M1` MSE | Equal-Cluster `rel_gain` | Pooled `rel_gain` | Positive Clusters | Mean `beta_raw` (`ln ICI`) | `p_cluster` | `p_shift` | 95% Cluster CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Primary `P1: ln(ICI_first)`** | 4,571 | 12 | 0.160062 | 0.160998 | **−0.489%** | −0.807% | 4/12 | +0.0256 | 0.0430 | 0.9860 | `[−0.862%, −0.142%]` |
| Secondary `S1: ln(ICI_med)` | 4,571 | 12 | 0.089593 | 0.089652 | −0.137% | −0.081% | 5/12 | +0.0196 | 0.5098 | 0.5150 | `[−0.353%, +0.081%]` |
| Secondary `S2: ln_accel` | 4,571 | 12 | 0.120230 | 0.120895 | −0.330% | −0.871% | 3/12 | +0.0060 | 0.0073 | 0.9960 | `[−0.607%, −0.124%]` |
| Placebo: `nextLabel == 'BUZZ'` on `P1` | 4,469 | 12 | 0.161196 | 0.159323 | −0.157% | +1.813% | 6/12 | +0.1303 | 0.4419 | 0.0938 | `[−3.050%, +2.669%]` |
| Guard: `prev_gap <= 60 s` on `P1` | 4,497 | 12 | 0.158492 | 0.159405 | −0.617% | −0.721% | 5/12 | +0.0437 | 0.0693 | 1.0000 | `[−1.150%, −0.136%]` |
| Guard: `depth_first >= 200 m` on `P1` | 2,649 | 12 | 0.194996 | 0.194485 | −0.292% | −0.590% | 6/12 | +0.1201 | 0.7900 | 0.9940 | `[−3.390%, +2.380%]` |

## 3. Interpretation & What Survives

Once concurrent 3D body kinematics (`depth_first`, `pitch_first`, `vspeed_mean`, `odba_rms`, `fluken`), train duration, and pause length (`ln(prev_gap + 1)`) are controlled, knowing whether the preceding foraging event was a feeding buzz (`prevLabel == 'BUZZ'`) versus another regular click train (`prevLabel == 'RC'`) **adds zero out-of-day predictive skill** to the next regular search train's initial pace, median pace, or intra-train acceleration — in fact, it slightly increases held-out MSE (`−0.489%` on `P1`, `p_shift = 0.9860`). Any post-buzz acoustic reset on `S299R` is either already mediated by post-buzz pause duration and body kinematics or occurs on click-by-click timescales shorter than the first-train summary (`ICI_first`).
