# PhaseHunter-Coda: exploratory sperm whale click/coda arrival picking, OBS-vs-hydrophone physics, and 3-band ocean observatory

**Status:** Open exploratory methodology & benchmark tool (no recipient-behavior claim; supplies a millisecond-precision click/coda arrival picker, public broadband hydrophone hunting workflow, and live 3-band ocean observatory for future multi-whale recipient tests).

**Exploratory & leakage disclosure:** The `v3` summary in [phasehunter_coda_results.json](../../experiments/phasehunter_coda_results.json) was generated at `2026-12-20T19:49:12Z` (before the `19:53:47Z` plan commit and after `v1`/`v2` runs), so this benchmark is **exploratory** rather than a pre-registered frozen confirmation. In addition, post-submission review showed that the `S04` split (`sw140b` train/val vs `sw140a` + `sw143a` test) mixes two tags from the same 20 May 2018 encounter (`sw140a_Coda_15` vs `sw140b_Coda_19` cross-correlate at `r = 0.89–0.99` at a fixed `1.19 s` offset). Treat the `S04` table below as a same-encounter exploratory diagnostic pending an encounter/date-disjoint rescore with committed evaluation code, file-level SHA-256 split manifests, and per-window predictions.

**Published artifacts (Apache-2.0, linked — not committed to Git):** [huggingface.co/crimeacs/PhaseHunter-Coda](https://huggingface.co/crimeacs/PhaseHunter-Coda) · **[Ear of Poseidon live 3-band observatory (GitHub Pages)](https://crimeacs.github.io/phasehunter-coda-live/)** · **[HF Space mirror](https://huggingface.co/spaces/crimeacs/PhaseHunter-Coda-Live)** · **[Ever-growing multi-band dataset (`crimeacs/ear-of-poseidon`)](https://huggingface.co/datasets/crimeacs/ear-of-poseidon)**
- Primary checkpoint (`seed=137`, lowest validation loss `2.2216`): `phasehunter_coda_v3_seed137.pt`, SHA-256 `61b38c6ec5807aca82703f2a4a31b98aca81ff92e07f7adac7efefc8ca799e25`
- Reproducibility seeds: `seed42` (`e41613a84b955a6c20f614dfcf89d5cf93be7015db68a0195815ad21a31b6c34`) and `seed2026` (`dd410af6d44301a75b81b5d162989079ad8f33b4032eed43caf4523d4a0f42fc`)

## 1. Architecture & Anti-Gotcha Design

Adapted from [PhaseHunter 1.0](https://github.com/crimeacs/PhaseHunter) (`2.67M` parameters, `10.7 MB`), **PhaseHunter-Coda** maps any broadband hydrophone waveform (`sample_rate >= 32 kHz`) into a `(3, 3000)` `3.0 s` multi-band Hilbert/TKEO envelope at `1,000 Hz` across `[2–5, 5–12, 12–24] kHz`, processed by a position-unbiased 1D U-Net + RoPE relative-position self-attention backbone:

1. **Per-band peak-scaled log-floor normalization:** Normalizes each band after bandpassing so `+56 dB` low-frequency ship rumble (`300–700 Hz`) cannot crush `5–12 kHz` click amplitudes into `log_eps`, while keeping pure-impulse FFT tails `>= 100 dB` below peak.
2. **Zero positional prior:** Uniform random crop placement across `[0.15 s, 2.85 s]` + RoPE (no absolute positional encoding) + `+ log(T)` window-length-invariant `no_arrival` class.
3. **Sub-millisecond peak refinement:** 3-point parabolic interpolation around local probability peaks avoids integer `1 ms` grid quantization.
4. **No cross-channel mixing:** Multi-channel `(B, M, N)` (`M != 1`) raises `ValueError` so multi-hydrophone array TDOA timing is strictly preserved per channel.
5. **Explicit `< 32 kHz` rejection:** Rejects `200 Hz` OBS inputs with `ValueError`.

## 2. Exploratory 3-Seed Benchmark Summary (`v3`)

All neural models (`PhaseHunter-Coda` ×3 seeds and `Bermant-CNN`) trained for an identical `2,400`-step budget on `S04` `sw140b` (`14` files / `498` human-annotated codas) + deduplicated `S07` WhAM + MBARI `256 kHz` `yn_audit=0` noise + OOI `64 kHz` `1.2235 s` instrument pings + synthetic echolocation negatives, and were summarized in [phasehunter_coda_results.json](../../experiments/phasehunter_coda_results.json) (checked by [phasehunter_verdict.py](../../experiments/phasehunter_verdict.py)). Every number below matches `phasehunter_coda_results.json` directly:

| Model | `S04` Human Coda-Start F1 *(same-encounter split)* | `S04` Human Coda-Start MAE | `S04` Human Click F1 | `S04` All-Clicks Capture | `S04` ≥80%-Clicks Capture | `S07` Dedup Coda-Start F1 | `S07` Dedup Click F1 | `OOI Ping + MBARI + Echo` Rejection | `S09` Zero-Analyst Tetra `dt` (`n` matched) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **PhaseHunter-Coda `v3` (3-seed mean)** | **0.7664** (`0.760–0.778`) | **0.48 ms** (`0.39–0.55`) | **0.9552** (`0.948–0.962`) | **90.87%** (`88.2–93.4%`) | **93.56%** (`90.8–96.8%`) | **0.7613** (`0.745–0.773`) | **0.9391** (`0.933–0.948`) | **100.0%** | **0.108 ms** (`79.7%` coh; `n=237/84/20`) |
| **PhaseHunter-Coda `v3` (`seed=137`, best val)** | **0.7781** | **0.55 ms** | **0.9615** | **91.07%** | **93.08%** | **0.7660** | **0.9481** | **100.0%** | **0.113 ms** (`79.3%` coh; `n=84`) |
| `Bermant-CNN` (`2,400` steps, same splits) | 0.4141 | 8.81 ms | 0.9371 | 92.5% *(high FP)* | 94.8% *(high FP)* | 0.3843 | 0.9177 | 100.0% | 0.774 ms (`50.0%` coh; `n=5`) |
| `TKEO-DSP` (`3–20 kHz` + TKEO + MAD) | 0.1404 | 0.64 ms *(at 14% R)* | 0.4105 | 38.9% | 46.7% | 0.0602 | 0.3319 | 100.0% | **0.052 ms** (`84.8%` coh; `n=429`) |
| `PAMGuard-Energy` (broadband SNR + ICI) | 0.1897 | 17.60 ms | 0.4332 | 98.9% *(high FP)* | 100.0% *(high FP)* | 0.1436 | 0.3981 | 100.0% | 0.073 ms (`89.5%` coh; `n=289`) |
| *CETI `Coda-detector` (Gubnitsky et al. 2025, lit ref)* | — | — | — | *~70%* | *80–90%* | — | — | — | — |

In `experiments/phasehunter_verdict.py`, all four exploratory threshold gates pass (`all_gates_passed: true`, `strict_wins: 3`, `all_seeds_ahead_count: 5`), while two limitations must be stated plainly: (1) the `S04` split shares the 20 May 2018 encounter across `sw140b` and `sw140a`, so `S04` scores require an encounter-disjoint rescore; and (2) on unseen `S09`, `TKEO-DSP` (`0.052 ms`, `n = 429`) and `PAMGuard-Energy` (`0.073 ms`, `n = 289`) achieve lower median tetrahedral `|dt|` than every `PhaseHunter-Coda` seed (`0.124 ms` on `n = 237`, `0.113 ms` on `n = 84`, `0.086 ms` on `n = 20`).

## 3. Empirical OBS-vs-Hydrophone Physics & Public Archive Field Traps

Streaming simultaneous `2026-10-01` windows from co-located **NSF/OOI Regional Cabled Array** `64 kHz` broadband hydrophones (`RS03AXBS-LJ03A-09-HYDBBA302`, `RS01SLBS-LJ01A-09-HYDBBA102`) and `200 Hz` Ocean Bottom Seismometers (`OO.AXBA1`, `OO.HYSB1`) established three practical rules for any contributor hunting new encounters:

1. **Do not use `200 Hz` OBS channels for sperm whale click detection:** On Axial Base (`1,415.5 m` slant, `0.950 s` geometric travel time), low-frequency `10–90 Hz` fin-whale energy (`19.5–20.5 Hz`) cross-correlates strongly across both sensors (`|r| = 0.278–0.280`, `lag = +0.845 s`, **`z = 41.6–45.4`**), confirming exact synchronization — yet `2–24 kHz` impulsive arrivals show **zero coupling/aliasing** on all four OBS channels (`0/16` causal stack tests `< 0.01`, `|r| = 0.008–0.019`). Use `200 Hz` OBS strictly as a synchronized `10–90 Hz` baleen, ship, and seismic confounder channel.
2. **Filter OOI's ubiquitous `1.2235 s` instrument ping:** `100%` (`245/245`) of naive `z >= 10` impulses on Axial Base (`HYDBBA302`) and `53–71%` on Slope Base (`HYDBBA102`) are a `1.2235 s` periodic, `12–13 ms` narrowband (`12.3 / 14.5 kHz`) instrument ping — not sperm whale clicks. `PhaseHunter-Coda v3` rejects `100.0%` of unseen OOI ping windows (`00:05Z`).
3. **Parse MBARI MARS `256 kHz` WAV headers dynamically:** Public `s3://pacific-sound-256khz-YYYY` files (`CC-BY-4.0`, zero auth) shifted their RIFF `data` chunk offset from **`data_off = 344`** (`2022–2023`) to **`data_off = 314`** (`2025–2026`). Always parse RIFF chunks from the first 512 bytes rather than hardcoding `44` or `344`. Scanning 10 MBARI `256 kHz` files with `PhaseHunter-Coda` yielded **`0/896`** false deduped codas on Oestreich et al. (2024) manually audited absent days (`2022-05-24`, `2022-07-20`), **`415`** deduped codas on confirmed 3-whale days (`2022-11-30`, `2022-12-01`), and **`5`** new coda candidates (`2` multi-whale hints) on unseen **`2025-12-01`**.

## 4. Live 3-Band Ocean Observatory (`Ear of Poseidon`) & Negative/Caution Findings

To help contributors triage multi-species acoustics and background confounders across public broadband hydrophones without storing raw audio locally, we deployed a live 3-band observatory and documented a concrete negative finding on single-click cepstral body-length estimation:

1. **Simultaneous 3-Band Ocean Monitoring (`2–24 kHz` Sperm Whale · `120–1,500 Hz` Humpback/Orca Song · `10–120 Hz` SOFAR Infrasound):**
   - `s09_norway_3d` (`2023-12-29`, Andenes Canyon `100 kHz`): `43` 3D-localized clicks across `6` bearing clusters (`W0` `24` clicks sweeping `335.1°→316.8°` at `3.18°/s`, TDOA residual `0.0032 ms`), co-occurring with a `+40.9 dB` `227→148 Hz` down-sweep harmonic moan (consistent with Arctic winter humpback song) and `18.0 Hz` (`+13.5 dB`) SOFAR infrasound.
   - `mbari_2022_whales` (`2022-11-30`, Monterey Canyon `256 kHz`): sperm whale codas co-occurring with a `+40.2 dB` `414→172 Hz` harmonic moan and `21.1 Hz` (`+17.4 dB`) SOFAR energy.
   - `ooi_axial_live` (`2,608 m` seafloor `64 kHz`): silent at `2–24 kHz` (`0` clicks; `1.2235 s` instrument ping rejected) while simultaneously showing `28.9 Hz` (`+9.1 dB`) SOFAR infrasound; shallow `12 m` coastal `orcasound_lab_live` (`48 kHz`) correctly reads `quiet_channel` (`-5.1 dB`) in the SOFAR band.
2. **Honest Methodological Caution on Single-Click Cepstral IPI Body-Length Estimation:**
   - Real-cepstrum IPI (`2.0–8.5 ms`, Growcott et al. 2011 / [Gordon 1991](../../SOURCES.md#s91g-pulse-interval-size)) evaluated on individual clicks inside track `W0` (`s09_norway_3d`) exhibits wide click-to-click scatter (`2.0–8.4 ms`), demonstrating that single-click cepstral IPI is **unreliable for individual whale identification** without ensemble click-train autocorrelation averaging and off-axis distortion filtering.
3. **Open Reproducible Resources:**
   - Live 3-Band Observatory (**Ear of Poseidon**): [crimeacs.github.io/phasehunter-coda-live/](https://crimeacs.github.io/phasehunter-coda-live/) and [huggingface.co/spaces/crimeacs/PhaseHunter-Coda-Live](https://huggingface.co/spaces/crimeacs/PhaseHunter-Coda-Live)
   - Ever-growing Apache-2.0 multi-band Hugging Face Dataset ([S296E](../../SOURCES.md#s296e-ear-of-poseidon-multi-band-dataset)): [huggingface.co/datasets/crimeacs/ear-of-poseidon](https://huggingface.co/datasets/crimeacs/ear-of-poseidon) (`datasets.load_dataset("crimeacs/ear-of-poseidon", split="train")`)
   - Model weights & 3-seed bake-off archive: [huggingface.co/crimeacs/PhaseHunter-Coda](https://huggingface.co/crimeacs/PhaseHunter-Coda)

## 5. Local Verification & Next Steps

```sh
# Verify the exploratory 3-seed summary scorecard locally (no external downloads or pickle loading):
python3 -I experiments/phasehunter_verdict.py --self-test
python3 -I experiments/phasehunter_verdict.py
```

*Security & reproducibility note:* Per [AGENTS.md](../../AGENTS.md), this page does not instruct readers to import remote code or unpickle external `.pt` files (`torch.load`). Next steps before promoting the benchmark beyond exploratory status are: (1) re-splitting `S04` strictly by encounter and date with full train/val/test SHA-256 manifests, (2) committing the evaluation script, matching tolerances, and per-window predictions, and (3) exporting weights in `safetensors` format alongside local model definitions.
