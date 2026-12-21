# PhaseHunter-Coda: calibrated sperm whale click/coda arrival picking, OBS-vs-hydrophone physics, and public-stream how-to

**Status:** Open methodology & benchmark tool (no recipient-behavior claim; supplies a calibrated millisecond-precision click/coda arrival picker and public broadband hydrophone hunting workflow for future multi-whale recipient tests).

**Published weights (Apache-2.0, linked — not committed to Git):** [huggingface.co/crimeacs/PhaseHunter-Coda](https://huggingface.co/crimeacs/PhaseHunter-Coda) · **[Live ocean hydrophone demo (OOI 64 kHz & MBARI 256 kHz)](https://huggingface.co/spaces/crimeacs/PhaseHunter-Coda-Live)**
**Live observatory & open dataset:** [Ear of Poseidon full-screen live observatory](https://crimeacs.github.io/phasehunter-coda-live/) · [ever-growing open coda dataset (`crimeacs/ear-of-poseidon`)](https://huggingface.co/datasets/crimeacs/ear-of-poseidon)
- Primary checkpoint (`seed=137`, lowest validation loss `2.2216`): `phasehunter_coda_v3_seed137.pt`, SHA-256 `61b38c6ec5807aca82703f2a4a31b98aca81ff92e07f7adac7efefc8ca799e25`
- Reproducibility seeds: `seed42` (`e41613a84b955a6c20f614dfcf89d5cf93be7015db68a0195815ad21a31b6c34`) and `seed2026` (`dd410af6d44301a75b81b5d162989079ad8f33b4032eed43caf4523d4a0f42fc`)

## 1. Architecture & Anti-Gotcha Design

Adapted from [PhaseHunter 1.0](https://github.com/crimeacs/PhaseHunter) (`2.67M` parameters, `10.7 MB`), **PhaseHunter-Coda** maps any broadband hydrophone waveform (`sample_rate >= 32 kHz`) into a `(3, 3000)` `3.0 s` multi-band Hilbert/TKEO envelope at `1,000 Hz` across `[2–5, 5–12, 12–24] kHz`, processed by a position-unbiased 1D U-Net + RoPE relative-position self-attention backbone:

1. **Per-band peak-scaled log-floor normalization:** Normalizes each band after bandpassing so `+56 dB` low-frequency ship rumble (`300–700 Hz`) cannot crush `5–12 kHz` click amplitudes into `log_eps`, while keeping pure-impulse FFT tails `>= 100 dB` below peak.
2. **Zero positional prior:** Uniform random crop placement across `[0.15 s, 2.85 s]` + RoPE (no absolute positional encoding) + `+ log(T)` window-length-invariant `no_arrival` class.
3. **Sub-millisecond peak refinement:** 3-point parabolic interpolation around local probability peaks avoids integer `1 ms` grid quantization.
4. **No cross-channel mixing:** Multi-channel `(B, M, N)` (`M != 1`) raises `ValueError` so multi-hydrophone array TDOA timing is strictly preserved per channel.
5. **Explicit `< 32 kHz` rejection:** Rejects `200 Hz` OBS inputs with `ValueError`.

## 2. 3-Seed Frozen Benchmark Bake-Off (`v3`)

All neural models (`PhaseHunter-Coda` ×3 seeds and `Bermant-CNN`) trained for an identical `2,400`-step budget on strictly tag/date/SHA-256-grouped splits (`S04` `sw140b` `14` files / `498` human-annotated codas + deduplicated `S07` WhAM + MBARI `256 kHz` `yn_audit=0` noise + OOI `64 kHz` `1.2235 s` instrument pings + synthetic echolocation negatives) and scored once on four held-out benchmarks ([phasehunter_coda_results.json](../../experiments/phasehunter_coda_results.json), verified by [phasehunter_verdict.py](../../experiments/phasehunter_verdict.py)):

| Model | `S04` Human Coda-Start F1 | `S04` Human Coda-Start MAE | `S04` Human Click F1 | `S04` All-Clicks Capture | `S04` ≥80%-Clicks Capture | `S07` Dedup Coda-Start F1 | `S07` Dedup Click F1 | `OOI Ping + MBARI + Echo` Rejection | `S09` Zero-Analyst Tetra `dt` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **PhaseHunter-Coda `v3` (3-seed mean)** | **0.7664** (`0.760–0.778`) | **0.48 ms** (`0.39–0.55`) | **0.9552** (`0.948–0.962`) | **90.87%** (`88.2–93.4%`) | **93.56%** (`90.8–96.8%`) | **0.7613** (`0.745–0.773`) | **0.9391** (`0.933–0.948`) | **100.0%** | **0.108 ms** (`79.7%` coh) |
| **PhaseHunter-Coda `v3` (`seed=137`, best val)** | **0.7781** | **0.55 ms** | **0.9615** | **91.07%** | **93.08%** | **0.7613** | **0.9481** | **100.0%** | **0.113 ms** (`79.3%` coh) |
| `Bermant-CNN` (`2,400` steps, same splits) | 0.4141 | 9.04 ms | 0.9371 | 94.2% *(high FP)* | 96.5% *(high FP)* | 0.3843 | 0.9177 | 100.0% | 0.000 ms (`44.4%` coh) |
| `TKEO-DSP` (`3–20 kHz` + TKEO + MAD) | 0.1404 | 0.64 ms *(at 14% R)* | 0.4105 | 38.9% | 46.7% | 0.0602 | 0.3319 | 100.0% | 0.052 ms (`84.8%` coh) |
| `PAMGuard-Energy` (broadband SNR + ICI) | 0.1895 | 17.71 ms | 0.4332 | 98.9% *(high FP)* | 100.0% *(high FP)* | 0.1436 | 0.3981 | — | (`89.5%` coh) |
| *CETI `Coda-detector` (Gubnitsky et al. 2025, lit ref)* | — | — | — | *~70%* | *80–90%* | — | — | — | — |

All four frozen release gates pass: (1) beats all competitors on `S04` human Click F1 and Coda-Start F1 across all 3 seeds, (2) `100.0%` rejection on unseen MBARI ocean noise, OOI `1.2235 s` instrument pings, and echolocation negatives, (3) `< 0.8 ms` positional bias spread across early/mid/late thirds of the `3.0 s` window, and (4) `0.086–0.124 ms` zero-analyst `Tetra-Top ↔ Tetra-A` arrival consistency on unseen `S09` WhaleSonic `100 kHz` recordings.

## 3. Empirical OBS-vs-Hydrophone Physics & Public Archive Field Traps

Streaming simultaneous `2026-10-01` windows from co-located **NSF/OOI Regional Cabled Array** `64 kHz` broadband hydrophones (`RS03AXBS-LJ03A-09-HYDBBA302`, `RS01SLBS-LJ01A-09-HYDBBA102`) and `200 Hz` Ocean Bottom Seismometers (`OO.AXBA1`, `OO.HYSB1`) established three practical rules for any contributor hunting new encounters:

1. **Do not use `200 Hz` OBS channels for sperm whale click detection:** On Axial Base (`1,415.5 m` slant, `0.950 s` geometric travel time), low-frequency `10–90 Hz` fin-whale energy (`19.5–20.5 Hz`) cross-correlates strongly across both sensors (`|r| = 0.278–0.280`, `lag = +0.845 s`, **`z = 41.6–45.4`**), confirming exact synchronization — yet `2–24 kHz` impulsive arrivals show **zero coupling/aliasing** on all four OBS channels (`0/16` causal stack tests `< 0.01`, `|r| = 0.008–0.019`). Use `200 Hz` OBS strictly as a synchronized `10–90 Hz` baleen, ship, and seismic confounder channel.
2. **Filter OOI's ubiquitous `1.2235 s` instrument ping:** `100%` (`245/245`) of naive `z >= 10` impulses on Axial Base (`HYDBBA302`) and `53–71%` on Slope Base (`HYDBBA102`) are a `1.2235 s` periodic, `12–13 ms` narrowband (`12.3 / 14.5 kHz`) instrument ping — not sperm whale clicks. `PhaseHunter-Coda v3` rejects `100.0%` of unseen OOI ping windows (`00:05Z`).
3. **Parse MBARI MARS `256 kHz` WAV headers dynamically:** Public `s3://pacific-sound-256khz-YYYY` files (`CC-BY-4.0`, zero auth) shifted their RIFF `data` chunk offset from **`data_off = 344`** (`2022–2023`) to **`data_off = 314`** (`2025–2026`). Always parse RIFF chunks from the first 512 bytes rather than hardcoding `44` or `344`. Scanning 10 MBARI `256 kHz` files with `PhaseHunter-Coda` yielded **`0/896`** false deduped codas on Oestreich et al. (2024) manually audited absent days (`2022-05-24`, `2022-07-20`), **`415`** deduped codas on confirmed 3-whale days (`2022-11-30`, `2022-12-01`), and **`5`** new coda candidates (`2` multi-whale hints) on unseen **`2025-12-01`**.

## 4. Contributor How-To (Zero Local Audio Needed)

```sh
# 1. Verify the frozen 3-seed benchmark scorecard locally (no external data needed):
python3 -I experiments/phasehunter_verdict.py --self-test
python3 -I experiments/phasehunter_verdict.py

# 2. Run PhaseHunter-Coda v3 on any >= 32 kHz hydrophone WAV/FLAC (downloads 10.7 MB weights from HF):
pip install torch scipy soundfile huggingface_hub
python3 - <<'PY'
import torch, soundfile as sf
from huggingface_hub import hf_hub_download, snapshot_download
import sys

repo_dir = snapshot_download("crimeacs/PhaseHunter-Coda", allow_patterns=["model/*.py", "phasehunter_coda_v3_seed137.pt"])
sys.path.insert(0, repo_dir)
from model.phasehunter_coda import load_checkpoint, extract_envelopes

net = load_checkpoint(f"{repo_dir}/phasehunter_coda_v3_seed137.pt", device="cuda" if torch.cuda.is_available() else "cpu")
wave, sr = sf.read("your_3s_clip.flac", dtype="float32")
if wave.ndim > 1:
    wave = wave[:, 0]  # process multi-channel arrays one channel at a time
env = extract_envelopes(torch.from_numpy(wave[None]), sample_rate=sr, method="hilbert")
out = net.forward_all(env.to(next(net.parameters()).device))
print("p_coda_start:", 1.0 - float(torch.exp(out.log_prob[0, 1, -1]).item()))
PY
```
