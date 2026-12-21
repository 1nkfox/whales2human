# A neighbor's foraging transition did not reliably predict a 3D trajectory bend in deep-foraging sperm whales

Stage 4 (`LISTENER`) · @rskvazh · PR pending (local stealth) · 2026-12-21 · pre-registered holdout · [frozen plan](../../experiments/adeon-listener-plan.md) · [scorer](../../experiments/adeon_listener.py) · [checker](../../experiments/adeon_listener_check.py) · [checksums](../../experiments/adeon-listener.sha256)

**Not supported (`FAIL`).** Across **26 pre-registered untouched calendar dates** (`13 BLE + 13 SAV`, 3.89 hours of 4-channel 16 kHz / 24-bit bottom-lander audio from [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)), **17 dates** (`9 BLE`, `8 SAV`) yielded **397 non-overlapping Stage 4 `(A -> B)` foraging-transition opportunities** passing all hardware, multipath, species, and spatial-separation (`≥ 15°`) gates. The frozen date-equal shift-adjusted primary statistic was **−0.4757 deg/min** (observed residual `−0.4497` vs circular-shift null `−0.0052 deg/min`), missing both two-sided significance gates (**`p_shift = 0.0550`**, **`p_date = 0.0992`**) and the pre-cue symmetry difference gate (**`p_pre_diff = 0.1702`**).

More importantly, the apparent negative headline average was **not a consistent physical response across whales or sites**:
- **Opposite signs across the two deep stations:** `BLE` (`9` dates, `287` events = 72% of all scored events) averaged **`+0.1927 deg/min`** (`7/9` dates positive), whereas `SAV` (`8` dates, `110` events) averaged **`−1.2276 deg/min`** (`7/8` dates negative).
- **Single-date leverage breach (`35.9% > 35%`):** `2019-05-01 SAV` (`n = 2` events, `< 24 h` after `2019-04-30`) contributed `−2.9031 deg/min` (`35.9%` of the net sum). Dropping that single adjacent date reduced `Δ_hat` to **`−0.3239 deg/min`** (below the `0.35 deg/min` physical effect threshold).
- **Post hoc (no vote) sparse-date audit:** Just **4 events (`1.0%` of the 397 scored events)** on three ultra-sparse `SAV` dates (`2019-05-01 n=2`, `2020-05-16 n=1`, `2020-09-28 n=1`) accounted for **93.6%** (`−7.5689 / −8.0861`) of the equal-date sum. Across the remaining **14 dates (`393 / 397 = 99.0%` of events)** with `n ≥ 5`, the equal-date mean was **`−0.0369 deg/min`** (effectively zero), and the event-weighted mean across all 397 events was **`−0.0788 deg/min`**.

No discovery changed.

## Hardware calibration, species vetoes and audio shift placebos

All four operational `ADEON3` and `ADEON4` bottom landers passed deterministic per-deployment 6-DOF orthogonal-triad calibration automatically from pooled high-SNR holdout clicks (`Ch3` corner origin, `Ch1` `+Z` top mast, `L_eff ≈ 48–49 cm`, all arm angles `86.5°–92.5°`, `CV = 1.66%–4.03%`), confirming the operational ~50 cm right-angle triad geometry across both cruises:

