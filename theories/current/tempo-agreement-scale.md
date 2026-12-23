# Two whales match tempo more closely within 5 s than across an episode, but the match is time-symmetric (not shown to be directional answering)

**Open exploratory lead (extends [T-1560](agreement-scale.md)).** [T-1560](agreement-scale.md) showed that whales in one Dominica episode share the same **kind** of coda mostly at the episode scale (`.516` within 5 s vs `.510` over 15 s away) and noted that *"whales may still adjust tempo or timing to each other."* Applying the same four-scale decomposition to **kind-centered log-tempo** (`ln(mean_ICI) - mean_kind(ln(mean_ICI))`) on [S01](../../SOURCES.md#s01-dominica-dialogues) (`sperm-whale-dialogues.csv`, 13 days, 111 episodes, 2,124 calls) and [S19A](../../SOURCES.md#s19a-retagged-deployment) (`14` days, `119` episodes, `1,799` calls) finds a genuine short-timescale (`<= 5 s`) tempo step beyond the `> 15 s` episode baseline: `step_moment = +0.04781 [+0.01579, +0.08279]` on `S01` (`p_perm = 0.001`, post-hoc circular-shift `p_circ = 0.010`, `10/13` days, `LODO [+0.03689, +0.05546]`; same-kind-only `+0.06285 [+0.01027, +0.11709]`) and `+0.06869 [+0.01306, +0.15084]` on `S19A` (`p_perm = 0.001`, `p_circ = 0.020`). **However, post-hoc past-vs-future checks show the match is time-symmetric:** calls starting 5 s *after* are at least as close in tempo as calls starting 5 s *before* (`S01`: `future_5s = 0.31090` vs `past_5s = 0.31676`; `S19A`: `0.27276` vs `0.27986`). Short-timescale tempo co-variation is real, but directional answering is not separated from shared local state/co-drift or retrospective same-whale label splits.

2026-12-23 · exploratory (reanalysis on reused S01 and S19A) · @lebedevilya · [#1866](https://github.com/DenisSergeevitch/whales2human/pull/1866) · [Plan](../../experiments/tempo-agreement-scale/plan.md) frozen in `3cc6d386d` before scoring · [Score](../../experiments/tempo-agreement-scale/score.py) · [Check](../../experiments/tempo-agreement-scale/check.py) · [Post-hoc falsification](../../experiments/tempo-agreement-scale/posthoc_falsify.py)

## Four-scale tempo distance (equal-day weighting; lower `|z_i - z_j|` = closer tempo)

| Corpus & measure | Days | Ep | Calls | Moment (`<= 5 s`) | Episode (`> 15 s`) | Same day (other ep) | Other days | `step_moment` (`ep - mom`) [95% CI] | `p_perm` | `step_episode` (`day - ep`) [95% CI] | Moment share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- | ---: |
| **S01 kind-centered** | 13 | 111 | 2,124 | 0.30751 | 0.35532 | 0.48390 | 0.54271 | **`+0.04781 [+0.01579, +0.08279]`** | 0.001 | `+0.12857 [+0.05902, +0.20045]` | 20.3% |
| **S01 same-kind only** | 13 | 89 | 1,125 | 0.22235 | 0.28520 | 0.45563 | 0.59910 | **`+0.06285 [+0.01027, +0.11709]`** | 0.001 | `+0.17043 [+0.09726, +0.25588]` | 16.7% |
| S01 raw `ln(mean_ICI)` | 13 | 111 | 2,124 | 0.37178 | 0.42395 | 0.58348 | 0.68302 | `+0.05217 [+0.00383, +0.10374]` | 0.001 | `+0.15953 [+0.08468, +0.23628]` | 16.8% |
| **S19A kind-centered** | 14 | 119 | 1,799 | 0.27842 | 0.34711 | 0.46728 | 0.49907 | **`+0.06869 [+0.01306, +0.15084]`** | 0.001 | `+0.12017 [+0.03816, +0.20626]` | 31.1% |
| **S19A same-kind only** | 14 | 85 | 860 | 0.20877 | 0.28240 | 0.44680 | 0.55180 | **`+0.07364 [+0.00820, +0.16096]`** | 0.001 | `+0.16439 [+0.06871, +0.26495]` | 21.5% |
| S19A raw `ln(mean_ICI)` | 14 | 119 | 1,799 | 0.36535 | 0.41249 | 0.57419 | 0.65250 | `+0.04713 [-0.02112, +0.13877]` | 0.015 | `+0.16171 [+0.07024, +0.24830]` | 16.4% |

- **Stability:** On `S01` kind-centered, `step_moment` is positive on `10/13` days, call-equal `+0.05354`, and every leave-one-day-out stays between `+0.03689` and `+0.05546`. On `S19A` kind-centered, `10/14` days, call-equal `+0.03924`, leave-one-day-out `[+0.03399, +0.07675]`.
- **Episode still dominates:** Even though the `< 5 s` step is real, **55–69% of total excess** still sits at the episode and day scales (`step_episode = +0.12857` on `S01`, `+0.12017` on `S19A`), reinforcing [T-1560](agreement-scale.md)'s rule to benchmark against the episode, not other days.

## Post-hoc falsification checks (`posthoc_falsify.py`)

1. **Within-episode circular-shift null (199 draws, seed `2026`, preserving each caller's own temporal autocorrelation):**
   - `S01`: observed `+0.04781` vs circular-shift null mean `+0.00199`, **`p_circ = 0.010`**.
   - `S19A`: observed `+0.06869` vs circular-shift null mean `-0.00130`, **`p_circ = 0.020`**.
   - So the `< 5 s` tempo closeness is **not** an artifact of slow independent drift by each caller.
2. **Past 5 s vs. Future 5 s symmetry (calls having both past-5 s and future-5 s other-caller neighbors plus `> 15 s` episode neighbors):**
   - `S01` (`13` days, `1,706` calls): `past_5s = 0.31676`, **`future_5s = 0.31090`**, `ep_>15s = 0.35764` (`future - past = -0.00585`; `ep - past = +0.04088`, `ep - future = +0.04674`).
   - `S19A` (`14` days, `1,423` calls): `past_5s = 0.27986`, **`future_5s = 0.27276`**, `ep_>15s = 0.34036` (`future - past = -0.00710`; `ep - past = +0.06050`, `ep - future = +0.06760`).
   - **Interpretation:** Because calls 5 s *after* are at least as close as calls 5 s *before*, this test establishes **time-symmetric short-timescale (`<= 5 s`) tempo co-variation**, **not** one-way answering.

## Limits and next decisive test

- **Shared underlying Dominica deployments:** `S01` and `S19A` overlap heavily on 2014–2016 Dominica recordings, so `S19A` is a cross-check of table/bout/duplicate handling, not an independent ocean.
- **Retrospective caller labels:** As in [T-1560](agreement-scale.md), one whale split across two `Whale` labels would create symmetric `< 5 s` tempo closeness.
- **Next decisive test:** Repeat the `< 5 s` vs `> 15 s` tempo test and past-vs-future check on **independently localized callers** (e.g. stereo or multi-tag deployments where caller identity is separated acoustically) on untouched encounters.
