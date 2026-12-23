# Mediterranean coda scatter favours fixed-ms over fixed-% on 4-click codas, but reverses to a tie/fixed-% lean on 5–10 click codas (T-1427 / T-1843 follow-up)

- **Status:** Exploratory cross-ocean follow-up to [T-1427](weber.md) and [T-1843](../failed/weber-all-clans.md) on the Mediterranean catalogue [S782M](../../SOURCES.md#s782m-mediterranean-dialects) (`data_MedSpermWhales_AnalysedCodas.csv`, Hersh et al. 2026, OSF `hvj6k`, CC BY-SA 4.0). Measures as-marked catalogue scatter, not a biological clock without sub-millisecond audio re-marking.
- **Plan:** Pre-registered and frozen in [plan.md](../../experiments/weber-mediterranean/plan.md) (`89094ffc6`) before scoring.
- **Owner:** @lebedevilya with Antigravity · 2026-12-23.

## Question

[T-1427](weber.md) found that as-marked click-timing scatter in Dominica (`S01`) and Pacific Regular (`REG`) even codas (~7–9 ms) is closer to fixed milliseconds than a fixed percentage. [T-1843](../failed/weber-all-clans.md) extended that test across all 7 Pacific clans (`S02`, 5–10 clicks) and found fixed-ms reproduced in `REG` (`+0.06165`) while tying fixed-% across the other 6 clans (`+0.00201`, median scatter `19.97 ms`).

Applying the exact leave-one-call-out rhythm-template and leave-one-date-out (LODO) Gaussian NLL model of `T-1843` to the Mediterranean Sea (`S782M`: Balearic `BAL` and Hellenic Trench `HEL`), does as-marked timing scatter favour fixed milliseconds (`M_ms`), fixed percentage (`M_pct`), or tie between them?

## Result (`FIXED_MS` on `4–10` clicks, driven by 4-click codas; reverses on `5–10` clicks)

On the pre-registered primary sample (`ALL_4_10_CLEAN`: `79` dates, `237` groups, `3,426` clean codas), fixed-ms beats fixed-% overall (`delta_nll = +0.23553 [+0.12650, +0.37810]`, `63/79` dates, LODO `beta_fit = +0.3894`, median RMS `19.33 ms`, MAD `14.55 ms`) and in **both** sub-basins (`BAL +0.12411`, `HEL +0.14546`), meeting the pre-registered `FIXED_MS` threshold.

**However, this advantage is driven by 4-click codas (`2,820` of `3,426` calls):** on the exact `T-1843` click-count range (`NC_5_10_CLEAN`, `5–10` clicks, `31` dates, `68` groups, `606` calls), `delta_nll` **reverses to `-0.05795 [-0.13464, +0.02274]`** (`12/31` dates favour fixed-ms, `beta_fit = +0.6019`, and within-group uneven `pos_beta = +1.0006`), echoing `T-1843`'s non-Regular Pacific result.

| Subset | Dates | Groups | Calls | Gaps | `NLL(M_ms)` | `NLL(M_pct)` | `NLL(M_fit)` | `delta_nll` (`pct - ms`) [95% CI] | Equal-date `delta_nll` (dates `> 0`) | LODO `beta_fit` | Median RMS / MAD | Uneven `pos_beta` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: |
| **`ALL_4_10_CLEAN`** (primary) | 79 | 237 | 3,426 | 11,013 | 4.66126 | 4.89679 | 4.53932 | **`+0.23553 [+0.12650, +0.37810]`** | `+0.30668` (`63/79`) | `+0.3894` | `19.33 / 14.55 ms` | `+0.6515` |
| **`NC_5_10_CLEAN`** (`T-1843` range) | 31 | 68 | 606 | 2,553 | 4.74957 | 4.69162 | 4.64387 | **`-0.05795 [-0.13464, +0.02274]`** | `-0.03272` (`12/31`) | `+0.6019` | `19.57 / 16.81 ms` | `+1.0006` |
| `ALL_4_10_WITH_CONTAM` | 81 | 252 | 3,696 | 11,886 | 4.75684 | 4.93483 | 4.62135 | `+0.17799 [+0.08203, +0.31182]` | `+0.24594` (`57/81`) | `+0.4255` | `21.48 / 15.51 ms` | `+0.6537` |
| `BAL_CLEAN` (Balearic) | 43 | 104 | 1,936 | 6,214 | 4.70240 | 4.82651 | 4.66341 | `+0.12411 [+0.07423, +0.17673]` | `+0.10426` (`33/43`) | `+0.2570` | `21.67 / 16.33 ms` | `+0.6455` |
| `HEL_CLEAN` (Hellenic) | 38 | 133 | 1,490 | 4,799 | 4.60208 | 4.74754 | 4.43288 | `+0.14546 [+0.02149, +0.32942]` | `+0.20075` (`22/38`) | `+0.4423` | `17.63 / 13.64 ms` | `+0.6566` |
| `EVEN_CLEAN` (`ratio < 1.3`) | 12 | 17 | 119 | 412 | 4.30464 | 4.62860 | 4.30613 | `+0.32396 [-0.06603, +1.07118]` | `+0.29302` (`5/12`) | `+0.1694` | `18.17 / 12.67 ms` | — |
| `UNEVEN_CLEAN` (`ratio >= 1.3`) | 78 | 220 | 3,307 | 10,601 | 4.67542 | 4.90968 | 4.55290 | `+0.23426 [+0.12887, +0.38475]` | `+0.30134` (`61/78`) | `+0.3907` | `19.35 / 14.62 ms` | `+0.6515` |

## Limits & Interpretation

- **Row hygiene (`ALL_4_10_CLEAN`):** `5,291` total rows → `4,375` eligible calls (`412` dropped for `codacontam != clean`, `412` outside `4–10` clicks, `91` within-`(date, loc, nclicks)` `<= 2 ms` duplicates, `1` short/bad gap) → `3,426` calls in `237` groups of `>= 5` calls (`949` calls in smaller groups).
- **Fitted power law beats both extremes everywhere:** `NLL(M_fit)` beats both `M_ms` and `M_pct` on `ALL_4_10_CLEAN` (`4.539` vs `4.661` / `4.897`, `beta = 0.39`) and `NC_5_10_CLEAN` (`4.644` vs `4.750` / `4.692`, `beta = 0.60`), and within-group uneven `pos_beta` is strongly positive (`+0.65` overall, `+1.00` on `5–10` clicks), showing that scatter grows with gap length at an intermediate exponent (~0.4–0.6) rather than following a pure constant-ms floor.
- **As-marked catalogue scatter only:** Like `T-1427` and `T-1843`, this cannot separate biological timing noise from annotation/marking error without sub-millisecond audio re-marking.
- **Next step:** Separate biological timing variance from click-marking error on raw Mediterranean or multi-sensor audio, and test why 4-click `3+1` codas show lower `beta_fit` (`0.39`) than 5–10 click codas (`0.60`).

## Reproduce

Python 3.11+, standard library only. Obtain `data_MedSpermWhales_AnalysedCodas.csv` ([S782M](../../SOURCES.md#s782m-mediterranean-dialects), OSF `hvj6k`, CC BY-SA 4.0) separately.

```sh
python3 -I experiments/weber-mediterranean/score.py \
  --s782m "$D/S782M/data_MedSpermWhales_AnalysedCodas.csv" \
  --out experiments/weber-mediterranean/results.json

python3 -I experiments/weber-mediterranean/check.py \
  --s782m "$D/S782M/data_MedSpermWhales_AnalysedCodas.csv"
```
