# Pacific −4%/decade tempo trend flips positive under region control; Dominica within-unit trend not shown over 2005–2016

**Verdict:** Confounded / not shown (extends [T-1421](../current/tempo-decades.md)'s stated limits; retires no T-1421 claim). [T-1421](../current/tempo-decades.md) judged multi-decade tempo creep "Not shown" overall (`p = .14`) while noting a `−4.4%/decade` (`p = .037`) Pacific lead across 60 clan-years and flagging two confounds: Pacific clans were sampled in different regions in different decades, and Dominica year-to-year swings mix different social units. Controlling for geographic region (`loc`) and `coda_type` on [S02](../../SOURCES.md#s02-pacific-codas) flips the Pacific slope from `−4.51%/decade` to **`+1.28%/decade` (`p = 0.295`, 106 panels, 400 panel-years, positive under every leave-one-clan-out)**. Within known social `Unit`s in [S01](../../SOURCES.md#s01-dominica-dialogues) `DominicaCodas.csv` (`2005–2016`, 11-year span, shorter than T-1421's ~20-year requirement), shortening is **not shown / inconclusive**: `1+1+3` slopes **`+12.31%/decade` (`p = 0.237`, 5 units)** and `(Unit, CodaType)` slopes **`+21.09%/decade` (33 panels)**, without excluding a `−4%/decade` effect.

2026-12-23 · exploratory (reanalysis on reused S02 and S01) · @lebedevilya · [#1854](https://github.com/DenisSergeevitch/whales2human/pull/1854) · [Plan](../../experiments/tempo-decades-confounds/plan.md) frozen in `6b6cab0b7` before scoring · [Score](../../experiments/tempo-decades-confounds/score.py) · [Check](../../experiments/tempo-decades-confounds/check.py)

## Test A · Pacific `S02` (`21,686` kept codas, `min >= 3` years and `>= 5`-year span)

| Panel definition | Panels | Panel-years | Years | Mean `% / decade` (perm `p`) | Median `% / decade` (perm `p`) | Leave-one-clan-out range |
| --- | ---: | ---: | --- | --- | --- | --- |
| `(clan)` | 7 | 60 | 1978–2017 | `−4.51%` (`0.062`) | `−2.50%` (`0.411`) | `[−6.75%, −2.29%]` |
| `(clan, coda_type)` | 277 | 1,530 | 1978–2017 | `−3.04%` (`0.001`) | `−2.91%` (`0.001`) | `[−3.54%, −2.47%]` |
| `(clan, loc)` | 5 | 22 | 1978–2014 | **`+1.28%`** (`0.715`) | `+3.09%` (`0.556`) | `[−0.66%, +5.27%]` |
| **`(clan, loc, coda_type)` (primary)** | **106** | **400** | **1978–2014** | **`+1.28%` (`0.295`)** | **`+1.31%` (`0.303`)** | **`[+0.11%, +5.73%]`** |
| Post-2000 `(clan, coda_type)` | 145 | 683 | 2000–2014 | `−4.02%` (`0.011`) | `−3.58%` (`0.036`) | `[−4.58%, −2.17%]` |
| Post-2000 `(clan, loc, coda_type)` | 13 | 39 | 2000–2014 | `−6.99%` (`0.314`) | `−5.93%` (`0.413`) | n/a (1 clan) |

Leave-one-clan-out on `(clan, loc, coda_type)`: `FP +0.77%`, `PO +1.35%`, `REG +0.87%`, `RI +0.11%`, `SH +5.73%`. The negative Pacific slope disappears and reverses sign as soon as region (`loc`) is held constant.

## Test B · Dominica `S01/DominicaCodas.csv` (`6,312` kept codas, `min >= 3` years and `>= 4`-year span)

| Panel definition | Panels | Panel-years | Years | Mean `% / decade` (perm `p`) | Median `% / decade` (perm `p`) | Leave-one-unit-out range |
| --- | ---: | ---: | --- | --- | --- | --- |
| `1+1+3` pooled | 1 | 7 | 2005–2016 | `+15.24%` (`0.008`) | `+19.31%` (`0.099`) | n/a |
| **`(Unit)` on `1+1+3`** | **5** | **19** | **2005–2016** | **`+12.31%` (`0.237`)** | **`+17.59%` (`0.196`)** | **`[+7.15%, +19.73%]`** |
| **`(Unit, CodaType)`** | **33** | **114** | **2005–2016** | **`+21.09%` (`0.007`)** | **`+21.49%` (`0.009`)** | **`[+13.12%, +28.34%]`** |

Leave-one-unit-out on `(Unit)` for `1+1+3`: `A +12.02%`, `F +12.50%`, `J +10.12%`, `N +19.73%`, `U +7.15%`. On `(Unit, CodaType)`: `A +22.25%`, `F +13.12%`, `J +28.34%`, `N +20.15%`, `U +20.04%`.

## Limits (Dominica remains inconclusive; do not read Test B as excluding −4%/decade or proving slowing)

- **Short span and no exclusion of −4%/decade:** On `DominicaCodas.csv` (`2005–2016`, 11 years — shorter than T-1421's ~20-year requirement), `+12.31%/decade` (`p = 0.237`) is a nonsignificant test against zero and does **not** exclude a `−4%/decade` shortening. It leaves the Dominica within-unit trend **not shown / inconclusive**.
- **Independent-panel permutation is anti-conservative when types co-vary by year:** Permuting years independently per `(clan, coda_type)` or `(Unit, CodaType)` panel treats multiple coda types recorded in the same year as independent. That strengthens the negative verdict on Test A (even under a liberal permutation, `(clan, loc, coda_type)` has `p = 0.295` and the wrong sign `+1.28%`), and means Test B's `p = 0.007` should **not** be read as evidence of a true `+21%/decade` slowing over 11 years.
- **Sparse repeat-location sampling in `S02`:** Only 5 `(clan, loc)` pairs span `>= 3` years and `>= 5` years, and only 1 clan qualifies post-2000 with `loc` controlled.
- **Reused catalogues:** Both `S02` and `S01` have been used across prior analyses here; testing a multi-decade drift still requires long-running digital recordings of the same units/regions, as noted in [T-1421](../current/tempo-decades.md).
