# Single-hydrophone click amplitude and 16 kHz spectral-shape attribution decay sharply over 5–60 s across all 16 multi-whale ADEON seafloor dates

`[NEW]` · Stage 1 (`HEAR`) · @rskvazh · 2026-12-23 · reanalysis of reused `#1060` / [T-1435](adeon-click-attribution.md) Atlantic seafloor recordings (`0` new `SADEON` dates opened) · extends [T-1435](adeon-click-attribution.md) (`#1435`) and informs [T-1570](id-adeonline.md) (`#1570`) · [method specification](../../experiments/adeon-timescale-decay-plan.md) · [primary scorer](../../experiments/adeon_timescale_decay.py) · [independent blind checker](../../experiments/adeon_timescale_decay_check.py) · [checksums](../../experiments/adeon-listener.sha256) · [replay](../../experiments/README.md#adeon-single-hydrophone-click-attribution-timescale-decay)

## Summary

**`PASS_DECAY` across all `16 / 16` multi-whale `SADEON` dates (exact two-sided `2^16` whole-date sign-flip `p_auc = 0.000031`).** Reusing the unmodified 4-channel 3D direction-of-arrival (DOA) direct-path sperm whale (`SW`) reference tracks from merged [#1060](https://github.com/DenisSergeevitch/whales2human/pull/1060) ([adeon_listener.py](../../experiments/adeon_listener.py)) and mono-`Ch1` features from [T-1435](adeon-click-attribution.md) ([adeon_attribution.py](../../experiments/adeon_attribution.py)) across all `26` pinned deep-lander evaluation dates (`13 BLE + 13 SAV`, `734.86 MB`, `16 kHz / 24-bit`, `1` nine-minute file per calendar date; `0` new audio downloaded, `0` new dates opened; [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), [SADEONP](../../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata)), equal-date Leave-One-Date-Out (LODO) discrimination on `1:1` `Δt`-matched pairs (`dt` sanity `AUC = 0.4995` on `MEDIUM`, `0.500001` on `LONG`) decays sharply from `SHORT (0.05–2.50 s)` to `MEDIUM (5–20 s)` to `LONG (20–60 s)` on a stationary `790–900 m` seafloor receiver:

1. **`M_AMP` (`2.0–7.5 kHz` peak & RMS `|ΔdB|`):** Equal-date mean `BER` rises from `0.2771` to `0.3468` to `0.3753` (`+9.81` pp, `p_ber = 0.000031`), and `ROC-AUC` drops from **`0.7987` to `0.6970` to `0.6590`** (**drop `+0.1397`**, `95%` t-CI `[+0.0952, +0.1841]`, **`16/16` dates decayed**, `p_auc = 0.000031`, `BLE +0.1400` / `SAV +0.1392`, LODO deletion range `[+0.1303, +0.1469]`, max single-date leverage `6.7%`).
2. **`M_SPEC_16K` (gain-invariant `0.5–7.8` & `2.0–7.5 kHz` spectral shape):** Mean `BER` rises from `0.2699` to `0.3719` to `0.4174` (`+14.75` pp, `p_ber = 0.000031`), and `ROC-AUC` drops from **`0.8204` to `0.6883` to `0.6248`** (**drop `+0.1955`**, `95%` t-CI `[+0.1465, +0.2445]`, **`16/16` dates decayed**, `p_auc = 0.000031`, `BLE +0.1811` / `SAV +0.2141`, LODO range `[+0.1833, +0.2066]`, max leverage `6.3%`).
3. **`M_ACOUST_16K` (`AMP + SPEC + IPI` combined):** Mean `BER` rises from `0.2231` to `0.3258` to `0.3686` (`+14.55` pp), and `ROC-AUC` drops from **`0.8605` to `0.7447` to `0.6882`** (**drop `+0.1723`**, `95%` t-CI `[+0.1175, +0.2271]`, **`16/16` dates decayed**, `p_auc = 0.000031`, `BLE +0.1721` / `SAV +0.1726`, max leverage `7.6%`). `M_IPI_16K` starts near chance at `SHORT` (`0.4626 / 0.5717`) and falls to `0.4888 / 0.5126` (`+0.0590`, `16/16` decayed, below the `+0.10` drop threshold).
4. **Within-track acoustic divergence drives the collapse:** Across `SHORT → MEDIUM → LONG`, different-whale acoustic distance stays essentially flat (`|Δpk_dB|` `6.93 → 6.80 → 6.54 dB`, `spec_full` cosine `0.130 → 0.130 → 0.129`, `spec_bp` L2 `18.94 → 19.02 → 19.16`), while same-track acoustic distance roughly doubles (`|Δpk_dB|` `1.86 → 3.34 → 3.73 dB` [`3.96 dB` under strict `±10 s` simultaneous-span overlap], `spec_full` cosine `0.047 → 0.080 → 0.094` [`0.100`], `spec_bp` L2 `11.89 → 15.52 → 16.93` [`17.14`]) even while same-track 3D bearing change stays small (`1.30° → 1.75° → 2.89°` vs `57.3° → 58.8°` [`63.6°` strict] between different whales).
5. **Independent blind verification & cross-tracker replication:** An independent blind checker ([adeon_timescale_decay_check.py](../../experiments/adeon_timescale_decay_check.py), zero imports from the primary scorer, decoding all `26` FLACs via `flac -dc` 24-bit WAV pipe, `strict=True` calibration, independent `Ch1` feature extraction, `L-BFGS-B`, `rankdata`, and `itertools.product`) reproduces `M_AMP`, `M_SPEC_16K`, and `dt_sanity_auc` to **`1.17 × 10^-8`** (`34` checks) and confirms the full decay across `#1060`'s independent blind 3D tracker (`checker1060`, `15/15` dates, `p = 0.000061`: `M_AMP +0.1422`, `M_SPEC_16K +0.1732`, `M_ACOUST_16K +0.1651`) plus six post-hoc sensitivity checks (strict `±10 s` simultaneous track-span overlap, single frozen `SHORT` model, `Δt`-matched `SHORT`, equal-date training weights, dropping `< 24 h` adjacent `2019-05-01`, and excluding all `ADEON4_SAV` / `amar679` dates).

This directly qualifies [T-1435](adeon-click-attribution.md) and helps explain why self-updating mono trackers fail over longer tracks (`39%–46%` switch rates in `T-1435`; `394 / 2,719` intact five-mark blocks in [T-1570](id-adeonline.md)): on these stationary seafloor 3D-DOA tracks, short-lag received-level and `16 kHz` spectral similarity decay substantially over `5–60 s`, consistent with time-varying source–receiver geometry, off-axis beam orientation, or propagation-path variation rather than time-invariant individual vocal identity.

**No discovery changed. `README.md` and `assets/progress.json` are unchanged (Stage 1 `HEAR` remains at `3 / 4`).**

---

## 1. Primary LODO timescale-decay results (`16` paired dates: `9 BLE`, `7 SAV`)

All `26` pinned evaluation FLACs (`13 BLE + 13 SAV`) are accounted for identically to [T-1435](adeon-click-attribution.md): `16` multi-whale dates qualify in all three lag regimes (`SHORT`, `MEDIUM`, `LONG`), while the same `10` dates have `0` multi-whale overlap pairs.

*Parity with `T-1435` at `SHORT`:* Because [`adeon_timescale_decay.py`](../../experiments/adeon_timescale_decay.py) caps each date at `4,000` positive and `4,000` negative pairs per regime (after a `6,000`/class file pre-cap, seed `42`) with pooled class-balanced training weights, `SHORT` BER differs from `T-1435`'s full `490,590`-pair equal-date-weighted LODO by `0.0010` on `M_AMP` (`0.2771` vs `0.2781`) and `0.0037` on `M_SPEC_16K` (`0.2699` vs `0.2662`). Applying `T-1435`'s equal-date training weights in the companion checker reduces the `M_SPEC_16K` gap to `0.0001` (`0.2663` vs `0.2662`) with virtually identical decay (`+0.1962`, `16/16`).

| Model | `SHORT` (`0.05–2.50 s`) `BER / AUC` | `MEDIUM` (`5–20 s`, `dt 0.4995`) `BER / AUC` | `LONG` (`20–60 s`, `dt 0.5000`) `BER / AUC` | `SHORT → LONG` `AUC` Drop (`95%` t-CI) | `BER` Rise (`95%` t-CI) | Dates Decayed (`p_auc`, `exact_2^16`) | `BLE` / `SAV` Drop | LODO Range (`max lev`) | Gate (`H3a_ATL`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`M_AMP`** | `0.2771 / 0.7987` | `0.3468 / 0.6970` | `0.3753 / 0.6590` | **`+0.1397 [+0.0952, +0.1841]`** | `+0.0981 [+0.0680, +0.1283]` | **`16 / 16` (`0.000031`)** | `+0.1400 / +0.1392` | `[+0.1303, +0.1469]` (`6.7%`) | **`PASS_DECAY`** |
| **`M_SPEC_16K`** | `0.2699 / 0.8204` | `0.3719 / 0.6883` | `0.4174 / 0.6248` | **`+0.1955 [+0.1465, +0.2445]`** | `+0.1475 [+0.1190, +0.1760]` | **`16 / 16` (`0.000031`)** | `+0.1811 / +0.2141` | `[+0.1833, +0.2066]` (`6.3%`) | **`PASS_DECAY`** |
| **`M_ACOUST_16K`** | `0.2231 / 0.8605` | `0.3258 / 0.7447` | `0.3686 / 0.6882` | **`+0.1723 [+0.1175, +0.2271]`** | `+0.1455 [+0.1050, +0.1860]` | **`16 / 16` (`0.000031`)** | `+0.1721 / +0.1726` | `[+0.1592, +0.1822]` (`7.6%`) | **`PASS_DECAY`** |
| **`M_IPI_16K`** | `0.4626 / 0.5717` | `0.4723 / 0.5472` | `0.4888 / 0.5126` | `+0.0590 [+0.0305, +0.0876]` | `+0.0262 [+0.0102, +0.0422]` | `16 / 16` (`0.000031`) | `+0.0385 / +0.0854` | `[+0.0498, +0.0616]` (`15.6%`) | `FAIL` (`< +0.10`; near chance at `SHORT`) |

### Per-date breakdown across all `16` scored multi-whale dates

While equal-date means decrease monotonically from `SHORT → MEDIUM → LONG` for every model and **`16 / 16` dates decay from `SHORT → LONG`**, individual dates show realistic non-monotonic steps between `MEDIUM` and `LONG` (notably `2020-06-08 BLE`, a dense 6-whale chorus where `M_AMP` is `0.6996 → 0.6630 → 0.6681` and `M_ACOUST_16K` is `0.7047 → 0.6744 → 0.6811`):

| Date (UTC) | Site | Dep | `SHORT` pairs (`n1/n0`) | `LONG` pairs (`n1/n0`) | `M_AMP` `AUC` (`S → M → L`, `Δ S−L`) | `M_SPEC_16K` `AUC` (`S → M → L`, `Δ S−L`) | `M_ACOUST_16K` `AUC` (`S → M → L`, `Δ S−L`) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| `2018-11-29` | `BLE` | `ADEON3` | `913 / 885` | `4000 / 4000` | `0.7480 → 0.5109 → 0.4888 (+0.2591)` | `0.8803 → 0.6650 → 0.6157 (+0.2646)` | `0.9015 → 0.6410 → 0.5853 (+0.3162)` |
| `2018-12-18` | `BLE` | `ADEON3` | `4000 / 4000` | `4000 / 4000` | `0.8067 → 0.7117 → 0.7077 (+0.0991)` | `0.7495 → 0.6004 → 0.5440 (+0.2055)` | `0.8235 → 0.7192 → 0.6918 (+0.1317)` |
| `2019-04-17` | `SAV` | `ADEON3` | `4000 / 4000` | `4000 / 4000` | `0.8635 → 0.7381 → 0.6956 (+0.1679)` | `0.8967 → 0.7276 → 0.6977 (+0.1990)` | `0.9306 → 0.8180 → 0.7782 (+0.1524)` |
| `2019-04-30` | `SAV` | `ADEON3` | `1528 / 595` | `4000 / 4000` | `0.9368 → 0.8976 → 0.8716 (+0.0652)` | `0.8522 → 0.6109 → 0.4730 (+0.3792)` | `0.9265 → 0.8705 → 0.8165 (+0.1100)` |
| `2019-05-01` | `SAV` | `ADEON3` | `1991 / 751` | `4000 / 4000` | `0.8003 → 0.7938 → 0.7637 (+0.0366)` | `0.8088 → 0.7712 → 0.7277 (+0.0811)` | `0.8619 → 0.8400 → 0.8045 (+0.0574)` |
| `2019-08-26` | `BLE` | `ADEON3` | `4000 / 4000` | `4000 / 4000` | `0.7432 → 0.6540 → 0.6373 (+0.1059)` | `0.7385 → 0.6523 → 0.6186 (+0.1199)` | `0.7846 → 0.6972 → 0.6826 (+0.1020)` |
| `2019-10-15` | `BLE` | `ADEON3` | `3407 / 2546` | `4000 / 4000` | `0.6774 → 0.5588 → 0.5583 (+0.1192)` | `0.8161 → 0.6605 → 0.6224 (+0.1937)` | `0.7938 → 0.6521 → 0.6182 (+0.1755)` |
| `2019-10-30` | `BLE` | `ADEON4` | `4000 / 4000` | `4000 / 4000` | `0.8122 → 0.7312 → 0.7169 (+0.0953)` | `0.7830 → 0.6683 → 0.6097 (+0.1733)` | `0.8463 → 0.7681 → 0.7272 (+0.1192)` |
| `2019-11-05` | `BLE` | `ADEON4` | `4000 / 4000` | `4000 / 4000` | `0.7461 → 0.5967 → 0.5346 (+0.2115)` | `0.8173 → 0.6607 → 0.6097 (+0.2076)` | `0.8404 → 0.6695 → 0.6029 (+0.2374)` |
| `2020-04-02` | `SAV` | `ADEON4`* | `3722 / 4000` | `4000 / 4000` | `0.8581 → 0.7129 → 0.6114 (+0.2467)` | `0.8653 → 0.7179 → 0.5834 (+0.2819)` | `0.9054 → 0.7429 → 0.6193 (+0.2861)` |
| `2020-04-12` | `SAV` | `ADEON4`* | `631 / 271` | `4000 / 4000` | `0.8766 → 0.7462 → 0.5962 (+0.2804)` | `0.8409 → 0.6671 → 0.5298 (+0.3111)` | `0.9368 → 0.7647 → 0.5680 (+0.3689)` |
| `2020-04-14` | `BLE` | `ADEON4` | `4000 / 4000` | `4000 / 4000` | `0.9192 → 0.8677 → 0.8177 (+0.1015)` | `0.9369 → 0.8442 → 0.7668 (+0.1702)` | `0.9590 → 0.9041 → 0.8294 (+0.1297)` |
| `2020-05-03` | `SAV` | `ADEON4`* | `4000 / 4000` | `4000 / 4000` | `0.6927 → 0.5908 → 0.5608 (+0.1319)` | `0.7413 → 0.6166 → 0.5723 (+0.1690)` | `0.7542 → 0.6257 → 0.5880 (+0.1662)` |
| `2020-06-08` | `BLE` | `ADEON4` | `4000 / 4000` | `4000 / 4000` | `0.6996 → 0.6630 → 0.6681 (+0.0315)` | `0.6480 → 0.6251 → 0.6189 (+0.0291)` | `0.7047 → 0.6744 → 0.6811 (+0.0236)` |
| `2020-06-15` | `BLE` | `ADEON4` | `4000 / 4000` | `4000 / 4000` | `0.7507 → 0.5739 → 0.5136 (+0.2372)` | `0.9066 → 0.7463 → 0.6409 (+0.2657)` | `0.8915 → 0.6913 → 0.5782 (+0.3134)` |
| `2020-09-28` | `SAV` | `ADEON4`* | `4000 / 3476` | `4000 / 4000` | `0.8479 → 0.8041 → 0.8020 (+0.0459)` | `0.8444 → 0.7783 → 0.7670 (+0.0774)` | `0.9064 → 0.8380 → 0.8394 (+0.0670)` |

*\*`ADEON4_SAV` (`amar679`): `ADEON4_2019-10_SAV.csv` lacked a `ValidatedSeismic` column, and pooled 6-DOF calibration shows date-deletion sensitivity on `amar679` (documented in [T-1435](adeon-click-attribution.md#provenance-split-discipline-and-1127-orthogonal-invariance)). True LODO refit excluding all four `ADEON4_SAV` dates yields `12/12` decayed (`p = 0.000488`) across all three models below.*

---

## 2. Independent blind verification, cross-tracker check, and post-hoc sensitivities

[`experiments/adeon_timescale_decay_check.py`](../../experiments/adeon_timescale_decay_check.py) imports nothing from `adeon_timescale_decay.py`. It decodes all `26` FLACs via an independent `flac -dc` 24-bit WAV pipe, runs `strict=True` 6-DOF calibration, extracts independent `Ch1` features ([adeon_attribution_check.py](../../experiments/adeon_attribution_check.py)), fits L2 logistic regression via `scipy.optimize.minimize(method="L-BFGS-B")`, computes exact AUC via `scipy.stats.rankdata`, and enumerates `2^N` sign-flips via `itertools.product`.

- **Exact `primary1060` parity (`34` checks):** `M_AMP`, `M_SPEC_16K`, and `dt_sanity_auc` agree to **`max_abs_diff = 1.17 × 10^-8`** (`M_AMP` and `dt_sanity_auc` exact `0.00e+00`). Models including `M_IPI_16K` agree within `3.98 × 10^-3` (`M_ACOUST_16K` drop diff `0.00012`), reflecting `T-1435`'s documented Hanning-tapered vs untapered cepstrum difference between `adeon_attribution.py` and `adeon_attribution_check.py`.

| Post-hoc Sensitivity / Independent Check | Dates | `M_AMP` Drop (`n_dec`, `p_auc`) | `M_SPEC_16K` Drop (`n_dec`, `p_auc`) | `M_ACOUST_16K` Drop (`n_dec`, `p_auc`) | What competing explanation it addresses |
| --- | ---: | ---: | ---: | ---: | --- |
| **Primary (`primary1060`, `ov=10/20/60 s`)** | `16` | `+0.1397` (`16/16`, `0.000031`) | `+0.1955` (`16/16`, `0.000031`) | `+0.1723` (`16/16`, `0.000031`) | Baseline result (`2,456 / 96,000 = 2.56%` non-overlapping track neg pairs in `LONG`) |
| **Fixed `±10 s` + strict simultaneous track-span overlap** | `16` | **`+0.1403`** (`15/16`, `0.000061`) | **`+0.2048`** (`16/16`, `0.000031`) | **`+0.1766`** (`16/16`, `0.000031`) | Rules out overlap-window widening and non-overlapping sequential tracks (`0 / 88,752` non-ov neg pairs; `dt = 0.4999`) |
| **Single frozen `SHORT` model → primary `LONG`** | `16` | **`+0.1400`** (`16/16`, `0.000031`) | **`+0.1955`** (`16/16`, `0.000031`) | **`+0.1760`** (`16/16`, `0.000031`) | Rules out separate-classifier refitting across lags |
| **Single frozen `SHORT` model → strict `±10 s` span `LONG`** | `16` | **`+0.1408`** (`16/16`, `0.000031`) | **`+0.2048`** (`16/16`, `0.000031`) | **`+0.1822`** (`16/16`, `0.000031`) | Combined strictest test: same model, same `±10 s` clicks, `0` non-overlapping tracks |
| **`1:1` `Δt`-matched `SHORT` (`0.25 s` bins, `dt = 0.5000`)** | `16` | **`+0.1356`** (`16/16`, `0.000031`) | **`+0.1912`** (`16/16`, `0.000031`) | **`+0.1686`** (`16/16`, `0.000031`) | Rules out unmatched-`SHORT` vs matched-`LONG` asymmetry |
| **Equal-date training weights (`T-1435` weighting)** | `16` | **`+0.1397`** (`16/16`, `0.000031`) | **`+0.1962`** (`16/16`, `0.000031`) | **`+0.1733`** (`16/16`, `0.000031`) | Rules out pooled pair-count fold weighting (`SHORT M_SPEC_16K BER = 0.2663` vs `T-1435 0.2662`) |
| **In-band `2.0–7.5 kHz` (`M_SPEC_BP`)** | `16` | — | **`+0.1960`** (`16/16`, `0.000031`; strict `+0.2045`) | — | Rules out low-frequency ambient/noise bands `< 2 kHz` driving spectral decay |
| **Drop `< 24 h` adjacent `2019-05-01` (true LODO refit)** | `15` | **`+0.1474`** (`15/15`, `0.000061`) | **`+0.2031`** (`15/15`, `0.000061`) | **`+0.1799`** (`15/15`, `0.000061`) | Rules out next-day encounter dependence |
| **Exclude `ADEON4_SAV` / `amar679` (true LODO refit)** | `12` | **`+0.1267`** (`12/12`, `0.000488`) | **`+0.1896`** (`12/12`, `0.000488`) | **`+0.1564`** (`12/12`, `0.000488`) | Rules out `amar679` pooled-calibration sensitivity & missing `ValidatedSeismic` column |
| **Cross-tracker `checker1060` (`adeon_listener_check.py`)** | `15`* | **`+0.1422`** (`15/15`, `0.000061`) | **`+0.1732`** (`15/15`, `0.000061`) | **`+0.1651`** (`15/15`, `0.000061`) | Rules out `#1060` primary tracker implementation artifact (`med_dt = 0.4985`, `long_dt = 0.500005`) |

*\*Under `checker1060`, `2020-04-12 SAV` drops below the `>= 50`/class floor identically to `T-1435`, leaving `15` dates.*

---

## 3. Raw acoustic vs 3D-DOA angular drift (post-hoc mechanism diagnostic)

Equal-date mean of per-date medians across all `16` dates (`adeon-timescale-decay-check.json`, `raw_feature_and_3d_drift`):

| Regime (`16` dates) | `\|Δpk_dB\|` Same vs Diff | `spec_full` Cosine Same vs Diff | `spec_full` L2 Same vs Diff | `spec_bp (2–7.5 kHz)` L2 Same vs Diff | `3D-DOA` Angle Same vs Diff |
| --- | ---: | ---: | ---: | ---: | ---: |
| **`SHORT` (`0.05–2.50 s`)** | `1.86` vs `6.93 dB` | `0.047` vs `0.130` | `12.96` vs `21.50` | `11.89` vs `18.94` | `1.30°` vs `57.27°` |
| **`MEDIUM` (`5–20 s`)** | `3.34` vs `6.80 dB` | `0.080` vs `0.130` | `17.06` vs `21.59` | `15.52` vs `19.02` | `1.75°` vs `57.52°` |
| **`LONG` (`20–60 s`, primary)** | `3.73` vs `6.54 dB` | `0.094` vs `0.129` | `18.66` vs `21.71` | `16.93` vs `19.16` | `2.89°` vs `58.80°` |
| **`LONG` (`±10 s` + span overlap)** | `3.96` vs `6.81 dB` | `0.100` vs `0.132` | `18.89` vs `21.77` | `17.14` vs `19.24` | `2.78°` vs `63.60°` |

Between `0.05–2.5 s` and `20–60 s`, different-whale acoustic separation does not shrink appreciably, whereas **same-whale received-level and spectral distance roughly double** even while same-whale 3D bearing shifts by only `1.3° → 2.8°` (`~23×` smaller than the `63.6°` between-whale separation). This shows the decay is driven by rapid within-track loss of mono amplitude and spectral similarity rather than tracks drifting across one another in 3D space.

---

## 4. Counterexamples and claim limits

- **Counterexamples & edge dates:**
  1. **`2019-04-30 SAV` — Spectral collapse while received level stays separable:** `M_SPEC_16K` collapses from `0.8522` to `0.4730` (`+0.3792`, largest spectral drop of all `16` dates), whereas `M_AMP` retains `0.8716` (`+0.0652`) because the whales stay at distinct ranges.
  2. **`2020-06-08 BLE` — Dense 6-whale chorus floor:** Already noisy at `SHORT` (`M_AMP 0.6996`, `M_SPEC_16K 0.6480`), giving the smallest overall `SHORT → LONG` drops (`+0.0315` / `+0.0291`) and a slight `MEDIUM → LONG` uptick on `M_AMP` (`0.6630 → 0.6681`).
  3. **`2018-11-29 BLE` & `2020-06-15 BLE` — Near-complete collapse of `M_AMP` at `20–60 s`:** `M_AMP` drops from `0.7480 → 0.4888` and `0.7507 → 0.5136`.
- **Claim limits:**
  - **Reused recordings, conditional on `#1060` 3D-DOA tracks:** All `26` FLACs are reused from `#1060` / `T-1435` (`0` new `SADEON` dates opened), and mono attribution is conditioned on `#1060` 4-channel direct-path `SW` reference tracks (inheriting `#1060`'s pooled-deployment 6-DOF calibration on `amar679`, mitigated by the `12/12` `exclude_adeon4_sav` refit, and `T-1435`'s `3D` tracker assumptions, mitigated by `15/15` `checker1060` cross-tracker verification).
  - **No direct measurement of whale head orientation:** These seafloor recordings measure received sound and 3D bearing, not whale head pitch/yaw or body orientation. The `5–60 s` decay establishes that `16 kHz` single-hydrophone amplitude and spectral-shape cues lose a large fraction of their short-lag attribution power over tens of seconds (consistent with changing beam orientation, local propagation/multipath geometry, or click-level variability), without isolating which physical mechanism dominates.
  - **`16 kHz` foraging-click scope:** Results apply to `16 kHz` (`<= 7.8 kHz` Nyquist) deep-foraging search clicks; whether wideband (`>= 96 kHz`) recordings or surface social codas show slower spectral decay remains open for independent multi-sensor datasets.
