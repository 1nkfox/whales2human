# T-1290 · A caller's final-gap slowdown did not reliably forecast the recipient's turn-transition latency

**Retire this forecast.** Adding the caller's log final-gap slowdown ratio (`log(ICI_last / median(ICI_1..k-2))`) reduced equal-date MAE on `log(dt + 0.1)` by only `+0.003590` across the six `LATER` dates (from `0.952551` to `0.948961`), failing both the `+0.01` pre-registered threshold and the within-recording circular-shift control (`326/999` shifts matched or beat the observed gain, `p95 = +0.004577`, upper tail `0.3270`). On the separate 2016 deployment `sw103a` (`n = 11`), adding the ratio worsened MAE by `−0.017055`.

T-1290 · [#1290](https://github.com/DenisSergeevitch/whales2human/pull/1290) · @lebedevilya with Antigravity · [Frozen plan](../../experiments/final-gap-latency/plan.md) (commit `8d11434be`) · [Scorer](../../experiments/final-gap-latency/score.py) · [Independent check](../../experiments/final-gap-latency/check.py) · Exploratory reuse of [S19A](../../SOURCES.md#s19a-retagged-deployment).

## Motivation and design

[T-689](last-voice.md) showed that a stretched final gap did not help predict *which* role returns next on S19A and recommended testing response latency next. Here we test whether a caller's final-gap slowdown predicts *how soon* the most recent other role (`B`) starts a non-overlapping return (`0 < dt <= 8.0 s` after `A_end`), beyond `B`'s own prior pace, `A`'s duration/click-count, and local 30 s bout activity.

Using one selected tag per date from [S19A](../../SOURCES.md#s19a-retagged-deployment) (Assayag et al., SHA-256 `17b37605...9856`, matching [T-189](identity-reply.md) and [T-689](last-voice.md)), we fit standardized ridge regression (`lambda = 1.0`, free intercept) strictly on the 7 `DEV` dates and score the 6 `LATER` dates (equal date weight) and `sw103a` separately.

| Selection stage | DEV | LATER | 103a |
| --- | ---: | ---: | ---: |
| Candidate rows on selected tags | 2423 | 589 | 134 |
| Invalid or tied cue / history | 150 | 43 | 0 |
| Disputed role-1 cue or history (cross-tag ≤2 ms) | 37 | 30 | 0 |
| Earlier mark still active at A onset | 569 | 93 | 28 |
| No recent B in prior 8 s | 666 | 181 | 58 |
| No next mark within 8 s of A end | 41 | 7 | 4 |
| Next start at or before A end (overlap) | 458 | 80 | 21 |
| Invalid, tied or disputed next mark | 5 | 3 | 0 |
| Next start is A repeat | 185 | 37 | 8 |
| Next start is third role | 44 | 3 | 4 |
| **Retained non-overlapping B returns** | **268** | **112** | **11** |

Whole-file duplicate screening flagged 93 cross-tag role-1 rows across all 3,933 S19A rows. On `DEV`, the fitted standardized slope on `log_ratio` was `−0.044842` (negative, matching the turn-yielding direction) and `−0.091169` for the binary `ratio >= 1.5` variant.

## Results and controls

| Tag | n | History MAE | +Ratio MAE | Gain | +Ratio≥1.5 Gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| `sw091b` | 29 | 0.816661 | 0.819774 | −0.003113 | +0.003118 |
| `sw097a` | 10 | 0.972138 | 0.970383 | +0.001755 | +0.000352 |
| `sw100b` | 28 | 0.827092 | 0.826421 | +0.000670 | +0.000267 |
| `sw115b` | 13 | 1.196485 | 1.183955 | +0.012530 | +0.005801 |
| `sw133b` | 21 | 0.912483 | 0.912235 | +0.000248 | +0.015236 |
| `sw134a` | 11 | 0.990448 | 0.981000 | +0.009448 | −0.008100 |
| **Equal dates (`LATER`)** | **112** | **0.952551** | **0.948961** | **+0.003590** | **+0.002779** |
| Separate `sw103a` | 11 | 0.749792 | 0.766847 | −0.017055 | −0.008253 |

- **Leave-one-date-out (`LATER`):** gains stay small and positive (`+0.001802` omitting `sw115b` to `+0.004930` omitting `sw091b`).
- **Circular-shift control:** 999 nonzero circular shifts of `log_ratio` within `(Tag, REC, A_role)` (98 movable rows in 33 varying blocks, seed `2026`, fixed model) yielded null median `+0.000980`, 95th percentile `+0.004577`, and upper tail **`0.3270`** (`326/999 >= +0.003590`).
- **Focal-B / nonfocal-A subset (`LATER`, fixed predictions, `n = 32`):** History MAE `0.961990` vs `+Ratio` `0.958154` (gain `+0.003837`).
- **Notable counterexamples (CSV line locators):**
  - `sw100b` lines 2974→2975 (`sw100b001_10029`, role 3→2): stretched ending (`log_ratio = +0.573`), actual `dt = 1.435 s`, error worsened by `0.0794`.
  - `sw091b` lines 2782→2783 (`sw091b004_27401`, role 1→2): stretched ending (`log_ratio = +0.370`), actual `dt = 2.341 s`, error worsened by `0.0769`.
  - `sw100b` lines 2928→2929 (`sw100b001_93`, role 3→2): accelerated ending (`log_ratio = −0.675`), actual `dt = 0.347 s`, error worsened by `0.0523`.

## Replay and independent check

Standard library only (Python 3.11+, verified on Python 3.12.3). Keep `S19A` outside the repository.

```sh
python3 -I experiments/final-gap-latency/score.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
python3 -I experiments/final-gap-latency/check.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
```

`check.py` re-parses S19A without importing `score.py`, solves ridge via Cholesky decomposition, and independently verifies disputed/retained counts, all 6 per-date LATER gains, LODO bounds, binary `>=1.5` and focal-B/nonfocal-A subsets, `sw103a`, and the 999-draw circular-shift null (`p95` and upper tail under both frozen seed `2026` and an independent second seed stream `7777`) to `1e-6`.

## Limits and next test

All S19A dates have been examined in earlier analyses; this is an exploratory reuse of familiar annotations, not independent biological replication. Local `Whale` role numbers are deployment-local and cannot prove that `B` heard `A` or verify direct sound paths. Conditioning on observed non-overlapping `B` returns excludes overlaps and missing follow-ups. **Next decisive test:** continuous, independently localized multi-tag exchanges on unseen dates with verified direct-path arrival times at the listener.
