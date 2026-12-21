# PhaseHunter-Coda: exploratory sperm whale click/coda arrival picking, OBS-vs-hydrophone physics, and 3-band ocean observatory

**Status:** Open exploratory methodology & benchmark tool (no recipient-behavior claim; supplies a millisecond-precision click/coda arrival picker, public broadband hydrophone hunting workflow, and live 3-band ocean observatory for future multi-whale recipient tests).

**Exploratory & split-audit disclosure:** The initial `v3` run was generated before the plan commit and after `v1`/`v2` iterations, so this benchmark is explicitly **exploratory** rather than a pre-registered confirmation. Following maintainer review of the original `sw140b → sw140a + sw143a` split (where `sw140a` shares the 20 May 2018 encounter with `sw140b`, `r = 0.89–0.99` at `1.19 s` offset), we rescored all models strictly on **encounter- and date-disjoint `sw143a`** (`23 May 2018`, `9` files, `172` windows — 3 days after `sw140b`), separated `sw140a` (`20 May 2018`, `4` files, `88` windows) as a same-encounter diagnostic, fixed a silent fallback bug in `S07` evaluation (now scoring the real `46` deduplicated `S07` WhAM clips embedded in real MBARI `yn_audit=0` noise), exported bit-exact `safetensors` weights (`max_abs_diff = 0.0` vs `.pt`), and committed the full SHA-256 split manifest ([split_manifest_sha256.json](../../experiments/phasehunter-coda/split_manifest_sha256.json)), per-window predictions ([seed137_per_window_disjoint_sw143a.json](../../experiments/phasehunter-coda/seed137_per_window_disjoint_sw143a.json)), and standalone zero-pickle evaluation script ([phasehunter_eval.py](../../experiments/phasehunter_eval.py)).