| Deployment | Site | Depth (m) | `c` (m/s) | Calib Clicks | Corner | `L_eff` (cm) | `CV` (%) | Arm Legs `Z/X/Y` (cm) | Arm Angles `ZX/ZY/XY` (°) | `τ_13` `p05 / p50 / p95` (ms) | Pass |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| `ADEON3` `amar384` | `BLE` | 868 | 1494.2 | 43,676 | `Ch3` (2) | 49.14 | 2.17 | `48.5 / 49.2 / 49.3` | `92.5 / 88.8 / 90.2` | `−0.005 / +0.087 / +0.274` | Yes |
| `ADEON4` `amar705` | `BLE` | 900 | 1494.2 | 34,995 | `Ch3` (2) | 49.20 | 2.16 | `50.1 / 49.1 / 49.3` | `89.0 / 87.6 / 91.0` | `+0.001 / +0.072 / +0.272` | Yes |
| `ADEON3` `amar509` | `SAV` | 790 | 1488.1 | 19,547 | `Ch3` (2) | 49.24 | 1.66 | `50.0 / 49.0 / 49.0` | `88.9 / 88.6 / 88.7` | `+0.054 / +0.180 / +0.326` | Yes |
| `ADEON4` `amar679` | `SAV` | 814 | 1488.1 | 16,289 | `Ch3` (2) | 47.79 | 4.03 | `52.7 / 48.4 / 48.3` | `86.5 / 89.5 / 92.5` | `+0.008 / +0.073 / +0.206` | Yes |

- **Dual audio shift placebos (same frozen detector, 3D gate, tracker, species filter, and scorer):**
  - Observed 3D-physical clicks across 26 files: **`141,111`** (`90` confirmed `SW` tracks, `397` Stage 4 events).
  - `+1.037 s` single-channel shift (`Ch4`): **`395`** clicks (**`99.72%` collapse**), **`0`** confirmed `SW` tracks, **`0`** scored events.
  - Multi-channel staggered shift (`+1.037 / +2.173 / +3.419 s`): **`0`** clicks (**`100.00%` collapse**), **`0`** confirmed `SW` tracks, **`0`** scored events.
- **Deterministic full-band (`50 Hz–7.8 kHz`) species filter (zero manual overrides):** Retained **`90`** `SW` tracks and automatically vetoed **`7`** `HF_DELPH`, **`3`** `MINKE`, and **`4`** `WEAK` tracks. Notably, even though every holdout hour passed the spreadsheet `Minke == 0` screen, the acoustic filter caught an unflagged **13,637-click minke pulse chorus** on `2019-02-21 BLE` (`SW=0`) and blocked single-whale + distractor pairings (`['SW', 'MINKE']` or `['SW', 'HF_DELPH']`) on `2019-06-07 SAV`, `2019-06-16 SAV`, and `2020-06-22 SAV`.

## Every holdout date and candidate accounted for

Across all 26 frozen holdout dates (`734.86 MB`, 3.89 hours), `1,791` candidate `(A -> B)` pair opportunities were evaluated: **`397` retained** and **`1,394` excluded** (`646` `sparse_pre`, `444` `refractory_B`, `151` `edge`, `43` `sparse_post`, `41` `sep<15deg`, `36` `span_pre`, `33` `span_post`). All 9 unscored dates were kept without replacement:

