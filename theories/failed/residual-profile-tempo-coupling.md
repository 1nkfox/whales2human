# T-2673 · Residual-Profile Surrogate Test of Coda Tempo-Rhythm Coupling (`S02`, `S782M`, `S01`, `S19A`)

- **Verdict:** **`PARTIAL_OR_MIXED`** (frozen decision rule: `1/3` independent ocean catalogues pass both primary and `min_ICI > 0.050 s` gates; `S02` passes, `S782M` misses unfiltered `p_date` marginally at `0.0159` though passes strongly after `min_ICI > 0.050 s`, and `S01` is dominated by `1+1+3` with positive sign `+0.1206`, `p_date = 0.0883`, while `S01 excl. 1+1+3` flips to `−0.4360`, `p_date = 0.0003`)
- **Stage:** Stage 2 (coda-structure tempo-to-shape coupling; zero listener claim)
- **Frozen plan:** [experiments/residual-profile-tempo-coupling/plan.md](../../experiments/residual-profile-tempo-coupling/plan.md) (committed at `0c1a41eda` before scoring)
- **Code & independent verification:** [score.py](../../experiments/residual-profile-tempo-coupling/score.py) (`--self-test` PASS including no-coupling surrogate negative control) · [check.py](../../experiments/residual-profile-tempo-coupling/check.py) (pure-Python stdlib, 26/26 cohorts verified, max abs diff `1.110e-16 < 1e-9`)

## 1. Motivation & Method

