# Fixed-ms click-timing tolerance does not generalize beyond Regular to the other six Pacific clans

**Verdict:** Retired for a Pacific-wide fixed-ms tolerance rule. On [S02](../../SOURCES.md#s02-pacific-codas) (402 `(date, clan, coda_type, nclicks)` groups, 10,581 calls of 5–10 clicks, 130 dates), [T-1427](../current/weber.md)'s practical recommendation — use a fixed-millisecond tolerance instead of a fixed percentage — replicates in **Regular (`REG`)** (`delta NLL = +0.06165 [+0.01999, +0.10729]`, median scatter `7.96 ms`), but **fails in the other six Pacific clans combined** (`delta NLL = +0.00201 [-0.09302, +0.10622]`, 3–3 clan split, median scatter `19.97 ms`).

2026-12-23 · exploratory (reanalysis on reused S02; as-marked catalogue tolerance) · @lebedevilya · [#1843](https://github.com/DenisSergeevitch/whales2human/pull/1843) · [Plan](../../experiments/weber-all-clans/plan.md) frozen in `0484b25b4` before scoring · [Score](../../experiments/weber-all-clans/score.py) · [Check](../../experiments/weber-all-clans/check.py)

## Why this was tested

[T-1427](../current/weber.md) tested even calls (`max/min < 1.3`) and found that as-marked scatter (~7–9 ms) is closer to fixed milliseconds than a fixed percentage in Dominica and the Pacific Regular clan, which supplied 6,147 of 6,391 Pacific calls. Excluding `REG`, `T-1427` had only 244 even calls (`beta_marked = +0.63 [+0.12, +1.17]`). Using leave-one-call-out rhythm templates (`p_{i,k} = s_i * G_{k,-i}`, `r_{i,k} = g_{i,k} - p_{i,k}` in ms, scaled by `m/(m-1)` for the duration constraint) avoids short-gap division bias and lets us test all 7 Pacific clans and both even and uneven rhythmic codas (`402` groups, `10,581` calls, `4,293` outside `REG`).

## Main results (leave-one-date-out Gaussian NLL and as-marked `beta`)

`delta = NLL(M_pct) - NLL(M_ms)` in nats/gap (positive favors fixed-ms; 999 date-cluster bootstrap 95% CIs, seed `2026`).

| Subset | Dates | Groups | Calls | `M_ms` | `M_pct` | `M_fit` | `delta` (`M_pct - M_ms`) | LODO `beta` | Between-group RMS `beta` | Median error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- | --- |
| **All 7 clans** | 130 | 402 | 10,581 | 4.40357 | 4.46816 | 4.32185 | `+0.06459 [-0.02804, +0.17430]` | +0.422 | `+0.317 [-0.058, +0.619]` | 12.52 ms (7.46%) |
| **Regular (`REG`)** | 46 | 172 | 6,288 | 3.72970 | 3.79135 | 3.73081 | **`+0.06165 [+0.01999, +0.10729]`** | +0.229 | `+0.234 [-0.227, +0.389]` | 7.96 ms (4.10%) |
| **Non-Regular (6 clans)** | 84 | 230 | 4,293 | 4.74418 | 4.74619 | **4.61908** | **`+0.00201 [-0.09302, +0.10622]`** | +0.489 | `+0.372 [+0.198, +0.562]` | 19.97 ms (11.96%) |
| Even (`ratio < 1.3`) | 61 | 181 | 6,354 | 3.64251 | 3.66039 | 3.62470 | `+0.01788 [-0.04688, +0.07360]` | +0.397 | `+0.367 [-0.293, +0.565]` | 8.10 ms (4.17%) |
| Uneven (`ratio >= 1.3`) | 82 | 221 | 4,227 | 4.75757 | 4.75323 | **4.63354** | `-0.00433 [-0.10740, +0.09602]` | +0.496 | `+0.351 [+0.170, +0.522]` | 20.56 ms (12.27%) |
| Non-Reg uneven | 78 | 213 | 4,055 | 4.75405 | 4.75786 | **4.62869** | `+0.00381 [-0.09703, +0.11069]` | +0.487 | `+0.332 [+0.139, +0.506]` | 20.39 ms (12.17%) |

### Per-clan LODO NLL split (non-Regular clans split 3–3)

- **Favor fixed-ms (3/6 non-Regular):** `FP` (`+0.17915 [+0.02410, +0.36863]`, `lodo_beta +0.342`), `SI` (`+0.09165 [+0.02211, +0.13164]`, `+0.310`), `SH` (`+0.19949 [-0.04258, +0.45883]`, `+0.287`).
- **Favor fixed-% (3/6 non-Regular):** `RI` (`-0.16093 [-0.37498, -0.04520]`, `+0.650`, CI excludes 0), `PO` (`-0.05081 [-0.11937, +0.03334]`, `+0.697`), `PALI` (`-0.03068 [-0.12662, +0.07792]`, `+0.588`).

### Within-uneven-coda gap-position scaling & MAD check

- Inside the same uneven coda (controlling for group fixed effects across gap positions `k`), longer gaps have substantially larger ms scatter than shorter gaps: **`pos_beta = +0.528 [+0.451, +0.613]`** across all 221 uneven groups (`+0.527 [+0.448, +0.614]` across 213 non-Regular uneven groups, 4,055 calls, 78 dates), excluding both `0` (fixed-ms) and `1` (fixed-%).
- Outlier-resistant `MAD` between-group `beta` reproduces the `RMS` result: `NON_REG_6_CLANS` `+0.376 [+0.192, +0.570]` vs `RMS +0.372 [+0.198, +0.562]`.

## Practical takeaway and limits

- **Do not apply a single 7–9 ms fixed tolerance across the Pacific.** Fixed-ms works for `REG` even codas (~8 ms), but outside `REG` typical scatter is ~20 ms, fixed-ms and fixed-% tie (`+0.00201`), clans split 3–3 (`RI` significantly favors fixed-%), and an intermediate power-law (`sigma ~ gap^0.5`, `M_fit = 4.61908`) beats both extremes by ~0.125 nats/gap out-of-sample.
- **As-marked only (not a biological clock claim):** Marking error on `S02` is unknown and may vary with gap length, clan, or recording quality. Separating whale timing variance from annotation error still requires sub-millisecond audio re-marking, as noted in [T-1427](../current/weber.md).
- **Reused catalogue:** `S02` has been used across prior timing analyses here; pre-registration (`0484b25b4`) prevents p-hacking on this test but does not make `S02` an independent fresh ocean.