| Date (UTC) | Site | Dep | FLAC | Coherent Clicks | Scored `n` | `R_obs` | `R_shift` | `Δ_d` (deg/min) | `a_twd` (`ρ=1`) | Status / Unscored Reason |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `2018-11-29` | `BLE` | `ADEON3` | `AMAR384.20181129T070618Z.flac` | 3,249 | 10 | −0.3628 | −0.2762 | −0.0866 | −0.1589 | Scored |
| `2018-12-18` | `BLE` | `ADEON3` | `AMAR384.20181218T210618Z.flac` | 12,968 | 63 | −0.2298 | −0.0513 | −0.1784 | −0.1745 | Scored |
| `2019-01-30` | `BLE` | `ADEON3` | `AMAR384.20190130T230618Z.flac` | 1,508 | 0 | — | — | — | — | 2 `SW` tracks, no eligible 30 s overlap |
| `2019-02-21` | `BLE` | `ADEON3` | `AMAR384.20190221T010618Z.flac` | 13,640 | 0 | — | — | — | — | 1 cluster vetoed as `MINKE` (`SW=0`) |
| `2019-08-26` | `BLE` | `ADEON3` | `AMAR384.20190826T050618Z.flac` | 12,622 | 52 | −0.0931 | −0.1864 | +0.0933 | −0.0164 | Scored |
| `2019-10-15` | `BLE` | `ADEON3` | `AMAR384.20191015T230618Z.flac` | 12,028 | 8 | +0.5340 | +0.1953 | +0.3387 | +1.2468 | Scored |
| `2019-10-30` | `BLE` | `ADEON4` | `AMAR705.20191030T095956Z.flac` | 8,741 | 43 | −0.5482 | −0.6256 | +0.0774 | +0.3250 | Scored |
| `2019-11-05` | `BLE` | `ADEON4` | `AMAR705.20191105T175958Z.flac` | 7,112 | 23 | −0.0371 | −0.1019 | +0.0648 | −0.8957 | Scored |
| `2020-04-14` | `BLE` | `ADEON4` | `AMAR705.20200414T085958Z.flac` | 4,500 | 25 | +1.5997 | +0.6404 | +0.9593 | +0.5712 | Scored |
| `2020-06-08` | `BLE` | `ADEON4` | `AMAR705.20200608T215958Z.flac` | 12,955 | 36 | +0.5994 | +0.2655 | +0.3339 | +0.3739 | Scored |
| `2020-06-15` | `BLE` | `ADEON4` | `AMAR705.20200615T175956Z.flac` | 7,562 | 27 | −0.6824 | −0.8147 | +0.1323 | −0.0728 | Scored |
| `2020-08-16` | `BLE` | `ADEON4` | `AMAR705.20200816T165956Z.flac` | 295 | 0 | — | — | — | — | Single `SW` track only (`SW=1`) |
| `2020-10-24` | `BLE` | `ADEON4` | `AMAR705.20201024T085956Z.flac` | 51 | 0 | — | — | — | — | 1 cluster vetoed as `WEAK` (`SW=0`) |
| `2019-04-17` | `SAV` | `ADEON3` | `AMAR509.20190417T160141Z.flac` | 10,557 | 40 | +0.1189 | +1.4028 | −1.2838 | −0.0939 | Scored |
| `2019-04-30` | `SAV` | `ADEON3` | `AMAR509.20190430T130141Z.flac` | 6,706 | 16 | +0.3239 | +0.3531 | −0.0292 | −1.5999 | Scored |
| `2019-05-01` | `SAV` | `ADEON3` | `AMAR509.20190501T030141Z.flac` | 1,881 | 2 | −3.4706 | −0.5675 | −2.9031 | −2.8331 | Scored (max leverage `35.9%`; `<24 h` after `04-30`) |
| `2019-06-07` | `SAV` | `ADEON3` | `AMAR509.20190607T180141Z.flac` | 1,215 | 0 | — | — | — | — | `SW=1` + 1 vetoed `HF_DELPH` |
| `2019-06-16` | `SAV` | `ADEON3` | `AMAR509.20190616T080141Z.flac` | 2,575 | 0 | — | — | — | — | `SW=1` + 1 vetoed `MINKE` |
| `2020-01-12` | `SAV` | `ADEON4` | `AMAR679.20200112T205359Z.flac` | 0 | 0 | — | — | — | — | No coherent 4-ch clicks in first 9-min slot |
| `2020-04-02` | `SAV` | `ADEON4` | `AMAR679.20200402T055401Z.flac` | 2,399 | 25 | −0.3457 | −0.4306 | +0.0849 | −0.0960 | Scored |
| `2020-04-12` | `SAV` | `ADEON4` | `AMAR679.20200412T025401Z.flac` | 2,897 | 17 | −0.6791 | −0.3699 | −0.3092 | −0.0591 | Scored |
| `2020-05-03` | `SAV` | `ADEON4` | `AMAR679.20200503T075401Z.flac` | 9,088 | 8 | +0.0550 | +0.7696 | −0.7146 | −0.7662 | Scored |
| `2020-05-16` | `SAV` | `ADEON4` | `AMAR679.20200516T005359Z.flac` | 639 | 1 | −1.4278 | +0.9532 | −2.3810 | −8.5808 | Scored (`n=1` outlier) |
| `2020-06-22` | `SAV` | `ADEON4` | `AMAR679.20200622T195401Z.flac` | 258 | 0 | — | — | — | — | `SW=1` + 1 vetoed `HF_DELPH` |
| `2020-09-28` | `SAV` | `ADEON4` | `AMAR679.20200928T215401Z.flac` | 5,993 | 1 | −2.9992 | −0.7144 | −2.2848 | −2.0369 | Scored (`n=1` outlier) |
| `2020-11-02` | `SAV` | `ADEON4` | `AMAR679.20201102T105359Z.flac` | 3 | 0 | — | — | — | — | No tracks in first 9-min slot |
| **Equal-date mean (17 scored)** | | | | **141,111 (3D)** | **397** | **−0.4497** | **−0.0052** | **−0.4757** | **−0.8745** | **Frozen Verdict: `FAIL`** |

