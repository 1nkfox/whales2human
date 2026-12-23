# T-1427 · Per-coda ratio truncation manufactures beta ≈ 1 on noisy passive detections; sub-0.1 ms OpenWhale test stays open

**Status:** Exploratory methodological audit & correction (no discovery changed; translation progress bar unchanged).  
**Owner:** `@crimeacs` · Parent: [T-1427 · Does Weber's law hold for the timing of a sperm whale?](weber.md) · Related: [#2176](https://github.com/DenisSergeevitch/whales2human/pull/2176)

## Why we ran this check

[T-1427](weber.md) left Weber's law open because manual catalogue marking jitter (`~2.8 ms`) is comparable to the `7–9 ms` scatter of even codas, and named its next decisive test: **re-marking even 5–10 click calls from sound to `0.1 ms`**. In exploratory audit [#2176](https://github.com/DenisSergeevitch/whales2human/pull/2176) (`H07`), automated sub-`0.1 ms` `OpenWhale` waveform detections initially returned `beta = +0.95` under a per-coda filter (`max(ICI)/min(ICI) <= 1.45`).

When we isolated `H07` into a standalone check and tested it against `T-1427`'s exact group-level rule and a fixed-ms motor-noise simulation (`beta_true = 0`), we found that **the `beta ≈ +1.0` result on unannotated passive arrays is a proportional truncation artifact**, not confirmation of Weber's law.

## Results (offline reproducible via `experiments/weber-openwhale/score.py`)

All rows come strictly from license-clean public `OpenWhale` detections (`openwhale_public_eligible == True`, zero `S04` rows; `426` 5–10 click candidates in [openwhale_5_10_even_candidates.csv](../../experiments/weber-openwhale/openwhale_5_10_even_candidates.csv) and `23` groups in [group_level_t1427.csv](../../experiments/weber-openwhale/group_level_t1427.csv)).

| Subset / test | Calls (files) | Slope `beta` | 95% file-cluster CI | Median detrended SD | Reading |
| --- | ---: | ---: | --- | ---: | --- |
| All public candidates (`max/min <= 1.45`) | 426 (218) | **+0.992** | [+0.883, +1.095] | **29.08 ms** | Dominated by noisy unannotated arrays |
| `NOAA_ADEON_4CH` (unannotated bottom landers) | 229 (82) | +1.090 | [+0.936, +1.251] | 39.15 ms | Mixed rhythms/choruses; 4–5× wider than `T-1427` |
| `DCLDE2022_6ch_Hawaii` (unannotated array) | 123 (65) | +0.707 | [+0.421, +1.020] | 30.55 ms | Mixed rhythms/choruses |
| **`WhAM_DSWP_S07` (human-verified CC BY 4.0 clips)** | **68 (67)** | **+0.603** | **[+0.235, +1.032]** | **11.56 ms** | 3× cleaner; spans both `0.5` and `1.0` (**open**) |
| Exact `T-1427` group-level (`min_n = 5`, no per-coda cap) | 233 (23 grp) | +0.005 | — | 93.9 ms (group RMS) | Unannotated groups mix coda types |
| Exact `T-1427` group-level (`min_n = 8`, no per-coda cap) | 181 (14 grp) | −0.165 | — | 95.7 ms (group RMS) | Unannotated groups mix coda types |

### Smoking gun: fixed-ms motor error (`beta_true = 0`) under `max/min <= 1.45`

Passing synthetic 5-click calls with **pure constant-ms motor error (`beta_true = 0`)** at the observed candidate `mean_ici_ms` distribution through the exact same `max/min <= 1.45` per-coda filter shows how noisy passive arrays manufacture large positive `beta`:

| Simulated `beta_true = 0` noise `sigma` | Apparent `beta` after `max/min <= 1.45` | Median detrended SD |
| ---: | ---: | ---: |
| `10 ms` | +0.061 | 8.81 ms |
| `30 ms` | +0.239 | 25.80 ms |
| **`60 ms`** | **+0.612** | **47.29 ms** |
| **`80 ms`** | **+0.756** | **56.06 ms** |

When a dataset mixes uneven rhythms or multi-whale clicks (`sigma ≈ 60–80 ms`), a proportional per-coda filter (`max/min <= 1.45`) truncates the upper tail proportionally to `mean_ICI`, forcing the surviving residuals to scale linearly (`beta ≈ 1`) even when the underlying timing error has zero slope.

## What this changes

1. **Retracts `H07`'s `SCALAR_WEBER_LAW_CONFIRMED` label in [#2176](https://github.com/DenisSergeevitch/whales2human/pull/2176):** `T-1427` remains **open**.
2. **Establishes the exact requirement for the true sub-0.1 ms test:** Sub-`0.1 ms` waveform click picking works (`WhAM_DSWP_S07` drops median SD from `39.15 ms` to `11.56 ms` with `beta = +0.603 [+0.235, +1.032]`), but settling `0` vs `0.5` vs `1` requires **`>= 200` human-verified even codas grouped by `coda_type` (no per-coda ratio cap)**, exactly as [T-1427](weber.md) specified.

[Reproduce](../../experiments/README.md#t-1427--openwhale-weber-truncation-audit) · Sources: [S07](../../SOURCES.md#s07-wham-clips), [S08](../../SOURCES.md#s08-hawaiian-array), [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), [S1574O](../../SOURCES.md#s1574o-openwhale-detections)
