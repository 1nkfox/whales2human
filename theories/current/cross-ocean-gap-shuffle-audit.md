# T-2578 · Cross-ocean coda tempo-rhythm coupling vs. the within-cell gap-position shuffle null

**Verdict:** **Cross-gap coupling exceeds the within-cell gap-position shuffle null (`EXCEEDS_SHUFFLE_NULL`), but the shuffle null exposes major marginal-skew confounding in zero-null tests.** Following `@DenisSergeevitch`'s finding in [T-2462](https://github.com/DenisSergeevitch/whales2human/pull/2462) (where `S03`'s `rho = −0.4088` did not exceed its gap-shuffle null of `−0.3975`), we ran a frozen 1,000-iteration within-cell gap-position shuffle audit across all four catalogues from [T-2459](https://github.com/DenisSergeevitch/whales2human/pull/2459) (`S02` Pacific, `S782M` Mediterranean, `S01` Caribbean with parsed dates and `*NOISE*` excluded, and cross-tag deduplicated `S19A` Dominica single wearers):
- **Two of three ocean catalogues pass the frozen uneven-coda gate (`p_shuf <= .0125`, `abs(delta_rho) >= 0.05`, and surviving `min_ICI > 0.050 s`) — in opposite directions:** `S782M` Mediterranean uneven (`obs = −0.1946` vs `shuf = −0.0575 ± 0.0159`, **`delta_rho = −0.1371`, `p_shuf = .0010`**; `min_ICI > 0.050 s`: `−0.1130`, `p = .0010`; `IQR`: `−0.1571`, `p = .0010`) and `S01` Caribbean uneven (`obs = +0.1630` vs `shuf = +0.0682 ± 0.0185`, **`delta_rho = +0.0947`, `p_shuf = .0010`**; `min_ICI > 0.050 s`: `+0.1014`, `p = .0010`; `IQR`: `+0.0570`, `p = .0020`). Deduplicated `S19A` single wearers (overlapping `S01` 2014–2016) likewise exceed their shuffle null (`obs = +0.1928` vs `shuf = +0.0474 ± 0.0380`, **`delta_rho = +0.1454`, `p_shuf = .0010`**; `min_ICI > 0.050 s`: `+0.1515`, `p = .0010`).
- **Crucial methodological caveat (where zero-null tests misled):** In `S02` Pacific uneven codas (90 dates, 4,526 codas), **85% of the apparent `−0.3195` correlation is explained by independent marginal gap skew (`shuf = −0.2726 ± 0.0133`)**, leaving `delta_rho = −0.0468` (`p_shuf = .0030`, below `0.05`, and vanishing completely on `IQR`: `−0.1998` vs `−0.1895`, `p_shuf = .486`), though `min_ICI > 0.050 s` retains `delta_rho = −0.0750` (`p = .0010`). Likewise, `S782M` even codas (`−0.1609` vs `−0.1748`, `p_shuf = .663`) are 100% explained by the shuffle null. Conversely, `S02` **even** codas (`obs = −0.1531` vs `shuf = −0.0196`, **`delta_rho = −0.1335`, `p_shuf = .0010`**) show strong negative excess that survives `min_ICI > 0.050 s` (`−0.1396`, `p = .0010`). By contrast, `S01` uneven **excluding `1+1+3`** (`obs = −0.4737` vs `shuf = −0.3660`, `delta_rho = −0.1077`, `p_shuf = .0040`) **does not hold up under the short-gap filter (`min_ICI > 0.050 s`)**: 19 cells on 16 dates (417 codas) remain, giving `obs = −0.4448` vs `shuf = −0.3816 ± 0.0371` (`delta_rho = −0.0632`, `p_shuf = .0919`).

- **PR:** [#2578](https://github.com/DenisSergeevitch/whales2human/pull/2578) · **Owner:** @kviz781 · **Date:** 2026-12-24
- **Parent tracks:** [T-2459](https://github.com/DenisSergeevitch/whales2human/pull/2459) and [T-2462](https://github.com/DenisSergeevitch/whales2human/pull/2462)
- **Frozen plan:** [experiments/cross-ocean-gap-shuffle-audit/plan.md](../../experiments/cross-ocean-gap-shuffle-audit/plan.md) committed before scoring in [`95978f5c0`](https://github.com/kviz781/whales2human/commit/95978f5c0)
- **Primary scorer:** [experiments/cross-ocean-gap-shuffle-audit/score.py](../../experiments/cross-ocean-gap-shuffle-audit/score.py)
- **Independent stdlib checker:** [experiments/cross-ocean-gap-shuffle-audit/check.py](../../experiments/cross-ocean-gap-shuffle-audit/check.py) (`max_obs_diff = 5.551e-17 < 1e-9`, `max_shuf_diff = 0.0020 < 0.02` across all 12 cohort/subset checks)
- **Stage / scope:** Exploratory Stage 2 methodological audit on reused coda catalogues (zero listener claim). `README.md` discovery table and `assets/progress.json` unchanged.

## Primary results: observed `rho(tempo, SD(ln ICI))` vs. 1,000 within-cell gap-position shuffles

Inside each qualifying `(date, group_key, coda_type)` cell (`n >= 10`, `*NOISE*` excluded, `S01` dates normalized `/` -> `-`, `S19A` cross-tag `Focal == 1` duplicates removed within `<= 2 ms`), `SD(ln ICI)` uses the sample standard deviation (`ddof = 1`), and each coda type's even/uneven class (`median SD(ln ICI) < 0.25` vs `>= 0.25`) is fixed once from all eligible codas and held unchanged under the `min_ICI > 0.050 s` guard. Note that the frozen gate is two-sided, so the two passing catalogues (`S782M` negative, `S01` positive) exceed the shuffle null in opposite directions rather than sharing one sign. Inside each cell, each gap column `j = 0..m-1` is independently permuted across codas 1,000 times (`seed = 20261224`):

| Cohort | Subset | Cells (Dates, Codas) | Observed `rho` | Shuffle mean ± SD | Excess `delta_rho` | `p_shuf` (2-sided) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| **S02 Pacific** | All | 420 (146, 12,215) | −0.2553 | −0.1612 ± 0.0111 | **−0.0941** | .0010 |
| **S02 Pacific** | Even | 215 (93, 7,689) | −0.1531 | −0.0196 ± 0.0154 | **−0.1335** | **.0010** |
| **S02 Pacific** | Uneven | 205 (90, 4,526) | −0.3195 | −0.2726 ± 0.0133 | −0.0468 | .0030 |
| **S782M Mediterranean** | All | 123 (56, 2,782) | −0.1674 | −0.0560 ± 0.0159 | **−0.1114** | .0010 |
| **S782M Mediterranean** | Even | 28 (15, 521) | −0.1609 | −0.1748 ± 0.0315 | +0.0139 | .6633 |
| **S782M Mediterranean** | **Uneven** | 95 (52, 2,261) | −0.1946 | −0.0575 ± 0.0159 | **−0.1371** | **.0010** |
| **S01 Caribbean** | All | 148 (81, 6,692) | +0.0459 | +0.0474 ± 0.0151 | −0.0015 | .9211 |
| **S01 Caribbean** | Even | 79 (57, 2,745) | −0.0401 | +0.0097 ± 0.0199 | −0.0498 | .0090 |
| **S01 Caribbean** | **Uneven** | 69 (55, 3,947) | +0.1630 | +0.0682 ± 0.0185 | **+0.0947** | **.0010** |
| **S19A Dominica wearers** *(overlaps S01)* | All | 29 (13, 1,122) | +0.1510 | +0.1246 ± 0.0301 | +0.0264 | .3746 |
| **S19A Dominica wearers** *(overlaps S01)* | Even | 13 (9, 288) | +0.1024 | +0.1733 ± 0.0442 | −0.0709 | .1129 |
| **S19A Dominica wearers** *(overlaps S01)* | **Uneven** | 16 (10, 834) | +0.1928 | +0.0474 ± 0.0380 | **+0.1454** | **.0010** |

## Pre-specified guards (`min_ICI > 0.050 s`, `IQR(ln ICI)`, and `S01` without `1+1+3`)

| Guard | Cohort & Subset | Cells (Dates, Codas) | Observed `rho` | Shuffle mean ± SD | Excess `delta_rho` | `p_shuf` (2-sided) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| **`min_ICI > 0.050 s`** | `S02` Even | 214 (92, 7,650) | −0.1365 | +0.0032 ± 0.0155 | **−0.1396** | **.0010** |
| **`min_ICI > 0.050 s`** | `S02` Uneven | 145 (71, 3,402) | −0.3284 | −0.2534 ± 0.0158 | **−0.0750** | **.0010** |
| **`min_ICI > 0.050 s`** | `S782M` Uneven | 50 (33, 1,363) | −0.3746 | −0.2617 ± 0.0222 | **−0.1130** | **.0010** |
| **`min_ICI > 0.050 s`** | `S01` Uneven | 67 (55, 3,911) | +0.1702 | +0.0688 ± 0.0184 | **+0.1014** | **.0010** |
| **`min_ICI > 0.050 s`** | `S19A` Uneven | 15 (10, 799) | +0.1946 | +0.0431 ± 0.0405 | **+0.1515** | **.0010** |
| **`IQR(ln ICI)`** | `S02` Even | 215 (93, 7,689) | −0.1388 | −0.0052 ± 0.0164 | **−0.1336** | **.0010** |
| **`IQR(ln ICI)`** | `S02` Uneven | 205 (90, 4,526) | −0.1998 | −0.1895 ± 0.0148 | −0.0103 | .4855 |
| **`IQR(ln ICI)`** | `S782M` Uneven | 95 (52, 2,261) | −0.1976 | −0.0405 ± 0.0167 | **−0.1571** | **.0010** |
| **`IQR(ln ICI)`** | `S01` Uneven | 69 (55, 3,947) | +0.1945 | +0.1375 ± 0.0181 | **+0.0570** | **.0020** |
| **`IQR(ln ICI)`** | `S19A` Uneven | 16 (10, 834) | +0.2512 | +0.1122 ± 0.0429 | **+0.1390** | **.0010** |
| **Excl. `1+1+3`** | `S01` Uneven | 21 (18, 453) | −0.4737 | −0.3660 ± 0.0335 | **−0.1077** | **.0040** |
| **Excl. `1+1+3` & `min_ICI > 0.050 s`** | `S01` Uneven | 19 (16, 417) | −0.4448 | −0.3816 ± 0.0371 | −0.0632 | .0919 |

## What this audit settles and what remains open

1. **Zero-null tests overstate coupling massively:** Independent marginal gap skew alone generates `rho = −0.2726` in `S02` uneven (85% of the observed `−0.3195`, and 100% of `IQR`), `−0.1748` in `S782M` even (100% of observed), and `−0.3660` in `S01` non-`1+1+3` uneven. Future tempo-spread analyses must always test against the within-cell gap-position shuffle null rather than zero.
2. **Real cross-gap coupling exists in opposite directions across catalogues:** After subtracting the shuffle null and applying the `min_ICI > 0.050 s` short-gap filter, `S782M` uneven (`−0.137`, filtered `−0.113`, `p = .0010`) and `S02` even (`−0.133`, filtered `−0.140`, `p = .0010`) show negative cross-gap excess, whereas `S01` uneven (`+0.095`, filtered `+0.101`, `p = .0010`) and single-wearer `S19A` uneven (`+0.145`, filtered `+0.152`, `p = .0010`, dominated by `1+1+3`) show positive cross-gap excess. The `S01` uneven subset excluding `1+1+3` (`−0.108`, `p = .0040` unfiltered) does **not** hold up under `min_ICI > 0.050 s` (`−0.063`, `p = .0919`, 19 cells / 16 dates), so it is not evidence of a within-catalogue sign flip surviving short-gap screening.
3. **Limits and next step:** `S02`, `S782M`, and `S01` pool unidentified callers within dates (so within-date caller mixtures could contribute to cross-gap covariance), and `S19A` overlaps `S01`. The next decisive test is single-caller tagged deployments outside Dominica (`>= 10` dates) scored directly against the within-cell gap-position shuffle null.

## Verification

- `score.py --self-test` passed: independent skewed log-gaps gave `obs = −0.814` vs `shuf = −0.814` (`p = .990`), while planted cross-gap elasticity gave `obs = −0.986` vs `shuf = −0.764` (`p = .0033`).
- Independent pure-Python stdlib `check.py` (no NumPy/pandas/SciPy) verified all four SHA-256 digests, all eligible coda/cell/date counts, observed `obs_mean_rho` to `max_obs_diff = 5.551e-17 < 1e-9`, and an independent 200-iteration stdlib gap-shuffle null to `max_shuf_diff = 0.0020 < 0.02` across all 12 cohort/subset checks.