## Controls, sensitivities, subgroups and post-hoc checks

| Check | Result | Gate / Interpretation |
| --- | --- | --- |
| **Primary shift-adjusted `Δ_hat`** | `−0.4757 deg/min` (`9/17` dates negative) | `p_shift = 0.0550`, `p_date = 0.0992` → **misses `≤ 0.05`** |
| **Pre-cue symmetry (`[−30, 0]` vs `[0, +30]`)** | `Δ_pre = −0.0345`, `Δ_diff = −0.4412` | `p_pre_diff = 0.1702` → **misses `≤ 0.05`** |
| **Zero-shrinkage acceleration (`a_twd`, `ρ=1`)** | `−0.8745 deg/min` (`p_shift = 0.0090`) | Heavily pulled by `2020-05-16 SAV` (`n=1`, `−8.5808 deg/min`) |
| **LODO out-of-sample skill (`M0` vs `M1`)** | `MSE 9.9131 → 9.8521` (`+0.0611`), `MAE +0.0302` | LODO `Δ` range `[−0.5653, −0.3239]`, **max leverage `35.9% > 35%`** |
| **Propagation guard band (`[t0+3, t0+33] s`)** | `−0.3853 deg/min` | Reduced magnitude; still dominated by same sparse `SAV` dates |
| **Drop `<24 h` adjacent date (`2019-05-01`)** | `−0.3239 deg/min` | Drops below `0.35 deg/min` physical floor |
| **Site split (`BLE` vs `SAV`)** | `BLE`: **`+0.1927`** (`9` d, `287` ev); `SAV`: **`−1.2276`** (`8` d, `110` ev) | **Opposite signs across sites** (fails site-consistency gate) |
| **Deployment split (`ADEON3` vs `ADEON4`)** | `ADEON3`: `−0.5785` (`7` d, `191` ev); `ADEON4`: `−0.4037` (`10` d, `206` ev) | Both negative only because `SAV` outliers sit in both cruises |
| **Cue subtype (`A_ACCEL` vs `A_PAUSE`)** | `A_ACCEL`: `−0.4384` (`16` d, `230` ev); `A_PAUSE`: `−0.2775` (`16` d, `167` ev) | Same negative sign driven by same 3 sparse `SAV` dates |
| **Secondary: Lloyd's mirror `(r, z)` subset** | `185` events (`46.6%`), `Δ(dz/dt) = −3.58 m/min`, `t_prop` med `+0.955 s` (min `+0.013 s`) | Confirms 100% triangle-inequality causality (`t_prop > 0`) |
| **Secondary: maneuver `turn_mag` & `ΔICI_B`** | `turn_mag` `+0.0649 deg/min`; `ΔICI_B = −0.0046 s` | Negligible unsigned turn excess or pace change |
| **Post hoc (no vote): `n ≥ 5` dates only** | `14` dates, `393/397` events: **`−0.0369 deg/min`** (`BLE +0.1927`, `SAV −0.4504`) | Removing 3 `n=1–2` `SAV` dates (`4` events) erases `93.6%` of sum |
| **Post hoc (no vote): event-weighted mean** | All `397` events: **`−0.0788 deg/min`** | Consistent with null (`≈ 0`) |

