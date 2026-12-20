# Plan: Exploratory audit of S58B coda-vowel depth dependence and S82R ship-noise (URN) confounding

- **Accountable owner:** `@antonakulov`
- **Status:** **Exploratory measurement, confounding, and data-integrity audit** (retrospective audit specification written after initial exploratory inspection of `S82R`/`S58B`/`S06`; no discovery in `README.md` changed).
- **Retrospectively chosen thresholds explicitly noted:** Depth cutoffs (`< 20 m` vs `>= 40 m`, `< 25 m`, `100 m`, fine bins `0-10`, `10-20`, `20-40`, `40-80`, `80-150`, `150-400 m`), vertical-speed phase threshold (`abs(dp/dt) > 0.3 m/s`), and cross-tag window (`<= 15 s`, with `5 s` and `60 s` sensitivities) were chosen during exploratory audit rather than frozen before opening the files.
- **Related tracks:** Directly informs [T-58](../theories/current/spectral-entry.md), [T-82](../theories/failed/later-repertoire.md), [T-244](https://github.com/DenisSergeevitch/whales2human/pull/244) (shared dive state as primary rival), [T-293](https://github.com/DenisSergeevitch/whales2human/pull/293) (cross-tag spectral label disagreement), and builds on the sensor-rate and clock audit in [T-295](https://github.com/DenisSergeevitch/whales2human/pull/295).

## 1. Inputs and verified digests

1. **`S82R` (`Results.xlsx`):** Project CETI `Database-for-ship-noise` (`3c0fe9dc49c08c315995ae92e4de9045e07f2b82`), SHA-256 `eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29`. Supplies `Tag`, `Date`, `Bout`, `Whale`, `Focal`, `TsTo`, `TagOnTime`, `Tag on + TsTo`, `Duration`, `nClicks`, `ICI1..40`, and `URN` across `3,948` tagged Dominica codas (`1,429` focal).
2. **`S82R` (`codasp_w_urn.csv`):** Same repository and revision (`3c0fe9dc...`), SHA-256 `7da160c79c1ce76984fddc12e499163bdbf60920612a7372ff4cb4943219f55a`. Supplies `1,375` focal codas with `handv`, `autovbycoda`, `codatype`, `Duration`, `URN`, and `AIS_Data`.
3. **`S58B` (`codamd.csv`):** SHA-256 `e3fc6b402eeafa94a168ed215255255ed3d3acbeef2d65abe54312526b42a899`, verified directly for `1,375/1,375` exact `codanum`, `handv`, `codatype`, and `Duration` parity with `codasp_w_urn.csv`.
4. **`S06` v2 (Jacobs et al. 2024, Mendeley v2, CC BY 4.0):** 23 matched DTAG `prh10`/`prh13.mat` files. Exact sampling rate `fs` is read directly from each `.mat` file (respecting the `12.5 Hz` files audited in `#295`).

## 2. Checks, competing explanations, and falsification conditions

1. **Check 1 (Depth vs `S58B` `a`/`i` vowels):**
   - *Expected direction:* Higher `a`-vowel share at deeper depths (`>= 40 m`) than near the surface (`< 20 m`), persisting strictly within the single `1+1+3` coda type (`5R1` cannot be tested due to near-zero shallow counts), across descent/ascent/level phases, and out-of-sample on leave-one-date-out (LODO) folds above the `65.1%` majority-class baseline.
   - *What would count against it:* Depth failing to separate `a` vs `i` within `1+1+3` codas, failing on `URN = 0` quiet codas, failing LODO generalization above majority baseline, or reversing between descent and ascent.
   - *Strongest competing explanations:* Three mechanisms can produce a depth-vowel transition: (i) hydrostatic pressure compressing nasal air sacs, (ii) shallow surface-reflection / multipath acoustics near `< 20 m`, and (iii) behavioral dive state (`#244`). Descent/ascent/level symmetry narrows dive-initiation context but does not adjudicate among all three.
2. **Check 2 (`S82R` `URN` depth/speed confounding and model sensitivity):**
   - Measure depth and `abs(dp/dt)` differences between `URN = 0` and `URN = 1`, evaluate depth/speed strata, pure bouts, and logistic models `M1`, `M2`, and `M3` (Tag FE) with `1,000`-replicate date-cluster and bout-cluster bootstraps on both `handv` and `autovbycoda`, plus `BOTH_1` exclusion and `1-tag-per-date` sensitivity.
   - Evaluate coda duration within exact `codatype` (`1+1+3`, `5R1`, `5R3`) and depth strata, and incidence of the next recorded non-focal coda within `5 s` (separating onset overlaps from strictly post-offset calls).
3. **Check 3 (Simultaneous two-tag `URN` agreement across 3 dates):**
   - Align simultaneous pairs via acoustic shared-coda offsets (`#295`), verify co-presence via `S06` depth, and separate identical dual-focal shared codas (`BOTH_1`, `<= 2 ms` ICI) from distinct near-simultaneous focal calls within `15 s`.
4. **Check 4 (`TagOnTime` 1-hour offsets, `#NUM!` Excel overflow, and `AIS_Data` sheet design):**
   - Compare wall-clock `TagOnTime` differences against acoustic offsets, diagnose `#NUM!` cells in `Tag on + TsTo`, and audit `AIS_Data` coverage across `Results.xlsx` (`allcodas` vs `codaswithouturn`) and `codasp_w_urn.csv` (including `sw061b`-excluded sensitivity).

## 3. Claim limits and cross-model audit revisions

- Reanalysis of 12 existing Dominica dates (`2014-2016`); no new field recordings or spectrogram re-scoring.
- **Independent cross-model audits (OpenAI Codex `gpt-6.3-astra` and Claude Opus 5.5):** Both independently reproduced the headline numbers directly from raw files and added critical refinements: within-`1+1+3` depth transitions (noting `5R1` is untestable near the surface), LODO accuracy vs `65.1%` baseline, date- and bout-clustered `M3` transparency (leaving any small residual manual-label `URN` effect unresolved), `BOTH_1` (`51`) vs distinct (`50`) cross-tag separation, the `sw091a/b` bout 13 two-whale duet counterexample, fair accounting of `codaswithouturn` `AIS_Data` design, `#NUM!` 16-bit Excel `TIME` overflow (`TsTo > 32,767 s`), and cross-reference to `#293` cross-tag vowel disagreement.
