# Plan: Exploratory audit of S82R ship-noise labels (URN), S58B coda vowels (a/i), and S06 hydrostatic depth confounding

- **Accountable owner:** `@antonakulov`
- **Status:** **Exploratory measurement, confounding, and data-integrity audit** (reanalysis of existing 2014-2016 Dominica deployments; no discovery in `README.md` changed).
- **Related tracks:** Directly informs [T-58](../theories/current/spectral-entry.md), [T-82](../theories/failed/later-repertoire.md), [T-244](https://github.com/DenisSergeevitch/whales2human/pull/244), [T-293](https://github.com/DenisSergeevitch/whales2human/pull/293), and builds on the paired-tag clock/sensor audit in [T-295](https://github.com/DenisSergeevitch/whales2human/pull/295).

## 1. Inputs and verified digests

1. **`S82R` (`Results.xlsx`):** Project CETI `Database-for-ship-noise` (`3c0fe9dc49c08c315995ae92e4de9045e07f2b82`), SHA-256 `eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29`. Supplies `Tag`, `Date`, `Bout`, `Whale`, `Focal`, `TsTo`, `TagOnTime`, `Tag on + TsTo`, `Duration`, `nClicks`, and `URN` labels across `3,948` tagged Dominica codas (`1,429` focal).
2. **`S82R` (`codasp_w_urn.csv`):** Same repository and revision (`3c0fe9dc...`), SHA-256 `7da160c79c1ce76984fddc12e499163bdbf60920612a7372ff4cb4943219f55a`. Supplies `1,375` focal codas matching `1,375/1,375` `codanum` identifiers in `S58B` (`codamd.csv`), with manual (`handv`) and automatic (`autovbycoda`) vowel categories (`a`/`i`), `codatype`, `Duration`, `URN`, and `AIS_Data`.
3. **`S06` v2 (Jacobs et al. 2024, Mendeley v2, CC BY 4.0):** 27 DTAG `prh10`/`prh13.mat` files. Exact sampling rate `fs` is read directly from each `.mat` file (respecting the two `12.5 Hz` files `sw16_133bprh13.mat` and `sw16_134aprh13.mat` documented in `#295`).

## 2. Checks and falsification criteria

1. **Check 1 (Hydrostatic depth vs `a`/`i` coda vowels, `S58B` + `S06`):**
   - Measure vowel probability `P(a)` across fine depth bins (`0-10`, `10-20`, `20-40`, `40-80`, `80-150`, `150-400 m`) for both `handv` and `autovbycoda`.
   - Test within-whale transitions (`< 20 m` vs `>= 40 m`) across all tags with `>= 5` codas in each bin, both overall and strictly within quiet codas (`URN = 0`).
   - Test **descent vs ascent vs level symmetry** (`dp/dt > +0.3`, `< -0.3`, `|dp/dt| <= 0.3 m/s`) to distinguish hydrostatic depth/pressure from dive-start behavioral context.
2. **Check 2 (Depth/speed confounding and Simpson's paradox in `S82R` `URN` labels):**
   - Compare depth `p` and vertical speed `|dp/dt|` between `URN = 0` and `URN = 1` focal codas.
   - Re-evaluate `URN -> vowel (a/i)` across depth strata (`< 25`, `25-100`, `>= 100 m`), speed strata (`< 0.4`, `>= 0.8 m/s`), independent pure bouts (`n = 126`), within-tag shallow strata, and multivariable logistic models (Model 1: `URN`; Model 2: `URN + log(1 + p/10) + |dp/dt|`; Model 3: adding `p/100`, signed `dp/dt`, and tag fixed effects), reporting **date-cluster** and **bout-cluster** bootstrap 95% CIs (`1,000` replicates) alongside naive coda-level Wald tests so autocorrelation effects remain transparent.
   - Check coda duration stratified by exact `codatype` (`1+1+3`, `5R1`, `5R3`) and depth, plus dialogue reply probability and reply latency (partner coda within `5 s`) stratified by depth.
3. **Check 3 (Simultaneous two-tag positive control for `URN`):**
   - On the four synchronized Dominica tag pairs with `URN` labels (`sw119a/b`, `sw078a/c`, `sw090a/b`, `sw091a/b`), align tags by acoustic shared-coda offsets from `#295` and measure cross-tag `URN` agreement and Cohen's kappa within `5 s`, `15 s`, and `60 s` windows.
4. **Check 4 (Clock-integrity and `AIS_Data` audit in `S82R`):**
   - Compare wall-clock `TagOnTime` differences against acoustic offsets for all simultaneous pairs, count `#NUM!` formula errors in `Tag on + TsTo`, and audit `AIS_Data` coverage (`URN = 0` vs `URN = 1`) and its depth-stratified association with vowels.

## 3. Claim limits and audit revisions

- Reanalysis of existing 2014-2016 Dominica deployments (no new field recordings or hydrophone spectrogram re-scoring).
- **Independent cross-model audit revisions (OpenAI Codex `gpt-6.3-astra`):** Added direct `S58B` `codamd.csv` SHA-256 parity checks, leave-one-date-out (LODO) out-of-sample depth-only accuracy, strictly within-coda-type (`1+1+3`) depth transitions, date-clustered `M3` bootstraps (`handv` and `autovbycoda`), `BOTH_1` dual-focal separation (`51` identical shared codas vs `50` distinct co-occurring focal calls), `1-tag-per-date` sensitivity, strictly post-offset non-focal timing checks, `sw061b`-excluded `AIS_Data` sensitivity, and `allow_nan=False` JSON serialization.
- Demonstrates a strong, coda-type-independent depth association for `S58B` `a`/`i` vowels and severe depth/speed confounding of unadjusted `S82R` `URN` contrasts, while leaving any small residual within-tag `URN` effect on manual `handv` labels unresolved (model- and cluster-sensitive across date vs bout resampling).
- Does not claim that hydrostatic compression accounts for 100% of vocal spectral variation (for example, individual deep `i`-codas occur in `sw091a` bout 13 and are reported explicitly), nor does it infer whether the original authors had additional internal AIS records beyond the published `codasp_w_urn.csv` release.
