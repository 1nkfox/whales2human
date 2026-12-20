# S82R ship-noise (URN) and S58B coda-vowel depth confounding audit

**Status.** Exploratory measurement, confounding, and data-integrity audit (no discovery in [README.md](../../README.md) changed).

- **Owner:** `@antonakulov`
- **Plan:** [experiments/ship-noise-vowel-depth-plan.md](../../experiments/ship-noise-vowel-depth-plan.md)
- **Replay script:** [experiments/ship_noise_vowel_audit.py](../../experiments/ship_noise_vowel_audit.py)
- **Sources:** [S82R](../../SOURCES.md#s82r-recording-identifiers) (`Results.xlsx`, SHA-256 `eafc86ec...`, and `codasp_w_urn.csv`, SHA-256 `7da160c7...`), [S58B](../../SOURCES.md#s58b-spectral-labels) (`1,375/1,375` exact `codanum` overlap with `codasp_w_urn.csv`), and [S06](../../SOURCES.md#s06-depth-and-posture) v2 (27 DTAG `.mat` files, reading exact per-file `fs` including the `12.5 Hz` tags audited in [#295](https://github.com/DenisSergeevitch/whales2human/pull/295)).
- **Related tracks:** Directly informs [T-58](spectral-entry.md), [T-82](../failed/later-repertoire.md), [#244](https://github.com/DenisSergeevitch/whales2human/pull/244), [#293](https://github.com/DenisSergeevitch/whales2human/pull/293), and [#295](https://github.com/DenisSergeevitch/whales2human/pull/295).

## One-sentence takeaway

Across the `1,375` Dominica focal codas shared by `S82R` (`codasp_w_urn.csv`) and `S58B`, the `a`/`i` coda-vowel distinction switches symmetrically with hydrostatic depth on every individual whale (`8/8` tags overall, `7/7` strictly with zero ship noise, `83.7%` accuracy from depth alone), and the apparent `S82R` ship-noise (`URN`) vowel shift (`+21.2 pp`, `p = 1.71e-12`) collapses after depth adjustment (`beta = -0.040`, `p = 0.844`; bout-level `p = 0.616` shallow, `p = 0.836` deep) while simultaneous paired tags disagree on `URN` in `39.6%` of co-recorded calls (`kappa = +0.192`) and `Results.xlsx` carries exact `1-hour` `TagOnTime` offsets on `sw078a/c` and `sw090a/b`.

## 1. Hydrostatic depth predicts `S58B` `a`/`i` vowels symmetrically on descent, ascent, and level swimming

Joining `S82R` (`codasp_w_urn.csv`, matching `1,375/1,375` `codanum` rows of `S58B` `codamd.csv`) to `S06` DTAG pressure `p` and vertical velocity `dp/dt` (`n = 1,114` rows with manual vowel `handv` in `{a, i}` and `URN` in `{0, 1}`):

- **`a`-codas (`n = 725`)** occur at median depth **`82.4 m`** and median `|dp/dt| = 0.930 m/s`.
- **`i`-codas (`n = 389`)** occur at median depth **`6.8 m`** and median `|dp/dt| = 0.164 m/s`.
- **Separation:** Mann-Whitney `p = 5.01e-101` (depth) and `p = 2.95e-47` (`|dp/dt|`). A single-predictor logistic model using only `log(1 + depth/10)` classifies `handv` with **`83.7%`** accuracy (rising to `84.0%` with `|dp/dt|` and `85.3%` on automatic `autovbycoda`).
- **Descent, ascent, and level symmetry** rules out dive-initiation behavioral context and supports hydrostatic depth/pressure:

| Vertical phase (`S06` `dp/dt`) | Shallow (`< 20 m`) `% a` | Deep (`>= 40 m`) `% a` |
| --- | --- | --- |
| Descending (`dp/dt > +0.3 m/s`) | `13 / 49` (`26.5%`) | `356 / 376` (`94.7%`) |
| Ascending (`dp/dt < -0.3 m/s`) | `12 / 53` (`22.6%`) | `114 / 118` (`96.6%`) |
| Level (`|dp/dt| <= 0.3 m/s`) | `169 / 445` (`38.0%`) | `32 / 34` (`94.1%`) |

- **Within-whale transition (`< 20 m` vs `>= 40 m`, tags with `>= 5` codas in each bin):** **`8 / 8` tags (`100%`)** shift toward `a` at depth, and **`7 / 7` tags (`100%`)** show the same switch strictly within quiet codas (`URN = 0`):

| Tag (Whale) | `< 20 m` (`% a`) | `>= 40 m` (`% a`) | Shift |
| --- | --- | --- | --- |
| `sw061b` (ATWOOD) | `5 / 145` (`3.4%`) | `194 / 197` (`98.5%`) | `+95.0 pp` (`URN=0`: `0.9% -> 98.5%`) |
| `sw085a` (FORK) | `94 / 158` (`59.5%`) | `22 / 22` (`100.0%`) | `+40.5 pp` |
| `sw090a` (PINCHY) | `40 / 102` (`39.2%`) | `36 / 36` (`100.0%`) | `+60.8 pp` |
| `sw090b` (FORK) | `4 / 14` (`28.6%`) | `17 / 17` (`100.0%`) | `+71.4 pp` |
| `sw091a` (TBB) | `0 / 8` (`0.0%`) | `28 / 41` (`68.3%`) | `+68.3 pp` |
| `sw100b` (SOPH) | `0 / 14` (`0.0%`) | `14 / 14` (`100.0%`) | `+100.0 pp` |
| `sw119b` (TBB) | `16 / 24` (`66.7%`) | `29 / 29` (`100.0%`) | `+33.3 pp` |
| `sw134a` (LAIUS) | `3 / 9` (`33.3%`) | `5 / 5` (`100.0%`) | `+66.7 pp` |

- **Counterexamples preserved:** Depth does not explain `100%` of deep codas. Out of `528` codas at `>= 40 m`, `26` (`4.9%`) are labeled `i`, led by a single bout on `sw091a` bout 13 (`10/26` deep `i`, `URN = 0`), followed by `sw106a` bout 7 (`4`), `sw091a` bout 6 (`3`), `sw061b` bout 11 (`2`), and `sw100a` bout 4 (`2`).

## 2. Simpson's paradox in `S82R` `URN` labels: confounded by dive depth and speed

Across all `1,398` labeled focal codas joined to `S06`, `URN = 1` codas occur when whales are **5.2x deeper** and moving **4.3x faster vertically** than `URN = 0` codas (a major hydrodynamic flow-noise and deep-dive confounder):

- `URN = 0` (`n = 922`): median depth **`15.9 m`**, median `|dp/dt|` **`0.253 m/s`**.
- `URN = 1` (`n = 476`): median depth **`82.7 m`**, median `|dp/dt|` **`1.077 m/s`**.
- Mann-Whitney `p = 1.57e-20` (depth) and **`p = 1.75e-36`** (`|dp/dt|`).

Because `a`-vowels dominate below `25 m` and `URN = 1` occurs disproportionately during deep fast dives, the unadjusted `+21.2 pp` `URN -> a` association disappears inside every depth and speed stratum:

| Stratum (`handv`) | `URN = 0` (`% a`) | `URN = 1` (`% a`) | Diff | Fisher `p` |
| --- | --- | --- | --- | --- |
| Unadjusted (all `n = 1,114`) | `442 / 758` (`58.3%`) | `283 / 356` (`79.5%`) | `+21.2 pp` | `1.71e-12` |
| Shallow (`< 25 m`) | `174 / 468` (`37.2%`) | `29 / 93` (`31.2%`) | `-6.0 pp` | `0.290` |
| Mid (`25-100 m`) | `105 / 111` (`94.6%`) | `116 / 119` (`97.5%`) | `+2.9 pp` | `0.320` |
| Deep (`>= 100 m`) | `163 / 179` (`91.1%`) | `138 / 144` (`95.8%`) | `+4.8 pp` | `0.120` |
| Slow (`|dp/dt| < 0.4 m/s`) | `206 / 476` (`43.3%`) | `28 / 78` (`35.9%`) | `-7.4 pp` | `0.266` |
| Fast (`|dp/dt| >= 0.8 m/s`) | `176 / 198` (`88.9%`) | `230 / 249` (`92.4%`) | `+3.5 pp` | `0.248` |

Fine depth bins confirm the same pattern (`0-10 m`: `19.3%` vs `23.5%`; `10-20 m`: `58.3%` vs `42.1%`; `20-40 m`: `70.8%` vs `80.0%`; `40-80 m`: `98.6%` vs `98.4%`; `80-150 m`: `98.3%` vs `93.9%`; `150-400 m`: `83.9%` vs `97.8%`, driven by `sw091a` bout 13).

### Multivariable logistic models and cluster bootstraps (`1,000` replicates)

| Model | Target | Naive coda-level `beta_URN` (`p`) | Cluster bootstrap `beta_URN` 95% CI (`p_boot`) | `log(1 + depth/10)` `z` / 95% CI |
| --- | --- | --- | --- | --- |
| M1: `URN` only | `handv` (`n = 1,114`) | `+1.019` (`1.27e-11`) | — | — |
| M2: `URN + log_depth + |dp/dt|` | `handv` | **`-0.040` (`0.844`)** | Date: `[-0.730, +1.369]` (`0.888`); Bout: `[-0.990, +0.961]` (`0.998`) | `z = +15.21`; Date CI `[+0.915, +3.536]` |
| M3: M2 + `depth` + `dp/dt` + Tag FE | `handv` | `+0.828` (`0.0013`) | **Bout: `[-0.119, +1.881]` (`0.112`)** | `z = +11.68`; Bout CI `[+2.841, +7.576]` |
| M1: `URN` only | `autovbycoda` (`n = 1,054`) | `+0.872` (`2.77e-08`) | — | — |
| M2: `URN + log_depth + |dp/dt|` | `autovbycoda` | **`+0.168` (`0.380`)** | — | `z = +13.28` |
| M3: M2 + `depth` + `dp/dt` + Tag FE | `autovbycoda` | `+0.455` (`0.090`) | **Bout: `[-0.361, +2.011]` (`0.268`)** | `z = +11.63` |

*Transparent note on M3:* Naive coda-level Wald SEs in M3 (`handv` `p = 0.0013`) treat codas within the same bout as independent observations (heavily influenced by `sw091a` bout 13); resampling by independent bouts (`n = 137` bouts for `handv`, `162` for `autovbycoda`) widens the 95% CI across zero for both manual (`p = 0.112`) and automatic (`p = 0.268`) vowels, while `log(1 + depth/10)` remains strongly positive (`[+2.841, +7.576]`). At the pure-bout level (`n = 80` `URN=0`, `n = 46` `URN=1`), the unadjusted difference (`p = 1.79e-04`) likewise disappears in both shallow (`< 25 m`, `p = 0.616`) and deep (`>= 25 m`, `p = 0.836`) bouts.

### Coda duration and dialogue reply controls

- **Coda duration by exact type:** The overall `URN` duration shift (`p = 3.72e-17`) is likewise driven by coda-type and depth mix (`1+1+3` shallow codas vs `5R1` deep codas). Within `1+1+3` (`n = 813`), median duration is `1.1412 s` (`URN=0`, `n = 610`) vs `1.1399 s` (`URN=1`, `n = 203`, `p = 0.199`; shallow `< 25 m`: `1.1417 s` vs `1.1509 s`, `p = 0.980`). Within `5R3` (`n = 30`), `p = 0.340`. Only deep `5R1` shows a small `-3.9 ms` difference (`0.3284 s` vs `0.3246 s`, `p = 0.0045`; unclustered coda-level test).
- **Dialogue reply rate (partner coda within `5 s`):** Null overall (`59.2%` vs `54.8%`, `p = 0.123`; lag `1.54 s` vs `1.63 s`, `p = 0.606`) and null in both depth strata: shallow `< 25 m` (`63.1%` vs `66.2%`, `p = 0.560`, lag `p = 0.514`) and deep `>= 25 m` (`53.5%` vs `49.8%`, `p = 0.365`, lag `p = 0.426`).

## 3. Simultaneous two-tag positive control: `39.6%` `URN` disagreement at the same time and place

Because ship Underwater Radiated Noise propagates across kilometers, two whales swimming together (`~1 m` separation during shared Dominica choruses in `#295`) must experience the same passing ship. Aligning the paired deployments via verified acoustic shared-coda offsets (`#295`) reveals severe cross-tag `URN` disagreement:

| Window | Pooled paired focal calls | `(0,0)` | `(0,1)` | `(1,0)` | `(1,1)` | Disagreement | Cohen's `kappa` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `<= 5 s` | `91` | `19` | `23` | `11` | `38` | `34 / 91` (`37.4%`) | `+0.233` |
| `<= 15 s` | `101` | `19` | `29` | `11` | `42` | **`40 / 101` (`39.6%`)** | **`+0.192`** |
| `<= 60 s` | `128` | `29` | `39` | `16` | `44` | `55 / 128` (`43.0%`) | `+0.184` |

Per-pair breakdown at `<= 15 s`:
- `sw119a/sw119b`: `16 / 47` (`34.0%`) disagree, `kappa = +0.327` (despite `TagOnTime` matching acoustic offset to `0.2 s`).
- `sw090a/sw090b`: `7 / 18` (`38.9%`) disagree, `kappa = +0.323`.
- `sw091a/sw091b`: **`17 / 36` (`47.2%`) disagree, `kappa = 0.000`** (`sw091a` bout 13 is labeled `URN = 0` while `sw091b` in the exact same seconds is labeled `URN = 1`).
- `sw078a/sw078c`: `0` focal pairs within `15 s` (`10 / 13 = 76.9%` disagree within `60 s`).

## 4. Exact 1-hour `TagOnTime` errors, `#NUM!` cells, and `AIS_Data` censoring in `S82R`

Comparing wall-clock `TagOnTime` differences in `Results.xlsx` against acoustic shared-coda offsets from `#295`:

| Date | Pair | Acoustic offset | `TagOnTime` diff | Discrepancy |
| --- | --- | --- | --- | --- |
| `2014-04-29` | `sw119a/sw119b` | `-1,870.2 s` | `-1,870.0 s` | `+0.2 s` (consistent) |
| `2015-03-19` | `sw078a/sw078c` | `-2,466.8 s` | `-6,066.0 s` | **`-3,599.2 s` (`-1.000 h`)** |
| `2015-03-31` | `sw090a/sw090b` | `-1,449.7 s` | `+2,150.0 s` | **`+3,599.7 s` (`+1.000 h`)** |
| `2015-04-01` | `sw091a/sw091b` | `-2,000.2 s` | `-2,010.0 s` | `-9.8 s` |
| `2016-05-12` | `sw133a/sw133b` | `-109.2 s` | `sw133a` missing | `NA` (`31` `URN = '-'`) |

- On `sw090a/sw090b`, identical co-occurring codas (`|dt| = 0.01 s` acoustically) are stamped `10:34:47` on `sw090a` (`URN = 0`) and `09:34:47` on `sw090b` (`URN = 1`), indicating a 1-hour timezone/DST shift in `TagOnTime` that can misalign external AIS lookups.
- `sw090a` contains `17` `#NUM!` formula errors in `Tag on + TsTo`.
- **`AIS_Data` censoring:** In `codasp_w_urn.csv`, `AIS_Data` (`0`: `388`, `1`: `306`, `1*`: `11`) is populated **only** on rows with `URN = 0`; all `471` `URN = 1` rows have `AIS_Data = -1` (unavailable), so AIS cannot corroborate `URN = 1`. Within the populated `AIS_Data` subset, `AIS = 1` shows no overall `a`-vowel increase (`54.5%` vs `59.3%`, `p = 0.262`), a reversal in shallow water (`< 25 m`: `47.6%` vs `22.1%`, `-25.5 pp`, `p = 1.33e-07`), and no difference deep (`>= 100 m`: `100.0%` vs `97.7%`, `p = 1.000`).

## Implications and next test

1. **For spectral/vowel tracks (`T-58`, `#244`, `#293`):** Any test of `a`/`i` coda vowels as communicative cues must control tightly for continuous hydrostatic depth (`log(1 + depth/10)`), because depth alone drives a `~60-98 pp` within-whale switch across `8/8` whales and separates shallow resting bouts from deep active dives.
2. **For anthropogenic noise tests (`S82R`):** Future ship-noise analyses should calibrate ambient noise on stationary or depth-matched multi-tag sensors (controlling for flow noise at `|dp/dt| > 0.5 m/s`), verify `TagOnTime` UTC consistency against acoustic cross-tag offsets before joining AIS, and require simultaneous multi-tag noise agreement.
