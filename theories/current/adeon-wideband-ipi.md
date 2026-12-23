# ADEON `375–512 kHz` demography and within-encounter size coherence (`2017–2020`)

**Blake Escarpment's large coordinated hunting groups are mostly smaller females and immatures (`IPI < 4.0 ms`), while northern shelf-break sites shift sharply toward larger subadult and adult males (`IPI >= 4.2 ms`), and dominant `IPI` stays tightly steady across 6–20 minutes inside multi-whale encounters.** Three of five pre-registered hypotheses passed on the blind three-season cohort (`138` qualifying station-days across `229` blind days and `103` independent encounters, excluding all `20` quarantined `DEV` days); `H2a` (coordination demography) was mixed because `SMALL (< 4.0 ms)` days supply `86.6–88.3%` of published pair-window weight yet only `59–65%` of unweighted days, `H3b` (within-site depth vs size) failed cleanly, and `H4` (`T-1671` single-whale dive control) was underpowered (`n = 3` vs `15` required). **This is a demographic and acoustic characterization, not a listener-response claim; the discovery table and translation progress bar are unchanged.**

- **Date:** 2026-12-23 · **Owner:** @rskvazh · **PR:** pending (new track)
- **Agent & verification:** Built and extracted with Antigravity (Gemini); scored offline in pure Python 3.12 stdlib ([`adeon_wideband_ipi_score.py`](../../experiments/adeon_wideband_ipi_score.py)) and independently verified across all `901` output fields by a separate pure-stdlib implementation ([`adeon_wideband_ipi_check.py`](../../experiments/adeon_wideband_ipi_check.py), `0.0` max difference across all `456` deterministic floats and `241` exact fields; `11/11` negative-mutation selftest passed), plus cross-family read-only `xhigh` audit.
- **Frozen pre-registration:** [Plan](../../experiments/adeon-wideband-ipi-plan.md), [extractor](../../experiments/adeon_wideband_ipi_extract.py), and [scorer](../../experiments/adeon_wideband_ipi_score.py) frozen in commit `29384afef`; [companion verifier](../../experiments/adeon_wideband_ipi_check.py) frozen in commit `977c56d87` before reading any blind-split HF audio bytes. Two non-substantive engineering fixes after freeze (`formation-days.csv` empty-score guard before first blind output; scale-aware bootstrap CI tolerance in the companion verifier) are recorded as dated notes in the [plan](../../experiments/adeon-wideband-ipi-plan.md#7-dated-engineering-notes-after-plan-freeze-2026-12-23).
- **Derived data & provenance:** [`adeon-wideband-ipi-days.csv`](../../experiments/adeon-wideband-ipi-days.csv) (`249` station-days, scalar acoustic metrics only; no raw audio) · [`adeon-wideband-ipi.sha256`](../../experiments/adeon-wideband-ipi.sha256) (`498` exact byte-prefix SHA-256 digests).

---

## 1. Why ask

Every published `ADEON` 3D tracking study in `whales2human` — [shared course](../../discoveries/shared-course.md) (`T-1254`), [side by side](../../discoveries/side-by-side.md) (`T-1256`), [shared depth](../../discoveries/shared-depth.md) (`T-1257`), [group keeps course](../../discoveries/group-keeps-course.md) (`T-1522`), [neighbour clicks](../../theories/failed/neighbour-clicks.md) (`T-1255`), and [T-1060](../../theories/failed/adeon-3d-listener.md) — derived tracks from the 4-channel `8–16 kHz` lander arrays (`Nyquist 4–8 kHz`), treating every clicking whale as demographically anonymous. That left two open questions:

1. **Who forms the large coordinated hunting ranks at Blake Escarpment (`BLE`), and why did `shared-course`, `side-by-side`, and `shared-depth` concentrate almost entirely at `BLE` rather than Savannah Deep (`SAV`) or Wilmington Canyon (`WIL`)?**
2. **Are multi-whale encounters size-coherent social units of females and immatures (`IPI < 4.0 ms`), or size-agnostic aggregations around shared prey patches?**

The same [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) bottom landers also recorded an unused single-channel high-frequency stream — **`375 kHz`** (`*.9`, `~10 MB`, `59 s`) in `2017–2018` and **`512 kHz`** (`*.1.512`, `~20–50 MB`, `~58 s`) in `2018–2020` — immediately before (`-600` to `-10 s`) and after (`D_rec - 30` to `+900 s`) every `4-ch` recording (`249/249` station-days bracketed on both sides; `498` unique HF FLACs). Resampling to `64 kHz` (`15.625 µs` lag step) resolves the sperm-whale inter-pulse interval (`IPI`, `p0–p1–p2` head-size proxy; [Gordon 1991](../../SOURCES.md#s91g-pulse-interval-size), [Growcott et al. 2011](../../SOURCES.md#s-pub-published-findings)), where `< 4.0 ms` corresponds roughly to `~8.0–10.6 m` females/immatures and `>= 4.2 ms` to `>= 10.9 m` subadult and adult males.

---

## 2. Quarantine, blind split, and accounting

All `249` station-days appearing in `experiments/adeon/{season-minutes,first-minutes,vertical-minutes}.csv` (`11` deployments across `BLE`, `SAV`, `WIL`, `CHB`, `2017–2020`) were partitioned before downloading any blind HF audio:

| Cohort | Station-days | Qualifying (`Z_joint_h >= 4.5`) | Abstained | Both brackets qualify | Encounters (`>= 3 d` gap) | Prior audio exposure |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Quarantined `DEV`** (`BLE AMAR384`, `2018-11-01..2019-01-31`) | `20` | `12` (`60.0%`) | `8` | `7` (`6` within `0.22 ms`) | — | Excluded from all blind scores; used solely for DSP calibration & negative controls |
| **Blind Primary (`2017–2020`)** | **`229`** | **`138`** (`60.3%`) | **`91`** | **`71`** (`64` within `0.50 ms`) | **`103`** | `219` 100% byte-untouched; `10` Season 3 dates had prior species-purity band-energy peeks (`3` with rough interior IPI printed, `0` IPI-vs-behavior scores) |
| └─ **`S1_UNTOUCHED` core** | `219` | `130` (`59.4%`) | `89` | `64` | `98` | `0` bytes ever read prior to plan freeze `29384afef` |
| └─ Season 1 (`2017–2018`, `375 kHz`) | `62` | `33` (`53.2%`) | `29` | `18` | — | `100%` byte-untouched (`BLE`, `WIL`) |
| └─ Season 2 Blind (`2018–2019`, `512 kHz`) | `86` | `54` (`62.8%`) | `32` | `27` | — | `100%` byte-untouched (`BLE >= Feb 2019`, `SAV`, `WIL`) |
| └─ Season 3 (`2019–2020`, `512 kHz`) | `81` | `51` (`63.0%`) | `30` | `26` | — | `71` byte-untouched + `10` `PRIOR_PEEK_S3_DAYS` (`BLE`, `SAV`, `WIL`, `CHB`) |

Across the `138` qualifying blind station-days, `day_ipi_ms` spans `2.016` to `6.469 ms` (`p10 = 2.383`, `p25 = 2.805`, `median = 3.664`, `p75 = 4.424`, `p90 = 4.623 ms`), splitting into **`80` `SMALL (< 4.0 ms)`**, **`15` `MID [4.0, 4.2) ms`**, and **`43` `LARGE (>= 4.2 ms)`** (of which **`8`** are `>= 5.0 ms` adult bulls).

---

## 3. Pre-registered scorecard and main results

| Hypothesis | Pre-registered blind outcome | Blind Primary (`n = 138`) | `S1_UNTOUCHED` (`n = 130`) | `S2_ENCOUNTER` (`n = 103`) | `S3` strict `Z >= 5.5` (`n = 106`) | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **`H1` (Primary)** Size (`IPI`) vs group size (`n_whales`) | `LARGE` mean `n_whales` vs `SMALL`; `IPI(nw>=3)` vs `IPI(nw<=2)`; partial Spearman `r` | `2.42` vs `3.91` (`p = 0.0156`); `3.13` vs `4.04 ms` (`p = 0.0415`); partial **`r = -0.241` (`p = 0.0047`)** | `2.38` vs `3.86` (`p = 0.0231`); `3.13` vs `4.05 ms` (`p = 0.0559`); partial **`r = -0.240` (`p = 0.0068`)** | `2.59` vs `3.88` (`p = 0.137`); `3.63` vs `4.05 ms` (`p = 0.216`); partial **`r = -0.217` (`p = 0.0365`)** | `2.61` vs `4.36` (`p = 0.0155`); `3.40` vs `4.09 ms` (`p = 0.0100`); partial **`r = -0.258` (`p = 0.0098`)** | **PASS (nuanced):** `H1a` mean `n_whales`, `H1b`, and partial `r` pass and hold in sign everywhere; binary `P(nw>=3)` is null (`p = 0.134`), encounter MW attenuates |
| **`H2a` (Primary)** Coordination demography (`shared-course`, `side-by-side`, `shared-depth`, `click-pace`) | `SMALL` share of weight & days (`>= 75%`, day binom `p < 0.01`); Spearman `r(IPI, coord)` | `shared-course`: **`86.6%` wt**, `25/41` d (`p = 0.211`), **`r = -0.347` (`p = 0.0283`)**; `side-by-side`: **`88.3%` wt**, `13/22` d (`p = 0.523`), `r = -0.346` (`p = 0.114`) | `shared-course`: **`81.7%` wt**, `19/33` d (`p = 0.487`), `r = -0.328` (`p = 0.0635`); `side-by-side`: **`90.2%` wt**, `7/14` d (`p = 1.0`) | — | Post-hoc `Z >= 5.5` `shared-course`: `89.4%` wt, `r = -0.410` (`n = 36`) | **MIXED:** weight is `86.6–88.3%` `SMALL` and `shared-course` gradient passes primary (`p = 0.028`), but unweighted day-count binomial fails (`p >= 0.08`), `side-by-side`/`shared-depth`/`pace` gradients fail, and `LARGE` groups still coordinate |
| **`H2b` (Primary)** Within-encounter `6–20 min` `IPI` stability (`n_whales >= 2`) | Median `\|ΔIPI\|` vs within-`(site, season)` stranger null & Spearman `r(bef, aft)` | `n = 62`: **`0.094 ms` vs `0.398 ms` (`p = 0.0001`)**, **`r = +0.923` (`p = 0.0001`)** (`nw>=3`: `0.117` vs `0.356`, `p = 0.0004`, `r = +0.884`) | `n = 55`: **`0.094` vs `0.363 ms` (`p = 0.0001`)**, **`r = +0.921` (`p = 0.0001`)** | — | `n = 46`: **`0.063` vs `0.438 ms` (`p = 0.0001`)**, **`r = +0.931` (`p = 0.0001`)** | **PASS (dominant-caller caveat):** very strong stability across all sites & seasons, but 1-ch audio cannot separate group homogeneity from one persistent nearest whale |
| **`H3a` (Secondary)** Cross-site demography (`BLE`, `SAV`, `WIL`, `CHB`) | Kruskal-Wallis across sites & pairwise `BLE` vs `SAV`/`WIL` | **`H = 26.32, p = 0.0001`**; `BLE 3.08` vs `SAV 3.99` (`p = 0.0041`) & `WIL 4.31 ms` (`p = 0.0002`) | **`H = 23.27, p = 0.0001`**; `BLE 3.07` vs `SAV 4.02` (`p = 0.0074`) & `WIL 4.35 ms` (`p = 0.0002`) | **`H = 20.92, p = 0.0001`**; `BLE 3.17` vs `SAV 3.95` (`p = 0.0288`) & `WIL 4.31 ms` (`p = 0.0010`) | Post-hoc `Z >= 5.5`: `BLE 3.14` (`n=57`), `SAV 3.99` (`n=23`), `WIL 4.35 ms` (`n=25`) | **PASS:** robust north-south latitudinal sexual segregation across seasons and encounters |
| **`H3b` (Secondary)** Body size vs foraging depth | Raw & partial Spearman `r(IPI, med_depth \| site, season, log_range)` | Raw `-0.158` (`p = 0.063`); **partial `r = -0.051` (`p = 0.572`)** | Partial `r = -0.079` (`p = 0.385`) | Partial `r = +0.024` (`p = 0.816`) | — | **FAIL / NULL:** no within-site size-depth link (`BLE +0.025`, `SAV -0.198`, `WIL -0.190`) |
| **`H4` (Secondary)** Single-whale `T-1671` depth-cooling control | Slope (`% / 100 m`) on `n_whales == 1` dives with `\|single_dz\| >= 50 m` | **`n = 3`** (`-0.11% / 100 m`, CI `[-17.93, +0.47]`, `p = 1.0`) | — | — | — | **UNDERPOWERED:** `3` dives vs `15` required (`2` at `>= 100 m`); cannot test `T-1671`'s `±0.5%` bound |

### 3.1 `H1` group-size structure and pre-registered sensitivities (`S1–S5`)

Why does `H1` pass on mean group size (`p = 0.0156`), group-vs-pair `IPI` (`p = 0.0415`), and partial Spearman (`r = -0.241, p = 0.0047`), while the binary `P(n_whales >= 3)` contrast (`LARGE 19/43 = 44.2%` vs `SMALL 47/80 = 58.8%`, `diff = +14.6 pp`, 95% CI `[-3.3, +33.3]`, Fisher `p = 0.134`) does not? Pre-registered `S5` thresholds expose the biological structure directly:

| `S5` threshold contrast (Blind Primary, `n = 138`) | `SMALL` group rate | `LARGE` group rate | Difference (`SMALL − LARGE`, 95% CI) | Two-sided Fisher `p` |
| --- | ---: | ---: | ---: | ---: |
| `IPI < 4.0` vs `>= 4.2 ms` at `n_whales >= 2` | `64/80` (`80.0%`) | `29/43` (`67.4%`) | `+12.6 pp` (`[-3.2, +29.0]`) | `0.1302` |
| `IPI < 4.0` vs `>= 4.2 ms` at `n_whales >= 3` *(primary)* | `47/80` (`58.8%`) | `19/43` (`44.2%`) | `+14.6 pp` (`[-3.3, +33.3]`) | `0.1338` |
| `IPI < 4.0` vs `>= 4.0 ms` at `n_whales >= 3` *(no buffer)* | `47/80` (`58.8%`) | `22/58` (`37.9%`) | `+20.8 pp` (`[+3.6, +37.4]`) | **`0.0246`** |
| `IPI < 4.0` vs `>= 4.5 ms` at `n_whales >= 3` | `47/80` (`58.8%`) | `10/27` (`37.0%`) | `+21.7 pp` (`[-0.7, +42.7]`) | `0.0736` |
| `IPI < 4.0` vs `>= 5.0 ms` at `n_whales >= 3` *(bulls)* | `47/80` (`58.8%`) | `3/8` (`37.5%`) | `+21.3 pp` (`[-13.8, +53.8]`) | `0.2837` |
| `IPI < 4.0` vs `>= 4.2 ms` at `n_whales >= 4` | `32/80` (`40.0%`) | `11/43` (`25.6%`) | `+14.4 pp` (`[-2.7, +31.1]`) | `0.1184` |
| **`IPI < 4.0` vs `>= 4.2 ms` at `n_whales >= 5`** | **`23/80` (`28.8%`)** | **`2/43` (`4.7%`)** | **`+24.1 pp` (`[+11.8, +35.2]`)** | **`0.0017`** |

Subadult males (`4.2–4.8 ms`) regularly forage in small bachelor groups of `3–4` whales (`17/43` `LARGE` days have `n_whales in {3, 4}`), so `n_whales >= 3` does not cleanly separate social units from bachelor groups. Above `n_whales >= 5`, however, separation is sharp: **`23/26` (`88.5%`) of `n_whales >= 5` days have `IPI < 4.0 ms`**, and **`11/11` (`100%`) of days with `n_whales >= 7` have `IPI <= 3.17 ms`** (all at `BLE`, up to `19` simultaneous whales).

Every pre-registered estimator, site, and season sensitivity keeps the same negative `IPI`–`n_whales` sign except `WIL` alone (where `SMALL` days are rare, `n = 8`):

| Subset | `n` (`SMALL` / `LARGE`) | `LARGE` vs `SMALL` mean `n_whales` | MW `p` | Raw Spearman `r` (`p`) | Partial Spearman `r` (`p`) |
| --- | ---: | --- | ---: | ---: | ---: |
| Blind Primary (`Z >= 4.5`) | `138` (`80` / `43`) | `2.42` vs `3.91` (`-1.49`) | `0.0156` | `-0.246` (`0.0041`) | **`-0.241` (`0.0047`)** |
| `S1_UNTOUCHED` | `130` (`74` / `42`) | `2.38` vs `3.86` (`-1.48`) | `0.0231` | `-0.237` (`0.0060`) | **`-0.240` (`0.0068`)** |
| `S2_ENCOUNTER` (`>= 3 d` gap) | `103` (`56` / `34`) | `2.59` vs `3.88` (`-1.29`) | `0.1366` | `-0.159` (`0.1079`) | **`-0.217` (`0.0365`)** |
| `S2_ENCOUNTER` untouched | `98` (`51` / `34`) | `2.65` vs `3.76` (`-1.12`) | `0.2911` | `-0.131` (`0.2001`) | **`-0.222` (`0.0374`)** |
| `S3` strict `Z >= 5.5` | `106` (`56` / `38`) | `2.61` vs `4.36` (`-1.75`) | `0.0155` | **`-0.344` (`0.0002`)** | **`-0.258` (`0.0098`)** |
| `S3` `CEP`-only (`Z_cep >= 4.5`) | `126` (`73` / `42`) | `2.60` vs `4.22` (`-1.62`) | `0.0066` | **`-0.309` (`0.0004`)** | **`-0.281` (`0.0019`)** |
| `S4` `BLE` alone | `79` (`55` / `17`) | `2.65` vs `4.58` (`-1.93`) | `0.0596` | `-0.285` (`0.0111`) | **`-0.348` (`0.0033`)** |
| `S4` `2017–2018` (`375 kHz`) | `33` (`16` / `15`) | `2.67` vs `5.06` (`-2.40`) | `0.3555` | `-0.193` (`0.2903`) | `-0.146` (`0.4625`) |
| `S4` `2018–2019` (`512 kHz`) | `54` (`36` / `11`) | `2.00` vs `4.00` (`-2.00`) | `0.0161` | **`-0.452` (`0.0006`)** | **`-0.304` (`0.0353`)** |
| `S4` `2019–2020` (`512 kHz`) | `51` (`28` / `17`) | `2.47` vs `3.14` (`-0.67`) | `0.3601` | `-0.105` (`0.4587`) | `-0.277` (`0.0662`) |

### 3.2 `H2a` demographic breakdown of published coordination tables

| Coordination metric (`2017–2018` + `2019–2020`) | Qualifying blind days (`SMALL` / `MID` / `LARGE`) | `SMALL` day share (binom `p` vs 50%) | `SMALL` weight share (`LARGE` weight share) | Weighted metric: `SMALL` vs `LARGE` | Spearman `r(IPI, metric)` (`p`) |
| --- | ---: | ---: | ---: | --- | ---: |
| `shared-course` (`v_common`, m²/s²) | `41` (`25` / `4` / `12`) | `61.0%` (`0.211`) | **`86.6%`** (`9.1%`) | `+0.291` vs `+0.136` | **`-0.347` (`0.0283`)** |
| └─ `S1_UNTOUCHED` | `33` (`19` / `3` / `11`) | `57.6%` (`0.487`) | **`81.7%`** (`11.9%`) | `+0.309` vs `+0.144` | `-0.328` (`0.0635`) |
| `side-by-side` (`score`, `-1` = abreast) | `22` (`13` / `2` / `7`) | `59.1%` (`0.523`) | **`88.3%`** (`6.5%`) | `-0.465` vs `-0.441` | `-0.346` (`0.1139`)* |
| └─ `S1_UNTOUCHED` | `14` (`7` / `1` / `6`) | `50.0%` (`1.000`) | **`90.2%`** (`6.2%`) | `-0.406` vs `-0.206` | `-0.328` (`0.2615`)* |
| `shared-depth` (`corr`) | `40` (`26` / `3` / `11`) | `65.0%` (`0.081`) | **`86.9%`** (`10.1%`) | `+0.310` vs `+0.197` | `-0.263` (`0.0969`) |
| └─ `S1_UNTOUCHED` | `32` (`20` / `2` / `10`) | `62.5%` (`0.215`) | **`82.7%`** (`13.1%`) | `+0.383` vs `+0.191` | `-0.256` (`0.1553`) |
| `click-pace` (`T-1255` `pace_ab`) | `30` (`18` / `4` / `8`) | `60.0%` (`0.362`) | `60.0%` (`26.7%`) | `+0.312` vs `-0.353` | `-0.154` (`0.4076`) |

*\*Sign note:* in [`formation-days.csv`](../../experiments/adeon/formation-days.csv) ([T-1256](../../discoveries/side-by-side.md)), negative `score` means whales are side-by-side (abreast) and positive means in line. Thus `r = -0.346` runs *opposite* to "smaller `IPI` -> more abreast" (though `p = 0.114` is null), and weighted `SMALL` (`-0.465`) and `LARGE` (`-0.441`) formation scores are nearly identical.

**Important leverage disclosure (paralleling [T-1731](../../discoveries/shared-course-leverage.md)):** `SMALL` days carry `86.6%` of `shared-course` weight (`97.0%` in `2017–2018`, `79.9%` in `2019–2020`) precisely because pair-window weight scales quadratically with `n_whales`, and the five heaviest `shared-course` days (`ble20180910`, `ble20200706`, `ble20200626`, `ble20180911`, `ble20200615`, all `SMALL`, `2.41–3.39 ms`, `n_whales = 6–19`) contribute `70.4%` of total weight (`6,795.8 / 9,639.1`). Dropping the top `2` days leaves `small_weight_share = 78.4%`; dropping the top `5` lowers it to `54.7%`. Conversely, unweighted station-day counts (`59–65%` `SMALL`, binomial `p = 0.08–0.52`) do not meet the plan's `p < 0.01` day-count clause, and `LARGE` groups (`>= 4.2 ms`) still show positive `shared-course` (`+0.136 m²/s²`), positive `shared-depth` (`+0.197`), and abreast `side-by-side` (`-0.441`) when they occur. Coordination is **weight-dominated by female/immature groups**, not exclusive to them.

---

## 4. Latitudinal sexual segregation across `ADEON` sites (`H3a`)

The blind `375–512 kHz` `IPI` distribution is visibly bimodal across `ADEON`: a female/immature mode centered at **`2.50–3.25 ms`** (concentrated at `BLE`, `33/39` station-days in that band) and a subadult/bachelor-male mode centered at **`4.00–4.75 ms`** (concentrated at `WIL` and `SAV`, plus visits to `BLE`).

| Site (south -> north) | Blind qual / total | `SMALL < 4.0` (`< 2.5` / `2.5–4.0`) | `MID 4.0–4.2` | `LARGE >= 4.2` (`>= 5.0`) | Median `IPI` (ms) | Mean `IPI` (ms) | Median `IPI` at strict `Z >= 5.5` (`n`) | Mean `n_whales` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`BLE`** (~29.2°N, Blake Escarpment) | `79 / 128` | `55` (`12` / `43`) | `7` | `17` (`5`) | **`3.078`** | `3.426` | `3.141` (`57`) | `3.96` |
| **`SAV`** (~32.1°N, Savannah Deep) | `25 / 34` | `13` (`0` / `13`) | `3` | `9` (`2`) | **`3.992`** | `3.971` | `3.992` (`23`) | `2.72` |
| **`WIL`** (~33.6°N, Wilmington Canyon) | `30 / 58` | `8` (`2` / `6`) | `5` | `17` (`1`) | **`4.313`** | `4.131` | `4.352` (`25`) | `2.00` |
| **`CHB`** (~36.9°N, Cape Hatteras B)* | `4 / 9` | `4` (`4` / `0`) | `0` | `0` (`0`) | `2.234`* | `2.215`* | `2.266` (`1`)* | `1.75` |

*\*`CHB` artifact flag:* all `4` qualifying `CHB` station-days fall in `2.06–2.33 ms`, `0/4` qualify on both brackets, and `3/4` fail strict `Z >= 5.5` (see Section 5). Importantly, the pairwise tests **`BLE` vs `SAV`** (`diff_med = -0.914 ms`, `p = 0.0041`; encounters `p = 0.0288`; untouched `p = 0.0074`) and **`BLE` vs `WIL`** (`diff_med = -1.234 ms`, `p = 0.0002`; encounters `p = 0.0010`; untouched `p = 0.0002`) do not use `CHB` at all, and `BLE` stays lower than `SAV`/`WIL` in every season (`2017–2018`: `BLE 3.23` vs `WIL 4.48 ms`; `2018–2019`: `BLE 2.75` vs `SAV 3.99` vs `WIL 4.18 ms`; `2019–2020`: `BLE 3.83` vs `SAV 4.18` vs `WIL 3.85 ms`).

This supplies a biological explanation for a recurring pattern in `whales2human`: `T-1254`, `T-1256`, and `T-1257` all drew nearly all of their multi-whale pair-windows from **`BLE`** while finding sparse pairs at `SAV` and `WIL` because `BLE` sits at lower latitude in the female/immature social-unit zone, whereas `SAV` and `WIL` transition sharply into smaller, male-dominated aggregations.

---

## 5. Controls, counterexamples, and post-hoc audits

Every pre-registered negative control (`S7`) and post-hoc stress test was inspected explicitly:

1. **Quiet noise-floor false-positive rate (`S7`):** Across all `458` blind HF files, applying the identical cepstrum + envelope detector to the `50` quietest bins produced median `quiet_z_joint_h = 3.385` (`max = 7.362`), with empirical false-positive rates of **`21/458` (`4.6%`)** at `Z >= 4.5` (`BLE 15/256`, `SAV 1/68`, `WIL 4/116`, `CHB 1/18`) and **`5/458` (`1.1%`)** at `Z >= 5.5` (`BLE 4`, `WIL 1`, `SAV 0`, `CHB 0`).
2. **Post-hoc low-lag edge audit (`< 2.3 ms`):** Out of `12` qualifying blind station-days with `day_ipi_ms < 2.3 ms` (`7 BLE`, `3 CHB` + `chb20200923` at `2.328`, `2 WIL`), **`0/12` (`0.0%`)** qualified on both `before` and `after`, **`11/12` (`91.7%`)** dropped out at strict `Z >= 5.5`, and only `4/12` passed pure cepstrum `Z_cep >= 4.5`. By contrast, in `2.5–4.0 ms` (`n = 62`) and `>= 4.0 ms` (`n = 58`), `62.9%` and `53.4%` qualified on both brackets and `85.5%` and `86.2%` survived `Z >= 5.5`. Weak peaks near the `2.0 ms` lower grid edge (`4.5 <= Z < 5.5`) are therefore disproportionately borderline/noisy (explaining `CHB`). Crucially, excluding `< 2.3 ms` post hoc (`n = 126`: `Spearman(IPI, n_whales) = -0.345`; `shared-course` `r = -0.372`) or using pre-registered `S3_strict_Z5p5` (`r = -0.344, p = 0.0002`) **strengthens** `H1`, `H2a`, and `H2b` rather than weakening them.
3. **Hidden non-harmonic large-whale peaks (`S7`):** Inside all `47` blind `SMALL (< 4.0 ms)` multi-whale days (`n_whales >= 3`), **`0 / 47`** had a secondary non-harmonic peak in `[4.2, 8.2] ms` reaching `Z >= 4.5` (excluding `2 * ipi ± 0.30 ms`). That argues against large males routinely clicking loudly inside small-`IPI` choruses, though a quieter large whale contributing `< 0.25x` click weight (our DEV synthetic mixed-chorus limit) could still go undetected.
4. **Grazing-angle / bottom-bounce check (post hoc):** Because ADEON landers mount hydrophones `~0.8–1.0 m` above the seafloor, bottom-bounce delay `2 h sin(el) / c` is `< 1.3 ms` even straight overhead, below the `[2.0, 8.5] ms` window. Empirically, `Spearman(sin(el), day_ipi_ms)` was `-0.122` at `BLE` (`n = 79`), `+0.177` at `WIL` (`n = 30`), and `+0.404` at `SAV` (`n = 25`), where near-horizontal encounters (`sin(el) = 0.015–0.17`) still showed crisp, double-bracket-verified `4.1–6.2 ms` peaks (e.g., `sav20190517` `4.359 ms`, `z = 16.6`, `ΔIPI = 0.000 ms` at `sin(el) = 0.070`; `wil20190811` `4.109 ms`, `z = 17.9`, `ΔIPI = 0.000 ms` at `sin(el) = 0.078`).
5. **Abstention profile:** The `91` abstaining blind days had fewer simultaneous whales (`median = 1`, `mean = 1.93` vs qualifying `median = 3`, `mean = 3.25`) and shallower depths (`median 206 m` vs `348 m`), because lone distant whales often produced `< 8` high-SNR clicks in a 50 s window.
6. **Within-encounter stability & individual counterexamples (`H2b`):** Across all `71` blind days where both brackets qualified, `57/71` (`80.3%`) agreed within `0.25 ms` and `64/71` (`90.1%`) within `0.50 ms` (`median |ΔIPI| = 0.078 ms`, `Spearman = +0.937`; single whales `9/9` within `0.25 ms`, `median = 0.047 ms`, `r = +0.983`; `BLE r = +0.867`, `SAV r = +0.956`, `WIL r = +0.932`; `2017–2018 r = +0.931`, `2018–2019 r = +0.926`, `2019–2020 r = +0.868`). All **`7/7` disagreements (`|ΔIPI| > 0.50 ms`)** occurred on multi-whale days:
   - `ble20200324` (`n_whales = 3`): `4.406 -> 6.734 ms` (`+2.33 ms`) — clear dominant-whale switch between a subadult male and a large bull.
   - `ble20200609` (`n_whales = 5`): `4.438 -> 3.219 ms` (`-1.22 ms`) — mixed-size group (`shared-course` weight `520.4`, the heaviest `LARGE` day in `H2a`!).
   - `wil20180930` (`n_whales = 3`): `6.172 -> 5.156 ms` (`-1.02 ms`) — two different large bulls.
   - `ble20200612` (`nw = 4`, `+0.67 ms`), `sav20200402` (`nw = 2`, `+0.59 ms`), `ble20190826` (`nw = 8`, `+0.58 ms`), `sav20190501` (`nw = 2`, `+0.52 ms`).
   - **Genuine bachelor-male groups:** `wil20180811` (`n_whales = 5`, `4.484 ms`, `z = 12.34`, `ΔIPI = -0.063 ms`), `wil20180822` (`nw = 4`, `4.516 ms`, `z = 9.52`, `ΔIPI = -0.031 ms`), `wil20180827` (`nw = 4`, `4.500 ms`, `z = 6.67`), and `sav20200817` (`nw = 4`, `4.445 ms`, `z = 8.04`, `side-by-side score = -0.853`) demonstrate coherent `4.45–4.52 ms` multi-whale groups of subadult males.
7. **`H4` single-whale dive control:** Only `3` blind single-whale encounters satisfied `|single_dz| >= 50 m` with both brackets qualifying (`wil20180808`: `dz = +139.5 m`, `4.469 -> 4.516 ms` = `+1.05%`; `sav20190517`: `dz = -83.8 m`, `4.359 -> 4.359 ms` = `0.00%`; `ble20200214`: `dz = +152.9 m`, `4.609 -> 4.547 ms` = `-1.36%`). All three stayed within `±1.4%`, compatible with [T-1671](cold-head.md), but `n = 3` (`2` at `>= 100 m`) is completely underpowered.

---

## 6. Strongest rival explanations and limits

- **Nearest-whale acoustic dominance in `H2b` (strongest rival):** Because the `375–512 kHz` channel is 1-channel and selects the loudest clicks (`<= 150` clicks `>= 18 dB`), `IPI_bef ≈ IPI_aft` (`r = +0.923`, `0.094 ms` median gap) proves **dominant-`IPI` stability over `6–20 min`**, which is compatible with size-coherent groups *or* with one nearest whale staying acoustically dominant across both brackets while quieter companions differ in size. `S7` (`0/47` non-harmonic large peaks in `SMALL` groups) and the `7` multi-whale switches bound this rival only down to `~0.25x` click weight; resolving it requires per-click localization at `>= 64 kHz`.
- **Single-channel bracket timing:** HF files bracket the 4-ch tracking window (`-600..-10 s` and `+300..+1140 s`) rather than running simultaneously, so each station-day gets one encounter-level dominant `IPI` rather than individual per-track `IPI`s.
- **Encounter clustering & abstention:** Merging consecutive same-site days separated by `<= 2` days (`S2_ENCOUNTER`, `n = 103`) preserves the partial Spearman `IPI`–`n_whales` relationship (`r = -0.217, p = 0.0365`; untouched `p = 0.0374`) and site segregation (`H = 20.92, p = 0.0001`), but weakens univariate `H1a`/`H1b` Mann-Whitney tests (`p = 0.137–0.216`). Qualifying days also over-represent louder, larger-group encounters relative to the `91` abstaining days.
- **Proxy, not sex or listening:** `IPI` proxies spermaceti-organ length, not genetic sex directly (`~3.8–4.3 ms` overlaps large females and subadult males), and none of these tests establishes acoustic listening between whales.

---

## 7. What to test next

To separate **true group-wide size homogeneity** from **persistent nearest-whale acoustic dominance** (`H2b`), and to compare coordination directly between female/immature units and bachelor-male groups without single-channel ambiguity, test a multi-channel wideband (`>= 64 kHz`) array or synchronized multi-tag archive where every localized whale track receives its own concurrent per-track `IPI`. Prediction: within-encounter spread of per-track `IPI`s in `n_whales >= 3` groups is smaller than within-site stranger pairings (`p < 0.01`), and `BLE`-style ranks (`n_whales >= 5`, `shared-course`, `side-by-side`) remain overwhelmingly `< 4.0 ms` when scored per track.

---

## 8. Reproducibility

All statistical tables and parity checks reproduce offline in pure Python 3.12 stdlib (`~20 s`, no network, no external packages) from [`experiments/adeon-wideband-ipi-days.csv`](../../experiments/adeon-wideband-ipi-days.csv) and `experiments/adeon/*.csv`:

```sh
python3 -I experiments/adeon_wideband_ipi_score.py --out-json /tmp/adeon_ipi_primary.json
python3 -I experiments/adeon_wideband_ipi_check.py --selftest
python3 -I experiments/adeon_wideband_ipi_check.py --primary-json /tmp/adeon_ipi_primary.json
```

See [experiments/README.md](../../experiments/README.md#adeon-375-512-khz-demography-and-size-coherence) for full expected values and the optional streaming extraction command (which requires `numpy`, `scipy`, `ffmpeg`, and public GCS access and reproduces all `498` checksums in [`experiments/adeon-wideband-ipi.sha256`](../../experiments/adeon-wideband-ipi.sha256)).
