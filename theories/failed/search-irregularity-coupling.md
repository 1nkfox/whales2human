# T-2446 · Does a companion's irregular echolocation clicking predict irregularity in a paired whale's next 30 seconds?

**Not supported (failed causal placebo; time-symmetric shared state).** Across **6,958 directed 30-second opportunities on 8 paired dates** in [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) (after dropping all clicks within `<= 0.15` s on the paired tag), adding companion A's search-click irregularity (`IQR(ln ICI)` in bin `k`) reduced leave-one-date-out MSE for listener B's next 30-second irregularity (`irr(B, k+1)`) by **+1.90%** (`0.146721 -> 0.143929`, `ΔMSE = +0.002792`, 95% CI +1.05% to +2.80%, exact date sign-flip *p* = .00781, **8/8** positive folds, 500-shift circular-null *p*_shift = .0020, and +1.52% without Norway `2019-08-29`). **However, the pre-registered future/concurrent placebo (`A_{k+1}`) was 13× stronger** (**+27.41%**, *p* = .0039 vs **+2.14%** for past `A_k`), and a post hoc **strictly future** placebo (`A_{k+2}`, 30–60 s *after* `B_{k+1}`) was **2.4× stronger than the past** (**+4.52%**, *p* = .0039 vs **+1.85%** for `A_k`). A whale cannot listen to the future, so the apparent forecast gain reflects time-symmetric shared foraging state (and/or residual cross-tag acoustic bleeding beyond 0.15 s), not a directed listener response.

2026-12-24 · failed prediction (causal placebo counterexample, exploratory reuse on S429C) · @kviz781 with Antigravity (Gemini) · [#2446](https://github.com/DenisSergeevitch/whales2human/pull/2446) · [frozen plan](../../experiments/search-irregularity-coupling/plan.md) committed before scoring in [`0878f2238`](https://github.com/kviz781/whales2human/commit/0878f223835fb3d2259bc5470dc6efd69dc9051a) · [scorer](../../experiments/search-irregularity-coupling/score.py) · [independent stdlib checker](../../experiments/search-irregularity-coupling/check.py) · [replay](../../experiments/README.md#t-2446--cross-whale-search-click-irregularity-coupling).

## Primary result and placebos

| Test | Opportunities (dates) | Equal-date ΔMSE (rel %) | Exact *p* | Positive β_A folds |
| --- | --- | ---: | ---: | ---: |
| **Primary LODO (`A_k -> B_{k+1}`)** | 6,958 (8) | **+0.002792 (+1.90%)** | .00781 | 8 / 8 |
| Circular time-shift null (500 shifts, `>= 5` min) | 6,958 (8) | median +0.000344 (p95 +0.000839) | *p*_shift = .0020 | — |
| Without Norway `2019-08-29` | 4,912 (7) | +0.002269 (+1.52%) | .00781 | 7 / 7 |
| **Pre-registered matched placebo:** past `A_k` | 6,670 (8) | +0.003192 (+2.14%) | .00781 | 8 / 8 |
| **Pre-registered matched placebo:** concurrent `A_{k+1}` | 6,670 (8) | **+0.040917 (+27.41%)** | **.00391** | 8 / 8 |
| **Post hoc strictly-future check:** past `A_k` | 6,575 (8) | +0.002750 (+1.85%) | .00781 | 8 / 8 |
| **Post hoc strictly-future check:** future `A_{k+2}` | 6,575 (8) | **+0.006706 (+4.52%)** | **.00391** | 8 / 8 |

## Date breakdown (primary `A_k -> B_{k+1}`)

| Date | Pairs | Opportunities | M0 MSE | M1 MSE | ΔMSE (rel %) | β_A |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-29 | `sw14_119a/b` | 507 | 0.181648 | 0.178075 | +0.003573 (+1.97%) | +0.04855 |
| 2015-03-02 | `sw15_061b/c` | 585 | 0.168204 | 0.168424 | −0.000220 (−0.13%) | +0.05239 |
| 2015-03-19 | `sw15_078a/b/c/d` | 1,059 | 0.151000 | 0.149917 | +0.001083 (+0.72%) | +0.05205 |
| 2015-03-31 | `sw15_090a/b` | 798 | 0.121936 | 0.120337 | +0.001599 (+1.31%) | +0.05085 |
| 2015-04-01 | `sw15_091a/b` | 674 | 0.109034 | 0.106373 | +0.002661 (+2.44%) | +0.04935 |
| 2018-05-20 | `sw18_140a/b` | 835 | 0.162177 | 0.158862 | +0.003315 (+2.04%) | +0.04759 |
| 2019-08-29 | `sw19_241a/b` | 2,046 | 0.122606 | 0.117913 | +0.004693 (+3.83%) | +0.05160 |
| 2021-08-03 | `sw21_215a/b` | 454 | 0.157160 | 0.151532 | +0.005628 (+3.58%) | +0.04672 |

## Why this counterexample matters

Without the future placebo, `T-2446` would have passed every standard forecast gate: LODO `p = .0078`, 8/8 positive folds, circular-shift `p_shift = .0020`, and survival without the largest date (`2019-08-29`). Two factors explain why `A_{k+1}` (+27.41%) and `A_{k+2}` (+4.52%) beat `A_k` (+1.85%):
1. **Shared foraging state:** Paired whales diving in the same prey layer co-vary in click irregularity over minute timescales, so any bin closer in time to `B_{k+1}` (especially concurrent `A_{k+1}`, or future `A_{k+2}` which is not already partially absorbed by `B_k` in `M0`!) predicts `B_{k+1}` strongly.
2. **Acoustic travel time beyond 0.15 s:** At 1,500 m/s, whales 300–2,000 m apart have arrival delays of 0.2–1.3 s, so a `±0.15` s shared-click filter cannot remove all cross-tag click bleeding in `clall.txt`.

## Independent verification

An independent pure-Python stdlib checker ([`check.py`](../../experiments/search-irregularity-coupling/check.py), zero shared code, no NumPy/pandas) verified the `clall.txt` SHA-256 digest and reproduced all 6,958 directed opportunities, `ΔMSE = +0.00279164`, and exact *p* = `0.007812` to `< 1e-9`.

## Sources

- [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales): Marques et al. (2024) supplement `f35af43` / multi-site tag teams (`clall.txt`, SHA-256 `26606776...`). Inter-tag clock offsets from [`experiments/next_click.py`](../../experiments/next_click.py).