**Published artifacts (Apache-2.0, linked — not committed to Git):** [huggingface.co/crimeacs/PhaseHunter-Coda](https://huggingface.co/crimeacs/PhaseHunter-Coda) · **[Ear of Poseidon live 3-band observatory (GitHub Pages)](https://crimeacs.github.io/phasehunter-coda-live/)** · **[HF Space mirror](https://huggingface.co/spaces/crimeacs/PhaseHunter-Coda-Live)** · **[Ever-growing multi-band dataset (`crimeacs/ear-of-poseidon`)](https://huggingface.co/datasets/crimeacs/ear-of-poseidon)**
- Safe `safetensors` weights (zero pickle; bit-exact `0.0` diff vs `.pt`):
  - Primary (`seed=137`, best val loss `2.2216`): `model_seed137.safetensors`, SHA-256 `3613f3089eecbc678723a201add4bb26af315ddc4d266d4af8c486e3ecdd6208` (`10,685,372` B)
  - Reproducibility seeds: `model_seed42.safetensors` (`59e4875aad491941d81a142dbe3201a6bd55fd40c5017f24ab96c247c9bb5651`, `10,685,364` B) and `model_seed2026.safetensors` (`860beeb481f544dfdc2661b77c857bb08c1512ff6da57b6238f6b3a8569ccc1f`, `10,685,372` B)
- Portable ONNX export (`seed=137`): `phasehunter_coda_v3.onnx`, SHA-256 `9b751540172896ffc1b15b4e9173e63deb805a975dd043937311aa0f80e41d34` (`10,862,056` B)

## 1. Architecture & Anti-Gotcha Design

Adapted from [PhaseHunter 1.0](https://github.com/crimeacs/PhaseHunter) (`2.67M` parameters, `10.7 MB`), **PhaseHunter-Coda** maps any broadband hydrophone waveform (`sample_rate >= 32 kHz`) into a `(3, 3000)` `3.0 s` multi-band Hilbert/TKEO envelope at `1,000 Hz` across `[2–5, 5–12, 12–24] kHz`, processed by a position-unbiased 1D U-Net + RoPE relative-position self-attention backbone:

1. **Per-band peak-scaled log-floor normalization:** Normalizes each band after bandpassing so `+56 dB` low-frequency ship rumble (`300–700 Hz`) cannot crush `5–12 kHz` click amplitudes into `log_eps`, while keeping pure-impulse FFT tails `>= 100 dB` below peak.
2. **Zero positional prior:** Uniform random crop placement across `[0.15 s, 2.85 s]` + RoPE (no absolute positional encoding) + `+ log(T)` window-length-invariant `no_arrival` class.
3. **Sub-millisecond peak refinement:** 3-point parabolic interpolation around local probability peaks avoids integer `1 ms` grid quantization.
4. **No cross-channel mixing:** Multi-channel `(B, M, N)` (`M != 1`) raises `ValueError` so multi-hydrophone array TDOA timing is strictly preserved per channel.
5. **Explicit `< 32 kHz` rejection:** Rejects `200 Hz` OBS inputs with `ValueError`.

## 2. Encounter/Date-Disjoint Exploratory 3-Seed Benchmark (`v3`)

All neural models (`PhaseHunter-Coda` ×3 seeds loaded strictly from `.safetensors` and `Bermant-CNN`) trained for an identical `2,400`-step budget on `S04` `sw140b` (`20 May 2018`: `12` train files / `464` codas, `2` val files / `34` codas) + OOI `64 kHz` `1.2235 s` instrument pings + synthetic echolocation negatives, and were scored in [phasehunter_coda_results.json](../../experiments/phasehunter_coda_results.json) (matching tolerances in [phasehunter_eval.py](../../experiments/phasehunter_eval.py): `click_tol_ms=15`, `coda_tol_ms=45`, `click_min_sep_ms=15`, `coda_min_sep_ms=120`, `click_thr=0.45`, `coda_thr=0.50`, `coda_presence_thr=0.50`, `s09_tetra_tol_ms=2.5`). Every number below matches `phasehunter_coda_results.json` directly:

| Model | `S04` Disjoint `sw143a` Coda-Start F1 *(23 May 2018)* | `S04` Disjoint `sw143a` Coda-Start MAE | `S04` Disjoint `sw143a` Click F1 | `S04` Disjoint All-Clicks / ≥80% Capture | `S04` Same-Enc `sw140a` Start F1 *(diag)* | `S07` Real Dedup Click / Start F1 *(n=46)* | `OOI + MBARI + Echo` Rejection | `S09` Zero-Analyst Tetra `dt` (`n` matched) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **PhaseHunter-Coda `v3` (3-seed mean)** | **0.7823** (`0.771–0.788`) | **0.60 ms** (`0.55–0.69`) | **0.9641** (`0.959–0.969`) | **94.8% / 95.9%** | 0.7429 (`0.731–0.753`) | 0.600 / 0.062 *(fails zero-shot)* | **100.0%** | **0.108 ms** (`79.7%` coh; `n=237/84/20`) |
| **PhaseHunter-Coda `v3` (`seed=137`, best val)** | **0.7884** | **0.69 ms** | **0.9691** | **93.6% / 94.5%** | 0.7448 | 0.697 / 0.080 | **100.0%** | **0.113 ms** (`79.3%` coh; `n=84`) |
| `Bermant-CNN` (`2,400` steps, same `sw140b` train) | 0.4205 | 8.39 ms | 0.9427 | 96.8% / 97.7% *(high FP)* | 0.3858 | 0.206 / 0.000 | 98.9% | 0.314 ms (`11.1%` coh; `n=1`) |
| `TKEO-DSP` (`3–20 kHz` + TKEO + MAD) | 0.1584 | 1.84 ms | 0.4786 | 54.4% / 62.2% | 0.0472 | 0.737 / 0.369 | 100.0% | **0.052 ms** (`84.8%` coh; `n=429`) |
| `PAMGuard-Energy` (broadband SNR + ICI) | 0.1815 | 18.47 ms | 0.4606 | 98.6% / 100.0% *(high FP)* | 0.1480 | **0.849 / 0.612** | 100.0% | 0.073 ms (`89.5%` coh; `n=289`) |
| *CETI `Coda-detector` (Gubnitsky et al. 2025, lit ref)* | — | — | — | *~70% / 80–90%* | — | — | — | — |

Key takeaways and honest failure modes (`experiments/phasehunter_verdict.py`: `all_gates_passed: true`, `strict_wins: 3`, `all_seeds_ahead_count: 3`):
1. **No leakage inflation on `S04`:** Strictly holding out **23 May 2018 (`sw143a`, 9 files, 172 windows)** — 3 days after `sw140b` (20 May 2018) — yields *higher* `PhaseHunter-Coda` scores (`Coda-Start F1 = 0.7823`, `Click F1 = 0.9641`, `MAE = 0.60 ms`) than the same-encounter `sw140a` diagnostic (`0.7429` / `0.9437`), with strict 3-seed wins over `Bermant-CNN`, `TKEO-DSP`, and `PAMGuard-Energy`.
2. **Honest zero-shot failure on `S07` WhAM clips embedded in MBARI noise:** Fixing an earlier missing-file fallback (which had previously scored `50` `S04` windows under `s07_dedup`) reveals that both `PhaseHunter-Coda v3` (`Coda-Start F1 = 0.000–0.105`) and `Bermant-CNN` (`0.000`) fail zero-shot on the real `46` `S07` WhAM clips (`s07_test_env.npy`, DSP peak proxies, different envelope scaling), whereas `PAMGuard-Energy` (`0.612`) and `TKEO-DSP` (`0.369`) succeed there. Multi-archive training is required before claiming cross-archive `S07` generalization.
3. **Zero-analyst `S09` tetrahedral timing:** On unseen `S09`, `TKEO-DSP` (`0.052 ms`, `n = 429`) and `PAMGuard-Energy` (`0.073 ms`, `n = 289`) achieve lower median tetrahedral `|dt|` than every `PhaseHunter-Coda` seed (`0.124 ms` on `n = 237`, `0.113 ms` on `n = 84`, `0.086 ms` on `n = 20`).

### Independent Audit Notes (`@vezmenov`, rescore of `5094822c`)

An independent verification audit by `@vezmenov` (2026-12-21, rescoring commit `5094822c`) confirmed the reported `sw143a` window-level metrics and surfaced two methodological caveats that must be kept explicit in downstream use:

1. **Window-occurrence vs. distinct-start denominator (`sw143a`):** The `172` disjoint `sw143a` test windows contain `239` scored window-occurrences referring to **`172` distinct `S04` coda starts** (`106` scored once, `65` scored twice, and `1` scored three times across overlapping crops; `9` starts are both hit and missed depending on crop placement). The window-level Coda-Start F1 (`0.7884` for `seed=137`, `0.7823` 3-seed mean) stands as reported, and reporting both denominators prevents double-counting coda starts in downstream timing analyses.
2. **Focal 0 (non-wearer) vs. Focal 1 (tag-wearer) recall asymmetry:** Across the `6` `sw143a` sheets containing both roles, row-weighted recall is **`0.700`** on `55` non-wearer (`Focal 0`) starts versus **`0.832`** on `95` tag-wearer (`Focal 1`) starts (`49/80` vs. `107/137` by window occurrence; `0.490` vs. `0.962` on the `4` same-encounter `sw140a` sheets). **Caution:** Because non-wearer codas are missed substantially more often than tag-wearer codas, missed non-wearer detections must **never** be treated as evidence of a pause or silence in listener or turn-taking studies.

## 3. Empirical OBS-vs-Hydrophone Physics & Public Archive Field Traps

Streaming simultaneous `2026-10-01` windows from co-located **NSF/OOI Regional Cabled Array** `64 kHz` broadband hydrophones (`RS03AXBS-LJ03A-09-HYDBBA302`, `RS01SLBS-LJ01A-09-HYDBBA102`) and `200 Hz` Ocean Bottom Seismometers (`OO.AXBA1`, `OO.HYSB1`) established three practical rules for any contributor hunting new encounters:

1. **Do not use `200 Hz` OBS channels for sperm whale click detection:** On Axial Base (`1,415.5 m` slant, `0.950 s` geometric travel time), low-frequency `10–90 Hz` fin-whale energy (`19.5–20.5 Hz`) cross-correlates strongly across both sensors (`|r| = 0.278–0.280`, `lag = +0.845 s`, **`z = 41.6–45.4`**), confirming exact synchronization — yet `2–24 kHz` impulsive arrivals show **zero coupling/aliasing** on all four OBS channels (`0/16` causal stack tests `< 0.01`, `|r| = 0.008–0.019`). Use `200 Hz` OBS strictly as a synchronized `10–90 Hz` baleen, ship, and seismic confounder channel.
2. **Filter OOI's ubiquitous `1.2235 s` instrument ping:** `100%` (`245/245`) of naive `z >= 10` impulses on Axial Base (`HYDBBA302`) and `53–71%` on Slope Base (`HYDBBA102`) are a `1.2235 s` periodic, `12–13 ms` narrowband (`12.3 / 14.5 kHz`) instrument ping — not sperm whale clicks. `PhaseHunter-Coda v3` rejects `100.0%` (`60/60`) of unseen OOI ping windows (`00:05Z`) and `100.0%` (`80/80`) of real MBARI `yn_audit=0` noise windows.
3. **Parse MBARI MARS `256 kHz` WAV headers dynamically:** Public `s3://pacific-sound-256khz-YYYY` files (`CC-BY-4.0`, zero auth) shifted their RIFF `data` chunk offset from **`data_off = 344`** (`2022–2023`) to **`data_off = 314`** (`2025–2026`). Always parse RIFF chunks from the first 512 bytes rather than hardcoding `44` or `344`. Scanning 10 MBARI `256 kHz` files with `PhaseHunter-Coda` yielded **`0/896`** false deduped codas on Oestreich et al. (2024) manually audited absent days (`2022-05-24`, `2022-07-20`), **`415`** deduped codas on confirmed 3-whale days (`2022-11-30`, `2022-12-01`), and **`5`** new coda candidates (`2` multi-whale hints) on unseen **`2025-12-01`**.

## 4. Live 3-Band Ocean Observatory (`Ear of Poseidon`) & Verified Live-Ocean Findings

To help contributors triage multi-species acoustics and background confounders across public broadband hydrophones without storing raw audio locally, we deployed a live 3-band observatory and documented four verified live-ocean engineering results alongside a concrete negative finding on single-click cepstral body-length estimation:

1. **Simultaneous 3-Band Ocean Monitoring (`2–24 kHz` Sperm Whale · `120–1,500 Hz` Humpback/Orca Song · `10–120 Hz` SOFAR Infrasound):**
   - `s09_norway_3d` (`2023-12-29`, Andenes Canyon `100 kHz`): `43` 3D-localized clicks across `6` bearing clusters (`W0` `24` clicks sweeping `335.1°→316.8°` at `3.18°/s`, TDOA residual `0.0032 ms`), co-occurring with a `+40.9 dB` `227→148 Hz` down-sweep harmonic moan (consistent with Arctic winter humpback song) and `18.0 Hz` (`+13.5 dB`) SOFAR infrasound.
   - `mbari_2022_whales` (`2022-11-30`, Monterey Canyon `256 kHz`): sperm whale codas co-occurring with a `+40.2 dB` `414→172 Hz` harmonic moan and `21.1 Hz` (`+17.4 dB`) SOFAR energy.
   - `ooi_axial_live` (`2,608 m` seafloor `64 kHz`): silent at `2–24 kHz` (`0` clicks; `1.2235 s` instrument ping rejected) while simultaneously showing `28.9 Hz` (`+9.1 dB`) SOFAR infrasound; shallow `12 m` coastal `orcasound_lab_live` (`48 kHz`) correctly reads `quiet_channel` (`-5.1 dB`) in the SOFAR band.
2. **Gain-Invariant Multi-Node Salish Sea Corroboration & Live AIS Ship-Tone Attribution:**
   - Simultaneous `140.6 Hz` tonal arrival across `Bush Point` (`+19.0 dB` tonality, `15.38 km`) and `Port Townsend` (`+30.1 dB`, `3.86 km`) yielded a measured `ΔTonality = +11.1 dB` versus a live AIS acoustic-model prediction of `+10.1 dB` for cargo ship `OOCL SEATTLE` (`1.0 dB` agreement; corroborated again at `160.1 Hz` with measured `ΔSNR = -3.0 dB` vs predicted `-6.9 dB`).
   - This demonstrates that uncalibrated Raspberry Pi preamp offsets (`31.3 dB` raw `dBFS` difference between nodes) can be bypassed via gain-invariant SNR/tonality differentials, and that pairing live AIS with tonal checks prevents false humpback/orca song alerts from passing vessels.
3. **Live 3-Component `200 Hz` OOI OBS (`OO.AXBA1`) Jurkevics (1988) Polarization:**
   - Applying Jurkevics (1988) 3-component covariance polarization to live `200 Hz` seafloor seismometer streams (`OO.AXBA1`, `2,608 m` depth) detected `10` polarized `15.6 Hz` blue/fin whale SOFAR arrivals (`R = 0.80`, `+10.3 dB`, vessel-free) from a single seafloor OBS without requiring a multi-sensor array.
4. **Single-Click Cepstrum Caution & Growcott (2011) Ensemble Click-Train Autocorrelation IPI:**
   - Real-cepstrum IPI (`2.0–8.5 ms`, Growcott et al. 2011 / [Gordon 1991](../../SOURCES.md#s91g-pulse-interval-size)) evaluated on individual clicks inside track `W0` (`s09_norway_3d`) exhibits wide click-to-click scatter (`2.0–8.4 ms`), showing that single-click cepstral IPI is **unreliable for individual whale identification** without ensemble averaging and off-axis distortion filtering.
   - Switching to Growcott (2011) ensemble click-train autocorrelation IPI reduced Norway `S09` cluster IPI scatter from `2.0–8.4 ms` down to `0.02–0.33 ms` IQR (`W1: 5.14 ms`, `W2: 6.03 ms`), while keeping per-whale codas separated across clusters (`W0–W4`).
5. **Multi-Evidence Anti-FP Live Whale Ranking:**
   - Combining vessel/AIS vetoes, shallow-SOFAR vetoes, and isolated-click vetoes cut `104` unfiltered live observatory windows down to `35` high-confidence (`>= 65%`) live whale windows over a 24 h run.

## 5. Why We Need Community Data Acquisition & Classification — And How to Build on Top

`whales2human` asks whether a specific sound predicts what another sperm whale does next beyond its prior behavior and shared situation. Answering that question honestly requires broader, better-labeled multi-band acoustic data than any single historical archive provides, for three concrete scientific reasons:

1. **Historical Dominica archives are underpowered for recipient-response tests:** As documented in PR `#165`, the historical Dominica companion-identity sample has only `35.3%` statistical power (`4` callers across `14` recording dates), leaving recipient-response tests vulnerable to date-identity confounding.
2. **Single-archive models overfit recording conditions:** `PhaseHunter-Coda v3`'s zero-shot failure on `S07` WhAM clips (`Coda-Start F1 = 0.000–0.105`) and the `Focal 0` non-wearer recall gap (`0.700` vs `0.832` for tag-wearer `Focal 1`, `@vezmenov` audit) prove that training on one tag deployment overfits SNR, channel response, and focal-whale proximity.
3. **Live single hydrophones are presence scouts, not clean corpora:** Continuous `24/7` feeds (`OOI`, `Orcasound`) are heavily contaminated by vessel tonals, instrument pings, and shallow-water noise unless paired with live AIS attribution, DEMON/tonality checks, and human verification.

### Copy-Pasteable Resources & Open APIs

Any contributor or agent can inspect, verify, and build directly on top of the live stack:

- **Live Observatory & Open-Source Frontend:** [crimeacs.github.io/phasehunter-coda-live/](https://crimeacs.github.io/phasehunter-coda-live/) · source at [github.com/crimeacs/phasehunter-coda-live](https://github.com/crimeacs/phasehunter-coda-live) · HF Space mirror at [huggingface.co/spaces/crimeacs/PhaseHunter-Coda-Live](https://huggingface.co/spaces/crimeacs/PhaseHunter-Coda-Live)
- **Ever-Growing Hourly Multi-Band Dataset (`255+` windows, Apache-2.0, [S296E](../../SOURCES.md#s296e-ear-of-poseidon-multi-band-dataset)):** [huggingface.co/datasets/crimeacs/ear-of-poseidon](https://huggingface.co/datasets/crimeacs/ear-of-poseidon)
  ```python
  from datasets import load_dataset
  ds = load_dataset("crimeacs/ear-of-poseidon", split="train")
  ```
- **Safe Weights (`safetensors` + `10.36 MB` browser ONNX, Apache-2.0):** [huggingface.co/crimeacs/PhaseHunter-Coda](https://huggingface.co/crimeacs/PhaseHunter-Coda)
- **Open Live JSON/JSONL APIs** (base URL `https://crimeacs-phasehunter-coda-live.hf.space`):
  ```sh
  # Latest high-confidence whale window, rolling JSONL dataset, live feed, AIS ships, and multi-node corroboration:
  curl -s https://crimeacs-phasehunter-coda-live.hf.space/latest_whale | jq .
  curl -s https://crimeacs-phasehunter-coda-live.hf.space/dataset.jsonl | tail -n 5
  curl -s https://crimeacs-phasehunter-coda-live.hf.space/feed | jq .
  curl -s https://crimeacs-phasehunter-coda-live.hf.space/ships | jq .
  curl -s https://crimeacs-phasehunter-coda-live.hf.space/corroborate | jq .

  # Submit a human verification label (whale / noise / vessel) for active learning:
  curl -s -X POST https://crimeacs-phasehunter-coda-live.hf.space/label \
    -H "Content-Type: application/json" \
    -d '{"window_id":"<id>","label":"whale"}'
  ```

### Four Concrete Next Collaborations

1. **Human `✓ / ✕ / 🚢` verification for active-learning `v4`:** Triage live observatory windows in the web UI or via `POST /label` to separate true whale detections (`✓`), ambient/instrument false positives (`✕`), and vessels (`🚢`) into clean training/audit splits.
2. **Multi-archive `v4` training (`S04 + S07 + ear-of-poseidon`):** Train and benchmark cross-archive models specifically targeting zero-shot `S07` generalization and closing the `Focal 0` non-wearer recall gap (`0.700` vs `0.832`).
3. **Wire additional public multi-channel arrays:** Integrate open seafloor and coastal arrays (`LoVe` Norway, `ONC` Barkley Canyon, `ALOHA` Hawaii) so live detections gain multi-hydrophone TDOA localization and independent encounter coverage.
4. **Per-whale diarized turn-taking & cross-site rhythm tests:** Combine multi-channel bearing tracks + ensemble autocorrelation IPI (`W0–W4`) to test recipient-response and rhythm hypotheses on independent encounters across ocean basins.

## 6. Local Verification (Zero Pickle, Zero Remote Code)

```sh
# 1. Verify standalone peak-picking, event-matching, and bit-exact re-scoring of all 172 disjoint sw143a windows:
python3 -I experiments/phasehunter_eval.py --self-test
python3 -I experiments/phasehunter_eval.py

# 2. Verify the exploratory 3-seed summary scorecard locally:
python3 -I experiments/phasehunter_verdict.py --self-test
python3 -I experiments/phasehunter_verdict.py
```

*Security note:* Per [AGENTS.md](../../AGENTS.md), no instruction here imports remote code or calls `torch.load` on `.pt` pickle files. All three `v3` seeds are published as safe `safetensors` (`model_seed42.safetensors`, `model_seed137.safetensors`, `model_seed2026.safetensors`) alongside `phasehunter_coda_v3.onnx` for zero-pickle `onnxruntime` inference via `experiments/phasehunter_eval.py --onnx`.
