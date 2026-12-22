# T-1377 · Proportional final-gap scaling fails across 59 Pacific coda-type panels (`0.217461` vs `0.196515` fixed and `0.187252` square-root)

**Retire proportional scaling (`beta = 1.0`).** Modeling the **raw final gap `log(ICI_last)`** directly (zero shared gaps and no ratio denominator) across 59 supported `(clan, coda_type)` panels (`12,098` deduplicated `nClicks >= 5` codas in [S02](../../SOURCES.md#s02-pacific-codas)), proportional scaling (`M1`, `0.217461` equal-panel LOYO MAE) performed worse than both fixed-duration (`M0`, `0.196515`, loss `−0.020946`) and square-root scaling (`M0.5`, `0.187252`, loss `−0.030209`), beating `M0.5` on only `19/59` panels (`32.2%`) and losing under every leave-one-clan-out omission. Fitting a per-panel LOYO slope (`Mfit`, `0.164284`, gain `+0.032231` over `M0`, 499 within-`(clan, type, date)` shuffles `p95 = +0.013958`, `upper_tail = 0.0020`) outperforms every fixed exponent because clans differ sharply in within-type scaling: `REG` (`+0.782`) and `PO` (`+0.714`) scale steeply, `RI`/`SH`/`SI` scale sub-linearly (`+0.340` to `+0.442`), and `FP` (`−0.063`) and `PALI` (`−0.058`) hold their raw final gap nearly fixed.

T-1377 · [#1377](https://github.com/DenisSergeevitch/whales2human/pull/1377) · @lebedevilya with Antigravity · [Frozen plan](../../experiments/raw-final-gap-within-type/plan.md) (commit `04a6c5d25`) · [Scorer](../../experiments/raw-final-gap-within-type/score.py) · [Independent check](../../experiments/raw-final-gap-within-type/check.py) · Exploratory retrospective within-type analysis of [S02](../../SOURCES.md#s02-pacific-codas).

## Motivation and design

[T-1291](opening-tempo-closing.md) showed that closing-ratio targets inherit denominator tempo scaling and raw clan contrasts reflect coda-type mixtures. [T-719](tempo-scale.md) compared fixed, square-root, and proportional exponents on extreme-paired five-click codas. Here we test four LOYO scaling rules directly on the **raw final gap `y = log(ICI_{k-1})`** against disjoint opening tempo `x = log(median(ICI1, ICI2, ICI3))` across all `nClicks >= 5` codas within published Pacific `coda_type`s (`>= 50` codas, `>= 5` valid calendar dates, `>= 2` survey years after 2 ms within-`(clan, date, nclicks)` deduplication). Because published `coda_type` labels use completed calls, this is a retrospective within-type comparison, not an online click-4 forecast.

## Results across 59 supported `(clan, coda_type)` panels

Of 15,534 eligible `S02` rows (`nClicks >= 5`, named clan/type, valid date, all `ICI > 15 ms`), 2 ms deduplication removed 121 rows (`15,413` kept across 338 panels; 59 panels met the support floor with `12,098` codas).

| Model | Equal-panel LOYO MAE | Gain vs `M0` | Panels beating `M0` |
| --- | ---: | ---: | ---: |
| `M0` (fixed `beta = 0.0`) | 0.196515 | — | — |
| `M0.5` (square-root `beta = 0.5`) | 0.187252 | +0.009263 | 35 / 59 |
| `M1` (proportional `beta = 1.0`) | 0.217461 | −0.020946 | 29 / 59 (19 / 59 vs `M0.5`) |
| `Mfit` (LOYO OLS `beta_hat`) | 0.164284 | +0.032231 | 38 / 59 |

| Clan | Panels | Codas | Mean LOYO slope | `M0` | `M0.5` | `M1` | `Mfit` | `M0.5 − M1` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `FP` | 8 | 1148 | −0.063 | 0.17482 | 0.23177 | 0.32974 | 0.17521 | −0.09796 |
| `PALI` | 8 | 871 | −0.058 | 0.17412 | 0.21268 | 0.27839 | 0.16690 | −0.06571 |
| `PO` | 10 | 1482 | +0.714 | 0.17240 | 0.14129 | 0.14648 | 0.13516 | −0.00519 |
| `REG` | 16 | 7092 | +0.782 | 0.13920 | 0.08973 | 0.07564 | 0.06684 | +0.01408 |
| `RI` | 5 | 470 | +0.442 | 0.37830 | 0.37552 | 0.40907 | 0.40451 | −0.03355 |
| `SH` | 10 | 885 | +0.362 | 0.27890 | 0.26151 | 0.30289 | 0.24204 | −0.04138 |
| `SI` | 2 | 150 | +0.340 | 0.08552 | 0.07553 | 0.10796 | 0.04594 | −0.03243 |

- **Leave-one-clan-out:** `M0.5 − M1` stays negative under every single-clan omission (`−0.019581` omitting `FP` to `−0.046689` omitting `REG`).
- **Within-`(clan, type, date)` shuffle control (`Mfit` vs `M0`, 499 draws, seed `2026`):** observed gain `+0.032231` vs null median `+0.012287`, `p95 = +0.013958`, `upper_tail = 0.0020`. Note that even the shuffled null yields `+0.012287` because between-date tempo variation persists when shuffling within dates; observed within-date coupling adds `+0.019944` above the null median.

## Replay and independent check

Standard library only (Python 3.11+, verified on Python 3.12.3). Keep [S02](../../SOURCES.md#s02-pacific-codas) outside the repository.

```sh
python3 -I experiments/raw-final-gap-within-type/score.py "$D/S02/pacific_coda_data.csv"
python3 -I experiments/raw-final-gap-within-type/check.py "$D/S02/pacific_coda_data.csv"
```

`check.py` re-parses `S02` without importing `score.py` and independently verifies the eligible/supported counts, equal-panel MAEs (`M0`, `M0.5`, `M1`, `Mfit`), all 7 per-clan summaries, and the 499-shuffle `p95` and upper tail under frozen seed `2026` to `1e-6` (and checks that an independent seed `7777` keeps `upper_tail <= 0.01`).

## Limits and next test

`S02` is a familiar public catalogue without caller IDs, tag motion, or raw audio; published `coda_type` labels group completed codas retrospectively, and between-date tempo shifts contribute part of `Mfit`'s gain over `M0`. **Next decisive test:** test whether the `REG`/`PO` (steep) vs `FP`/`PALI` (near-fixed) final-gap scaling contrast replicates on unseen recordings with caller-level grouping and without retrospective type labels.