### Representative cases and counterexamples

- **`2019-05-01 SAV` (`n = 2`, `Δ = −2.9031 deg/min`) & `2020-05-16 SAV` (`n = 1`, `Δ = −2.3810`, `a_twd = −8.5808`):** Single noisy turning intervals on sparse tracks received the same 1/17 date weight as `2018-12-18 BLE` (`n = 63`, `Δ = −0.1784`) or `2019-08-26 BLE` (`n = 52`, `Δ = +0.0933`), creating an artificial negative date mean.
- **`2019-04-17 SAV` (`n = 40`, `R_obs = +0.1189`, `R_shift = +1.4028`, `Δ = −1.2838`):** Observed post-cue convergence was nearly flat (`+0.12 deg/min`), while the within-bout circular-shift mean drifted to `+1.40 deg/min`, showing how one curved bout can generate a large shift-centered negative residual even when observed bends are near zero.
- **`2020-04-14 BLE` (`n = 25`, `Δ = +0.9593`) vs `2018-12-18 BLE` (`n = 63`, `Δ = −0.1784`):** High-density `BLE` encounters varied around zero (`7/9` slightly positive, overall `BLE = +0.1927 deg/min`, matching the spent dev `BLE` mean of `+0.1900 deg/min`).

## Independent verification

An independent blind second implementation ([adeon_listener_check.py](../../experiments/adeon_listener_check.py)) was written from scratch purely from the frozen plan ([adeon-listener-plan.md](../../experiments/adeon-listener-plan.md)) without inspecting `experiments/adeon_listener.py`, using genuinely separate code paths: direct `flac -dc` 24-bit WAV-stream decoding (verified bit-exact `max_abs_diff = 0.0` against `soundfile`), SOS Butterworth `sosfiltfilt`, `med + 1.4826 × MAD` blockwise Hilbert noise floors, regularized band-limited GCC-PHAT (`S / (|S| + 0.05 max|S|)`), zero-mean Hanning-tapered `EnvR`, strict 4-triangle `max` cyclic closure, angular-bin-weighted Huber-IRLS 6-DOF ellipsoid calibration, causal last-5-click bearing tracking, outer `-6 dB` click-packet `FWHM` (`±4 ms`), and independent circular-shift / whole-date sign-flip / LODO inference. It was run once on the exact same 26 holdout FLACs (verifying all `37/37` entries in [adeon-listener.sha256](../../experiments/adeon-listener.sha256)) and never tuned afterward to match the primary scorer.

### Primary vs blind independent checker comparison

