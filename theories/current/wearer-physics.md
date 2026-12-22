# Can level-invariant waveform physics separate a tag wearer's codas from other whales?

[T-1418] · [#1418](https://github.com/DenisSergeevitch/whales2human/pull/1418) · @meowfield (autonomous run with Antigravity) · 2026-12-22 · exploratory reanalysis of reused recordings · **INCONCLUSIVE** (`3/6` frozen gates passed)

**Cross-click waveform coherence and pulse-train crispness carry real signal across held-out dates even after equalizing SNR, but the frozen six-feature model does not clear every gate against loudness.** Stage 1 (`HEAR`) stays at `3/4` and no discovery changes.

Without loudness, SNR, or clipping, the frozen six-feature physics model (`M2_phys6`) reached **0.8605** leave-one-date-out ROC-AUC across three Dominica tag dates and two recording systems (`0.884` on `2015-03-02`, `0.860` on `2018-05-20`, `0.838` on `2018-05-23`; **0.8921** on unclipped views), and stayed at **0.8709** after injecting real in-clip noise to degrade unclipped wearers down to each tag's median non-wearer SNR (`0` synthetic noise fallbacks). On the 12-date `S07` boat-hydrophone stress set (`344` eligible clips, zero wearers), `M2_phys6` triggered at `P >= 0.8` on **0/344** (`0.0%`) and at `P >= 0.5` on **39/344** (`11.3%`), against **147/344** (`42.7%`) for the tag-relative loudness baseline `M1_rel` (caveat: boat recording hardware and 44.1 kHz bandwidth differ from tags).

However, **3 of the 6 frozen gates failed**:
- `G2` (incremental gain over `M1_rel`): combining physics with `M1_rel` (`M3`) lowered mean log loss on unclipped views (`0.3615 -> 0.3524` bits, stratified within-loudness-quartile permutation `p = 0.0410`) and on all views (`0.3080 -> 0.2978`), **but** cleared the `>= 0.05` bit / `>= 0.02` AUC per-date bar on only `1/3` dates (`2015-03-02` improved `+0.060` bits, `2018-05-23` `+0.017` bits / `+0.011` AUC, `2018-05-20` worsened `-0.047` bits).
- `G3` (`+-3 dB` level-matched pairs): `M2_phys6` ranked the wearer higher in **34/53** (`64.2%`, above the `60%` floor) and **31/42** (`73.8%`) unclipped, **but** lost to `M1_rel` (`43/53 = 81.1%`, `33/42 = 78.6%`). A post-hoc check showed `rel_level_db` alone still picks `Focal = 1` in `43/53` (`81.1%`) even inside `+-3 dB`, while `snr_db` alone falls below chance (`24/53 = 45.3%`, unclipped `15/37 = 40.5%`).
- `G5` (calibration): `M2_phys6` mean 10-bin ECE was **0.1364** (limit `<= 0.12`), and abstaining balanced accuracy was **0.8683** (`>= 0.85`) with **42.3%** abstention (limit `<= 40%`).

[Frozen plan](../../experiments/wearer-physics-plan.md) (`395e07ac4`, before any audio was downloaded) · [Primary script](../../experiments/wearer_physics.py) · [Zero-shared-code checker](../../experiments/wearer_physics_check.py) · [Offline replay](../../experiments/wearer_physics_replay_table.py) · [Post-hoc stereo diagnostic](../../experiments/wearer_physics_stereo_diag.py) · [Derived table](../../experiments/wearer-physics-rows.tsv) · [SHA-256 manifest](../../experiments/wearer-physics-archives.sha256)

## How this complements existing tracks

- [T-71](voice-marker.md): S19A table-IPI signatures (inconclusive, 8 far views). We use no table IPI as a classifier feature.
- [T-202](../failed/sensor-shape.md) and [T-215](../failed/spectral-change.md): cross-receiver spectral shape and between-click spectral changes for individual naming (failed).
- [T-748](caller-audio.md): peak level, envelope-ACF IPI distance to a 75th-percentile reference, and spectral centroid on `S04` + `S07`. Showed `Focal` labels behave like loudness (`AUC 0.94-0.99`) and audio IPI/centroid add nothing measurable. We exclude raw level, SNR, clipping, reference-IPI distance, and centroid from `M2_phys6`.
- [T-787](../failed/focal-band.md): first-click `0.5-2.5 / 3-18 kHz` ratio in `4 ms` (failed). We do not use that feature.
- [T-914](stereo-caller-label.md): stereo TDOA difference between pairs of codas on `sw061b` (two-source separator only). We use single-hydrophone `ch0` for `M2_phys6` and stereo TDOA only as an independent diagnostic.
- Open [#1395](https://github.com/DenisSergeevitch/whales2human/pull/1395), [#1399](https://github.com/DenisSergeevitch/whales2human/pull/1399), and [#1407](https://github.com/DenisSergeevitch/whales2human/pull/1407): individual `IDN` classification and omitted-caller rejection on `S07` 44.1 kHz boat clips. We perform no `IDN` naming; boat clips (`1-362`, 12 dates in 2005) serve solely as a zero-wearer false-alarm test.

## Data and eligibility

All audio files were streamed one at a time outside the checkout, SHA-256 verified (`642` archive entries in [wearer-physics-archives.sha256](../../experiments/wearer-physics-archives.sha256)), and deleted immediately after feature extraction (peak disk `< 25 MB`).

- **Primary tag panel (`710` eligible of `733` binary-labelled rows, `3` dates, `4` tags):**
  - `2015-03-02` (`sw061b`, [S07](../../SOURCES.md#s07-wham-clips) stereo 120 kHz `ch0` only, sequence-joined to [S19A](../../SOURCES.md#s19a-retagged-deployment) lines `2-219`, clip `1390` unmatched): `209` eligible (`108` wearer, `203` unclipped, `102` unclipped wearers; `8` `too_few_ipi_clicks`, `1` `too_few_clean_d2m_clicks`). Clips on this date share exact PCM overlaps ([T-83](../../experiments/waveforms-report.md)), so the date is the holdout unit.
  - `2018-05-20` (`sw140a`, `sw140b`, [S04](../../SOURCES.md#s04-may-recordings) mono 60 kHz, launch inventory excluding `b19`, `b21`, `b26` and blank-`Focal` sheets): `330` eligible (`153` wearer, `244` unclipped, `69` unclipped wearers; `12` `too_few_ipi_clicks`, `1` `too_few_clean_d2m_clicks`).
  - `2018-05-23` (`sw143a`, [S04](../../SOURCES.md#s04-may-recordings) mono 60 kHz): `171` eligible (`117` wearer, `63` unclipped, `13` unclipped wearers; `1` `too_few_ipi_clicks`).
- **Dual-tag overlap diagnostic:** `S04` `sw140a_15`/`b_19` and `sw140a_16`/`b_21` (`22` matched codas, held out from primary scoring).
- **Zero-wearer boat-hydrophone stress set:** `S07` mono 44.1 kHz clips `1-362` joined to [S01](../../SOURCES.md#s01-dominica-dialogues) `DominicaCodas.csv` lines `611-972` via [T-1011](../../experiments/s07-join-audit/clip-rows.csv) (`344` eligible across `12` dates in Jan-Mar 2005).

All features use a common `2-20 kHz` 4th-order zero-phase Butterworth bandpass (strictly below Nyquist for 44.1, 60, and 120 kHz) and exact physical millisecond windows. No turn/timing gaps, `ICI`, `TsTo`, coda type, role history, or table IPI enter any model.

## Leave-one-date-out results (all eligible views)

Equal-date means across `2015-03-02`, `2018-05-20`, and `2018-05-23`:

| Model | Features | Eq-date AUC | Forced BA | Log loss (bits) | Brier | ECE (10-bin) | Abst. BA (`0.2-0.8`) | Abst. rate |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `M0_prior` | training prevalence | 0.5000 | 0.5000 | 1.0209 | 0.2572 | 0.1169 | n/a | 1.000 |
| `M1_raw` | `peak_dbfs`, `snr_db` | 0.9601 | 0.8261 | 0.5044 | 0.1107 | 0.1204 | 0.8819 | 0.222 |
| `M1_rel` | `rel_level_db`, `snr_db` | 0.9687 | 0.8971 | 0.3080 | 0.0630 | 0.0443 | 0.9528 | 0.149 |
| `M1_clip` | `rel_level_db`, `snr_db`, `clipped_frac` | 0.9705 | 0.8986 | 0.3029 | 0.0625 | 0.0552 | 0.9533 | 0.183 |
| **`M2_phys6`** | **6 level-invariant physics features only** | **0.8605** | **0.8088** | **0.6994** | **0.1509** | **0.1364** | **0.8683** | **0.423** |
| `M3_rel+phys6` | `M1_rel` + 6 physics features | 0.9732 | 0.9138 | 0.2978 | 0.0620 | 0.0551 | 0.9642 | 0.146 |

Per-date breakdown for `M1_rel`, `M2_phys6`, and `M3_rel+phys6`:

| Held-out date (n, wearers) | `M1_rel` AUC / LL / ECE | `M2_phys6` AUC / BA / LL / ECE / abst. | `M3` AUC / LL / ECE |
| --- | --- | --- | --- |
| `2015-03-02` (`209`, `108`) | `0.977` / `0.278` / `0.042` | `0.884` / `0.871` / `0.529` / `0.088` / `0.33` | `0.987` / `0.217` / `0.040` |
| `2018-05-20` (`330`, `153`) | `0.971` / `0.336` / `0.034` | `0.860` / `0.769` / `0.785` / `0.146` / `0.35` | `0.964` / `0.383` / `0.062` |
| `2018-05-23` (`171`, `117`) | `0.958` / `0.311` / `0.057` | `0.838` / `0.786` / `0.783` / `0.176` / `0.59` | `0.969` / `0.294` / `0.064` |

### Univariate feature AUCs (`is_wearer = 1`)

| Feature | `2015-03-02` | `2018-05-20` | `2018-05-23` | Equal-date mean | Reading |
| --- | ---: | ---: | ---: | ---: | --- |
| `rel_level_db` (baseline) | 0.977 | 0.971 | 0.961 | 0.970 | Label proxy (`T-748`) |
| `snr_db` (baseline) | 0.919 | 0.909 | 0.862 | 0.896 | Loudness-correlated |
| **`wav_coh`** (cross-click phase/waveform coherence) | **0.971** | **0.836** | **0.843** | **0.883** | Strong, consistent across both systems |
| **`env_coh`** (cross-click Hilbert-envelope coherence) | **0.964** | **0.817** | **0.818** | **0.866** | Strong, consistent across both systems |
| **`acf_peak`** (envelope-ACF peak height) | **0.710** | **0.724** | **0.704** | **0.712** | Consistent moderate signal |
| **`ipi_mad_ms`** (within-coda IPI MAD; lower = wearer) | **0.265** | **0.306** | **0.428** | **0.333** | Consistent (inverted AUC `0.667`) |
| `d2m_db` (direct-to-early-multipath ratio) | 0.537 | 0.471 | 0.521 | 0.510 | No cross-date separation |
| `p0_share` (`[-0.5, +1.5]` / `[-0.5, +10.0] ms` share) | 0.618 | 0.440 | 0.469 | 0.509 | Flips sign between 2015 and 2018 |

In a post-hoc exploratory ablation dropping the two null features (`d2m_db` and `p0_share`), the 4-feature model (`M2_coh4`) raised equal-date AUC from `0.8605` to `0.8778` (`0.939` on `2015-03-02`, `0.844` on `2018-05-20`, `0.850` on `2018-05-23`), while ECE remained `0.1577`. That ablation does not alter the frozen verdict.

## Controls, nulls, and stranger rejection

- **Unclipped-only LODO refit (`n = 510`, `0` clipped samples):** `M1_rel` AUC `0.9534` / LL `0.3615`; `M2_phys6` AUC `0.8921` (`0.950`, `0.848`, `0.878`); `M3` AUC `0.9583` / LL `0.3524` (`0.988`, `0.927`, `0.960`). Stratified within-`(tag, lvl_q)` permutation null (`1,000` perms) for `M3 - M1_rel` unclipped LL gain: observed `+0.0091` bits vs null median `-0.0103`, **`p = 0.0410`**.
- **SNR-equalization control (`G4`, PASS):** Degrading unclipped wearer codas with real quiet ambient noise from the same recording (`0` synthetic fallbacks) down to each tag's median non-wearer SNR left `M2_phys6` at **`0.8709`** equal-date AUC (`0.881` on `98` degraded wearers on `2015-03-02`, `0.851` on `66` on `2018-05-20`, `0.880` on `8` on `2018-05-23`). The coherence and pulse-crispness signal is not merely an SNR artifact.
- **Disjoint `+-3.0 dB` level-matched pairs (`G3`, FAIL):** All views (`n = 53`, 3 dates): `M2_phys6 = 34/53` (`64.2%`) vs `M1_rel = 43/53` (`81.1%`). Unclipped (`n = 42`, 3 dates): `M2_phys6 = 31/42` (`73.8%`) vs `M1_rel = 33/42` (`78.6%`). Post-hoc breakdown on pairs matching within `+-3.0 dB`: `rel_level_db` alone wins `43/53` (`81.1%`; `28/37` when both clicks are unclipped in the all-pair matching), while `snr_db` alone drops below chance (`24/53 = 45.3%`; `15/37 = 40.5%` unclipped).
- **Pre-click shift (`-30 ms`) placebo:** `M2_phys6` collapses to chance on all three dates (`0.533`, `0.517`, `0.562`, mean `0.537`).
- **Time-reversed click control:** Reversing `[-10, +25] ms` flips wearer `d2m_db` from `+22.21` to `-14.66 dB` and `p0_share` from `0.779` to `0.006` (`n = 378`), confirming causal direct-before-tail measurement. `M2_phys6` still scores `0.743-0.803` on reversed snippets because cross-click coherence (`wav_coh`, `env_coh`), `acf_peak`, and `ipi_mad_ms` are invariant to reversing every click identically.
- **Same-tag stranger-whale rejection (`G6`, PASS):** Non-wearer codas with `|table_ipi - wearer_med| > 0.25 ms` (`n = 137`): `M2_phys6` false-wearer rate `24/137` (`17.5%`) at `P >= 0.5` and `8/137` (`5.8%`) at `P >= 0.8` (`M1_rel`: `15/137` at `0.5`). Strictly higher-IPI non-halved strangers (`dIPI > +0.25 ms`, `2-5 ms`, `n = 19`): `3/19` (`15.8%`) at `0.5` and `0/19` (`0.0%`) at `0.8`.
- **12-date `S07` boat-hydrophone stranger test (`n = 344`, zero wearers):** `M2_phys6` false-wearer rate **`39/344` (`11.3%`, eq-date `8.7%`) at `P >= 0.5`** and **`0/344` (`0.0%`) at `P >= 0.8`**, versus `147/344` (`42.7%`) for `M1_rel`. False alarms at `0.5` concentrate on dates with very steady-aspect boat calls (`2005-02-01`: `10/32`, `med_env = 0.938`, `med_wav = 0.812`; `2005-02-18`: `4/18`, `med_env = 0.941`, `med_wav = 0.904`). Hardware, depth, and sample rate (44.1 kHz boat towed hydrophone vs DTAG-3) differ from the training tags, so this does not substitute for same-tag stranger rejection.

## Multi-receiver diagnostics (descriptive)

- **`S04` dual-tag overlap (`sw140a_15/b_19`, `sw140a_16/b_21`, `22` matched codas):**
  - Single-credit links (`11` codas): `M2_phys6` ranked the credited tag above the other tag in **`11/11`** (`100%`).
  - Neither-credit links (`2` codas, `4` views): `M2_phys6 >= 0.5` fired on **`4/4`** (`0.812-0.927`; `env_coh = 0.981-0.996`, `wav_coh = 0.937-0.977`, `ipi_mad = 0.001-0.003 ms`, `snr = 41.2-49.1 dB`). This is the clearest counterexample: a nearby third whale holding steady aspect produces rigid cross-click coherence on both tags just like a wearer.
  - Double-credit links (`9` codas): `M2_phys6` separated `3` sharply (`a15/b19:3`: `0.907` vs `0.139`; `a16/b21:3`: `0.004` vs `0.845`; `a16/b21:7`: `0.857` vs `0.346`), leaned moderately on `4` (`0.916 vs 0.725`, `0.847 vs 0.463`, `0.516 vs 0.821`, `0.939 vs 0.700`), and tied high on `2` (`0.832 vs 0.831`, `0.893 vs 0.851`).
- **`S07` stereo `sw061b` TDOA diagnostic (post-hoc corrected script):**
  - *Bug disclosure:* the frozen primary script's diagnostic-only `stereo_tdoa_us` helper zero-padded in the **time** domain rather than the **frequency** domain before `irfft`, compressing lags by `~16x` (`-1.56` to `+1.30 us`, leaving `0` pairs above `4 us`). It is unused by `M1`, `M2`, `M3`, and `G1-G6`. The frozen script is left untouched.
  - Running the separate corrected frequency-domain `16x` GCC script ([wearer_physics_stereo_diag.py](../../experiments/wearer_physics_stereo_diag.py); selftest `12.50` vs `12.50 us`) on `169` `sw061b` clips recovered `-28.12` to `+20.31 us` (consistent with [T-914](stereo-caller-label.md)):
    - Across `56` overlapping opposite-`Focal` pairs, **`50`** had `|dTDOA| > 4 us` (two verified distinct sources). `M2_phys6` (`ch0` mono only, zero loudness) ranked wearer above other in **`47/50`** (`94.0%`; `M1_rel`: `49/50`), and **`5/5`** when received levels were within `6 dB`.
    - For near-IPI non-wearer codas (`|table_ipi - wearer_med| <= 0.10 ms`) vs the local `+-60 s` wearer TDOA median (`<= 3 us`), **only `1/6`** on-track codas (matching [T-1232](wrong-labels.md)'s `n = 6` count) scored `M2_phys6 >= 0.5` (`med_M2 = 0.253`, `med_rel = -16.1 dB`), versus **`9/37`** off-track codas (`med_M2 = 0.210`, `med_rel = -18.3 dB`).

## Frozen gates and verdict

| Gate | Requirement | Observed | Result |
| --- | --- | --- | --- |
| `G1` | `M2` eq-date AUC `>= 0.75`, min `>= 0.65`, BA `>= 0.65` | `0.8605`, min `0.8376`, BA `0.8088` | **PASS** |
| `G2` | `M3 > M1_rel` (`>= 2/3` dates `>= 0.05` bits or `0.02` AUC, all & uncl. improved, perm `p <= 0.05`) | `1/3` dates, all `dLL = +0.0102`, uncl `dLL = +0.0091`, `dAUC = +0.0049`, `p = 0.0410` | **FAIL** |
| `G3` | `+-3 dB` level-matched `M2 > 60%` and `> M1_rel` (`>= 20` pairs, `>= 2` dates) | `34/53` (`64.2%`) vs `43/53` (`81.1%`), 3 dates | **FAIL** |
| `G4` | SNR-equalized `M2` eq-date AUC `>= 0.65` | `0.8709` (`0.881`, `0.851`, `0.880`) | **PASS** |
| `G5` | `M2` ECE `<= 0.12` OR abstaining BA `>= 0.85` at `<= 0.40` abstention | ECE `0.1364`, BA `0.8683` at `0.423` abstention | **FAIL** |
| `G6` | Same-tag far-IPI stranger FP `<= 0.25` (`P >= 0.5`) and `<= 0.10` (`P >= 0.8`) | `24/137` (`17.5%`), `8/137` (`5.8%`) | **PASS** |

**Frozen verdict: `INCONCLUSIVE`.**

## Independent verification

[wearer_physics_check.py](../../experiments/wearer_physics_check.py) shares zero code with `wearer_physics.py`: pure-NumPy Newton-Raphson L2 logistic regression (no `L-BFGS`), exact pairwise Mann-Whitney U AUC, independent ECE/log-loss/pairing, and an FFT-domain bandpass / analytic-signal Hilbert extractor verified on `12` streamed `S07` WAVs.

- Newton-Raphson vs stored `L-BFGS` OOF probabilities: max `|diff| = 8.45e-05` (`0.860543` AUC, `0.808769` BA, `0.699362` LL, `0.136440` ECE, `34/53` vs `43/53`, SNR-eq `0.870886`).
- Raw `S07` 12-clip FFT-bandpass vs Butterworth SOS re-extraction: median `|d_env_coh| = 0.0003`, `|d_d2m_db| = 0.032 dB`, `|d_p0_share| = 0.0002`, `|d_snr_db| = 0.068 dB`.
- Offline replay ([wearer_physics_replay_table.py](../../experiments/wearer_physics_replay_table.py)): runs in `3.56 s`, validates all `642` SHA-256 entries, reproduces OOF probabilities to `4.45e-06`, and matches every table value.

## Limits and next decisive test

1. **Ground-truth circularity:** `S04` and `S07` `Focal` labels still strongly track loudness (`rel_level_db` hits `0.970` AUC and `43/53` even within `+-3 dB`). Without non-loudness ground truth, no classifier evaluated against `Focal` can rule out loudness-label bias.
2. **Steady-aspect close companion confound:** Both `S04` neither-credit codas (`4/4` `M2 >= 0.5`) and two 2005 boat dates (`2005-02-01`, `2005-02-18`) show that cross-click waveform coherence can remain high (`> 0.90`) for a close non-wearer swimming steadily. We do **not** claim to have proven body-conducted bone/tissue propagation from these observations alone.
3. **Only 3 tag dates** (`2` systems) and heavy wearer clipping on `sw140a` / `sw143a` (`63` unclipped rows, `13` unclipped wearers on `2018-05-23`).
4. **Next decisive test:** Collect or release **unclipped, synchronized multi-tag or tag+array audio** with `>= 10 m` wearer separation (so arrival order separates wearers independently of loudness) and **high-rate (`>= 200 Hz`) raw DTAG accelerometer streams** synchronized with audio. Freeze `M2_coh4` (`wav_coh`, `env_coh`, `acf_peak`, `ipi_mad_log`) with Platt/temperature calibration fitted strictly inside training dates, and drop `d2m_db` and `p0_share`.