Independent review of [PR #2578](https://github.com/DenisSergeevitch/whales2human/pull/2578) showed that column-shuffling gaps independently destroys *all* cross-gap dependence (both shared tempo variance and tempo-independent shape covariance), allowing a no-coupling surrogate to fire the gate. Here we test tempo-rhythm coupling directly against the **residual-profile permutation null**: inside each `(date, group_key, coda_type, m)` cell (`n >= 10`), each coda retains its exact log-tempo `T_i = mean(ln ICI_i)` while its centered residual log-profile `R_i = ln(ICI_i) - T_i` (equivalently its shape spread `S_i = SD(R_i, ddof=1)`) is randomly permuted across codas in the cell (`1,000` permutations, seed `20261224`). This preserves the exact marginal tempo distribution and exact multivariate shape covariance (subtypes, rubato, caller mixtures), breaking only tempo-to-shape coupling (`E[rho_null] = 0`).

In `--self-test`, a realistic no-coupling surrogate (two-subtype mixture + correlated multivariate shape covariance + independent tempo, `20` dates × `2` cells × `80` codas) yields `obs = −0.0054`, `delta = −0.0057`, `p_perm = 0.7285`, `p_date = 0.7506` (does **not** fire), whereas planted tempo-shape coupling yields `obs = +0.9620`, `p_perm = 0.0020`, `p_date = 0.0001`.

## 2. Primary Results (`SD(ln ICI)`, `ddof = 1`)

### Uneven Codas (Primary Test Target)

| Catalogue | Codas | Cells | Dates | `obs_mean_rho` | `null_mean` (`sd`) | `delta_rho` | `p_perm` | `p_date` | 95% Date-Bootstrap CI | Primary Gate (`<= 0.0125`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| **`S02` (Pacific)** | 4,538 | 206 | 90 | **−0.3213** | −0.0007 (0.0220) | **−0.3206** | **0.0010** | **0.0001** | `[−0.3956, −0.2415]` | **PASS** |
| **`S782M` (Med.)** | 2,407 | 99 | 54 | **−0.1496** | +0.0001 (0.0288) | **−0.1497** | **0.0010** | 0.0159 | `[−0.2644, −0.0286]` | FAIL (`p_date > 0.0125`) |
| **`S01` (Dominica)** | 3,097 | 65 | 49 | **+0.1206** | −0.0020 (0.0316) | **+0.1226** | **0.0010** | 0.0883 | `[−0.0140, +0.2513]` | FAIL (`p_date > 0.0125`) |
| `S19A` (Dom. focal, overlaps `S01`) | 575 | 6 | 4 | +0.1599 | −0.0025 (0.0890) | +0.1624 | 0.0659 | 0.5000 | `[−0.2010, +0.4522]` | (overlap check) |

### Even Codas (Comparison)

| Catalogue | Codas | Cells | Dates | `obs_mean_rho` | `delta_rho` | `p_perm` | `p_date` | 95% Date-Bootstrap CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `S02` even | 7,690 | 215 | 93 | −0.1538 | −0.1537 | 0.0010 | 0.0002 | `[−0.2192, −0.0866]` |
| `S782M` even | 579 | 30 | 16 | −0.1581 | −0.1587 | 0.0040 | 0.0590 | `[−0.3129, −0.0204]` |
| `S01` even | 1,985 | 63 | 49 | −0.0768 | −0.0774 | 0.0200 | 0.0563 | `[−0.1514, −0.0037]` |
| `S19A` even | 89 | 3 | 3 | +0.2025 | +0.2029 | 0.0699 | 0.2500 | `[+0.0415, +0.3313]` |

## 3. Pre-Registered Guards & Sensitivity Checks (Uneven Codas)

| Guard / Cohort | Codas | Cells | Dates | `obs_mean_rho` | `delta_rho` | `p_perm` | `p_date` | 95% Date-Bootstrap CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `S02` `min_ICI > 0.050 s` | 3,402 | 145 | 71 | **−0.3284** | −0.3287 | **0.0010** | **0.0001** | `[−0.4149, −0.2357]` |
| `S782M` `min_ICI > 0.050 s` | 1,407 | 50 | 33 | **−0.3619** | −0.3612 | **0.0010** | **0.0002** | `[−0.4878, −0.2293]` |
| `S01` `min_ICI > 0.050 s` | 3,037 | 61 | 49 | +0.1311 | +0.1318 | 0.0010 | 0.0654 | `[−0.0064, +0.2665]` |
| `S19A` `min_ICI > 0.050 s` | 565 | 5 | 4 | +0.1926 | +0.1894 | 0.0300 | 0.5000 | `[−0.2010, +0.5469]` |
| **`S01` excl. `1+1+3`** | 466 | 22 | 17 | **−0.4360** | −0.4369 | **0.0010** | **0.0003** | `[−0.5627, −0.2859]` |
| **`S01` excl. `1+1+3`, `> 50 ms`** | 406 | 18 | 15 | **−0.4104** | −0.4128 | **0.0010** | **0.0005** | `[−0.5493, −0.2531]` |
| `S02` `IQR` (linear quantile) | 4,538 | 206 | 90 | −0.1998 | −0.1993 | 0.0010 | 0.0001 | `[−0.2765, −0.1164]` |
| `S782M` `IQR` (linear quantile) | 2,407 | 99 | 54 | −0.1568 | −0.1569 | 0.0010 | 0.0105 | `[−0.2699, −0.0386]` |
| `S01` `IQR` (linear quantile) | 3,097 | 65 | 49 | +0.1568 | +0.1581 | 0.0010 | 0.0238 | `[+0.0256, +0.2859]` |
| `S19A` `IQR` (linear quantile) | 575 | 6 | 4 | +0.2405 | +0.2420 | 0.0060 | 0.3750 | `[−0.1845, +0.5884]` |

- **`ddof = 0` sensitivity:** Because gap count `m` is fixed within every cell, `SD(ln ICI, ddof=0) = sqrt((m - 1)/m) * SD(ln ICI, ddof=1)` is a strictly monotone rescaling inside each cell, so every Spearman `rho_c`, `obs_mean_rho`, `p_perm`, and `p_date` is identically invariant to `ddof = 0` vs `ddof = 1` (verified across all 4 catalogues).
- **Numerical tie-invariance:** `T` and `S` are rounded to `1e-12` before ranking so 1-ULP floating-point differences between `numpy` and pure-Python `math.log` never split exact ties.

## 4. Interpretation & What Survives

Under the frozen cross-ocean decision rule, the verdict is **`PARTIAL_OR_MIXED`**: only `S02` (`−0.3213`, `p_perm = 0.0010`, `p_date = 0.0001`) passes both the unfiltered primary and `min_ICI > 0.050 s` gates. However, the residual-profile permutation test cleanly resolves the methodological flaw of column-shuffling:
1. Genuine tempo-rhythm coupling (not an artifact of marginal tempo variance or tempo-independent shape covariance) is present in **Pacific `S02`** (`−0.3284` at `> 50 ms`, `p_date = 0.0001`), **Mediterranean `S782M`** once short `<= 50 ms` double-clicks are removed (`−0.3619`, `p_date = 0.0002`), and **non-`1+1+3` Dominica `S01`** (`−0.4360`, `p_date = 0.0003`; `−0.4104` at `> 50 ms`, `p_date = 0.0005`).
2. Conversely, Dominica `1+1+3` has the opposite sign (pulling pooled `S01` to `+0.1206`, `p_date = 0.0883`), confirming that tempo-to-shape coupling is **coda-type-specific rather than universal across all uneven architectures**.