| Metric | Primary (`adeon_listener.py`) | Blind Checker (`adeon_listener_check.py`) | Agreement / Discrepancy |
| --- | ---: | ---: | --- |
| **Decoder & SHA-256** | `soundfile` (`float32`), `37/37` verified | `flac -dc` 24-bit pipe, `37/37` verified | Bit-exact (`max_abs_diff = 0.0`) |
| **Calib `amar384` (`BLE` `ADEON3`)** | `L_eff = 49.14 cm`, `CV 2.17%`, `p95 +0.274 ms` (PASS) | `L_eff = 49.02 cm`, `CV 0.47%`, `p95 +0.273 ms` (PASS) | Match (`−0.12 cm`, `Ch3` corner) |
| **Calib `amar705` (`BLE` `ADEON4`)** | `L_eff = 49.20 cm`, `CV 2.16%`, `p95 +0.272 ms` (PASS) | `L_eff = 49.41 cm`, `CV 1.05%`, `p95 +0.265 ms` (PASS) | Match (`+0.21 cm`, `Ch3` corner) |
| **Calib `amar509` (`SAV` `ADEON3`)** | `L_eff = 49.24 cm`, `CV 1.66%`, `p95 +0.326 ms` (PASS) | `L_eff = 49.37 cm`, `CV 1.31%`, `p95 +0.326 ms` (PASS) | Match (`+0.13 cm`, `Ch3` corner) |
| **Calib `amar679` (`SAV` `ADEON4`)** | `L_eff = 47.79 cm`, `CV 4.03%`, `p95 +0.206 ms` (PASS) | `L_eff = 50.32 cm`, `CV 5.82%`, `p95 +0.208 ms` (PASS) | Both PASS (`+2.53 cm`, `Ch3` corner) |
| **3D physical clicks (26 files)** | `141,111` | `111,719` | Checker `−20.8%` (stricter floor/closure) |
| **Placebo `+1.037 s` (`Ch4`)** | `395` (`99.72%` collapse), `0` SW, `0` ev | `165` (`99.85%` collapse), `0` SW, `0` ev | Both PASS (`≥ 99%`, `0` SW/ev) |
| **Placebo multi-stagger (`Ch2–4`)** | `0` (`100.00%` collapse), `0` SW, `0` ev | `0` (`100.00%` collapse), `0` SW, `0` ev | Exact match (`100%`, `0` SW/ev) |
| **Species clusters (`SW` / vetoed)** | `90 SW`, `7 HF_DELPH`, `3 MINKE`, `4 WEAK` (`104`) | `96 SW`, `9 HF_DELPH`, `2 MINKE`, `0 WEAK` (`107`) | Both block `2019-02-21` minke & all 9 primary-unscored dates |
| **Scored dates (`BLE` / `SAV`)** | `17` (`9 BLE`, `8 SAV`) | `14` (`8 BLE`, `6 SAV`) | `14/17` shared (`0` checker-only); both PASS coverage |
| **Non-overlapping events (excluded)** | `397` (`1,394` excluded) | `190` (`1,106` excluded) | Checker `−52.1%` (see causes below); both `≥ 100` |
| **Primary `Δ_hat` (deg/min)** | **`−0.4757`** (`obs −0.4497`, `shift −0.0052`) | **`+0.2181`** (`obs +0.3649`, `shift +0.1576`) | Opposite-signed small null residuals |
| **`p_shift` / `p_date` (two-sided)** | `0.0550` / `0.0992` | `0.5500` / `0.4386` | Both miss `≤ 0.05` (null) |
| **Pre-cue symmetry (`Δ_pre` / `p_pre_diff`)** | `−0.0345` / `0.1702` (`Δ_diff −0.4412`) | `−0.1196` / `0.4711` (`Δ_diff +0.2785`) | Both miss `p_pre_diff ≤ 0.05` |
| **Zero-shrinkage `a_twd` (`ρ = 1`)** | `−0.8745` (`p_shift = 0.0090`) | `+0.5551` (`p_shift = 0.1780`) | Opposite signs; checker null |
| **LODO `MSE` saving (`M0 − M1`)** | `+0.0611` (`9.9131 → 9.8521`), range `[−0.565, −0.324]` | `−0.0378` (`12.8145 → 12.8522`), range `[+0.090, +0.354]` | Checker loses to `M0` out-of-sample |
| **Max single-date leverage (`≤ 35%`)** | `35.9%` (`2019-05-01 SAV`, `n = 2`) | `61.9%` (`2020-09-28 SAV`, `n = 6`) | Both breach `35%` leverage cap |
| **Site split (`BLE` vs `SAV`)** | `BLE +0.1927` (`9` d) vs `SAV −1.2276` (`8` d) | `BLE +0.0728` (`8` d) vs `SAV +0.4119` (`6` d) | `SAV` flips sign (`−1.23 → +0.41`) |
| **Cue split (`A_ACCEL` / `A_PAUSE`)** | `−0.4384` (`230` ev) / `−0.2775` (`167` ev) | `+0.0443` (`148` ev, `p=0.990`) / `+0.1075` (`88` ev, `p=0.826`) | Both subtypes null in checker |
| **Guard band (`+3 s`) / drop `2019-05-01`** | `−0.3853` / `−0.3239` | `+0.3666` (`p=0.325`) / `+0.1343` (`p=0.701`) | Both null |
| **Lloyd's mirror `(r, z)` subset** | `185` ev, `Δ(dz/dt) = −3.58 m/min` | `77` ev (`8` d), mean `−10.76` (med `−7.99`) m/min | Secondary diagnostic only |
| **Post hoc: `n ≥ 5` dates / event-weighted** | `−0.0369` (`14` d, `393` ev) / `−0.0788` | `+0.0303` (`9` d, `170` ev) / `+0.0349` | **Both converge to `≈ 0` (`±0.03 deg/min`)** |
| **Final frozen verdict** | **`FAIL`** | **`FAIL`** (6/7 gates fail: G1–G6) | **Exact verdict agreement** |

