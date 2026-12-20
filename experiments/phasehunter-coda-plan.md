# Frozen plan: PhaseHunter-Coda arrival-picking benchmark, OBS-vs-hydrophone physics check, and contributor how-to

**Status:** Exploratory-to-confirmatory methodology & benchmark contribution (does not claim a biological translation or recipient response; provides a calibrated millisecond click/coda arrival picker and public broadband hydrophone hunting guide for future recipient studies).

**Prior examination disclosure:** Before freezing the `v3` benchmark suite, we audited `S04` May Dominica (`60 kHz` FLAC + XLS), `S07` WhAM (`orrp/DSWP`), `S09` WhaleSonic (`100 kHz` tetrahedral HDF5), MBARI MARS (`256 kHz` `pacific-sound-256khz`), and OOI Regional Cabled Array (`64 kHz` `HYDBBA` + `200 Hz` OBS), ran an initial `v1`/`v2` training pass, and caught three code bugs (global std normalization under `+56 dB` ship rumble, `len(times) > 0` coverage masking, and local-slice `Calibrator` scaling) plus two field-archive confounders (OOI `1.2235 s` narrowband pings and MBARI `data_off=344` vs `314` WAV header shift). The `v3` 3-seed bake-off trained both `PhaseHunter-Coda` (seeds `42, 137, 2026`) and `Bermant-CNN` for an identical `2,400`-step budget on strictly tag/date/hash-grouped splits and scored all four held-out test benchmarks once under `experiments/phasehunter_verdict.py`.

## 1. Frozen benchmark & pass/fail rules
- **Training/val/test separation:**
  - `S04` May Dominica (`60 kHz` FLAC + human XLS): `sw140b` (`14` non-overlapping files, `498` codas) strictly for train/val (`2` stems held for val); `sw140a` + `sw143a` (`13` files, `260` codas) strictly held out for `S04_HUMAN` test.
  - `S07` WhAM DSWP: deduplicated by SHA-256 audio hash before splitting (zero leakage across duplicate clips).
  - Real ocean-noise & instrument-ping negatives: MBARI MARS `256 kHz` `yn_audit=0` absent days (`2022-01-09`, `2022-09-29` train; `2022-12-26` val; `2022-05-24` & `2022-07-20` held-out test) + OOI Axial Base `64 kHz` `1.2235 s` pings (`2026-10-01 00:00Z` train; `00:05Z` held-out test) + synthetic echolocation negatives.
  - `S09` WhaleSonic Dec 29 (`100 kHz`, `Tetra-A` vs `Tetra-Top` across `Rec-A..D`): zero-analyst physical timing check (never trained on `S09`).
- **Competitors evaluated on identical windows:** `PhaseHunter-Coda` (`v3`, 3 seeds: `42, 137, 2026`), `Bermant-CNN` (`2,400` steps, same splits), `TKEO-DSP` (`3–20 kHz` bandpass + Teager-Kaiser + adaptive MAD + ICI grouper), and `PAMGuard-Energy` (broadband SNR + ICI grouper), plus published `S04` literature reference from Gubnitsky et al. (*Sci Rep* 2025, CETI `Coda-detector`).
- **Release & evaluation gates (`experiments/phasehunter_verdict.py`):**
  - Strict win requires worst-of-3-seeds to beat best competitor by more than the 3-seed spread.
  - All 4 release gates: (1) beat competitors on `S04_HUMAN` Click F1 or Coda-Start F1, (2) `≥95%` rejection on unseen `REAL_NOISE_AND_PING`, (3) positional bias spread `< 5 ms` across early/mid/late thirds of the `3.0 s` window, (4) `S09` zero-analyst tetrahedral median `|dt| ≤ 0.50 ms`.

## 2. Empirical OBS vs broadband hydrophone physics check
- Test co-located OOI `64 kHz` broadband hydrophones (`HYDBBA102/302`) against `200 Hz` OBS (`OO.HYSB1`, `OO.AXBA1`) on simultaneous `2026-10-01` windows (`10–90 Hz` positive control vs `2–24 kHz` click coupling).
- Any claim that `200 Hz` OBS directly resolves sperm whale clicks is falsified if `2–24 kHz` click-triggered OBS stacks remain null while `10–90 Hz` fin-whale cross-correlation passes (`z > 10`).