**Why counts and sparse-date signs differ (documented openly, zero tuning):**
1. **Stricter 4-ch coherence & click yield (`111,719` vs `141,111`, `−20.8%`):** The checker's `med + 1.4826 × MAD` Hilbert floor, zero-mean Hanning-tapered `EnvR`, regularized GCC-PHAT (`+0.05 max|S|`), and strict 4-triangle `max` closure reject marginal low-SNR arrivals, producing an even cleaner single-channel placebo collapse (`99.85%` vs `99.72%`) while shortening sparse tracks.
2. **Track fragmentation across `> 10 s` pauses (`190` vs `397` events; `14` vs `17` dates):** Under the frozen `max_dt = 10.0 s` causal tracker and single lowest-elevation member selection per cluster, slightly fewer clicks split marginal tracks more often, dropping three primary-only dates (`2018-11-29 BLE`, `2020-04-12 SAV`, `2020-05-16 SAV`) below the `≥ 10` clicks / `≥ 19.5 s` half-window threshold while introducing `0` checker-only dates.
3. **Stronger confirmation of the null verdict:** The primary's marginal `−0.4757 deg/min` dip (`p_shift = 0.0550`) depended on sparse `SAV` dates (`2019-05-01` `n=2`, `2020-05-16` `n=1`, `2020-09-28` `n=1`); in the blind checker, `2019-05-01` (`n=4`) and `2020-09-28` (`n=6`) flipped sign to `+0.6593` and `+1.8905 deg/min`, and `2020-05-16` had `0` eligible events. On dense dates (`n ≥ 5`) and event-weighted averages, **both** independent implementations sit within `±0.08 deg/min` of zero (`−0.0369 / −0.0788` primary vs `+0.0303 / +0.0349` checker), independently confirming **`FAIL`**.

## Limitations and what to preserve

1. **Equal-date weighting without a minimum-events-per-date floor is vulnerable to `n = 1–2` outlier dates.** Future array-based Stage 4 pre-registrations should require `n ≥ 5` (or `n ≥ 10`) events per scored date or use inverse-variance / hierarchical date weighting.
2. **Duty cycle (`9 min` cuts) and range scale (`1–4 km`):** Deep-foraging sperm whales separated by `1–4 km` may not execute sharp 30 s bearing bends to every neighbor click acceleration or pause; any subtler response (`< 0.35 deg/min`) or slower multi-minute foraging-patch convergence falls outside 9-minute duty-cycled cuts.
3. **Reusable methodology proven here:** Per-deployment 6-DOF orthogonal-triad calibration (`Ch3` corner, `Ch1 +Z`, `L_eff ≈ 49 cm`), Wenz-slope-immune uniform-track full-band species vetoes (catching unflagged minke and HF-delphinid bursts), non-chaining multipath collapse, and single-lander Lloyd's mirror `t_emit` causality (`185` holdout events with `t_prop > 0`) all transferred cleanly across four independent multi-year deployments (`121 / 152` validated ADEON sperm-whale dates remain untouched for future work).
