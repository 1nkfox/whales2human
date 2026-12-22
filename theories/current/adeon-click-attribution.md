# Single-hydrophone click amplitude and spectral shape substantially outperform ICI rhythm on loudness-free 3D-DOA sperm whale ground truth, yet leave a ~22% error floor

[T-PENDING](https://github.com/DenisSergeevitch/whales2human/pull/PR-PENDING) · Stage 1 (`HEAR`) · @rskvazh · 2026-12-22 · frozen pre-registered evaluation on reused `#1060` ADEON recordings · [frozen plan](../../experiments/adeon-attribution-plan.md) · [scorer](../../experiments/adeon_attribution.py) · [checker](../../experiments/adeon_attribution_check.py) · [checksums](../../experiments/adeon-listener.sha256) · [replay](../../experiments/README.md#adeon-single-hydrophone-click-attribution)

**Primary pre-registered hypothesis supported (`PASS`, `16 / 16` independent evaluation dates positive, exact two-sided sign-flip `p_date = 0.00003`).** Using the unmodified loudness-free, ICI-free 4-channel 3D direction-of-arrival (DOA) direct-path sperm whale (`SW`) tracks from merged [#1060](https://github.com/DenisSergeevitch/whales2human/pull/1060) ([adeon_listener.py](../../experiments/adeon_listener.py), `dbfd89e8`) as orthogonal spatial ground truth across **26 pinned ADEON deep-lander calendar dates** (`13 BLE + 13 SAV`, `734.86 MB`, `0` new audio downloaded, `0` untouched dates opened; [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), [SADEONP](../../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata)), all **`16` multi-whale overlap dates (`9 BLE`, `7 SAV`; `490,590` eligible ordered click pairs: `189,692` same-whale / `300,898` different-whale)** show:

1. **Adding mono `Ch1` click amplitude (`M_ICI_AMP`) cuts LODO balanced attribution error by `16.45` percentage points vs causal mono-`Ch1` rhythm alone (`M_ICI`):**
   - `M_ICI`: equal-date mean **`BER = 0.4395`** (`95%` Student-t CI `[0.4183, 0.4607]`, `AUC = 0.5951`).
   - `M_ICI_AMP`: **`BER = 0.2750`** (`95%` t-CI `[0.2338, 0.3162]`, `AUC = 0.8003`).
   - **Primary focal contrast `ΔBER_AMP = BER(M_ICI) − BER(M_ICI_AMP)`:** **`+0.1645`** (`SD = 0.0758`, `SE = 0.0190`, `95%` t-CI **`[+0.1241, +0.2049]`**, exact `2^16` whole-date sign-flip **`p_date = 0.00003`**, LODO deletion range `[+0.1538, +0.1740]`, max single-date leverage **`12.3%`**, `K = 999` label-shuffle null `BER = 0.5000 / 0.5000`, `p_perm = 0.0010`).
2. **Loudness is powerful on average yet breaks on equal-loudness overlaps, whereas strictly gain-invariant `Ch1` spectral shape (`M_SPEC`) adds another `+5.65` pp reduction (`16/16` dates positive) and survives equal loudness:**
   - `M_SPEC` alone (strictly invariant to scalar waveform gain): **`BER = 0.2662`** (`95%` t-CI `[0.2343, 0.2981]`, `AUC = 0.8209`).
   - `M_ALL` (`ICI + AMP + SPEC + IPI`): **`BER = 0.2186`** (`95%` t-CI **`[0.1845, 0.2527]`**, `AUC = 0.8618`).
   - **Secondary contrast `ΔBER_SPEC = BER(M_ICI_AMP) − BER(M_ALL)`:** **`+0.0565`** (`95%` t-CI **`[+0.0296, +0.0833]`**, exact `p_date = 0.00003`, `16/16` positive, max leverage `20.3%`).
   - On **amplitude-matched pairs (`|Δpk_dB| <= 2.0 dB`, `15` d)**, `M_ICI_AMP` degrades to **`BER = 0.4666`** (worse than `M_ICI = 0.4196`, `ΔBER_AMP = −0.0470`), whereas `M_SPEC` remains strong at **`BER = 0.2267`** (`AUC(spec_bp_l2) = 0.8509`). On **same-elevation pairs (`|Δel| < 2.0°`, `|Δaz| >= 20°`, `13` d)**, `M_SPEC` retains **`BER = 0.2830`** (`AUC(spec_bp_l2) = 0.7916`), ruling out flat-seabed elevation comb filtering as the sole spectral mechanism.
3. **`16 kHz` IPI (`M_IPI_16K`) stays near chance (`BER = 0.4647`, `AUC = 0.5722`), and even combining all mono-`Ch1` cues (`M_ALL`) leaves a hard `21.9%` (`[18.5%, 25.3%]`) pairwise balanced error floor — and `39%–46%` causal streaming switch rates:**
   - Across `16` multi-whale dates, the four deterministic causal streaming mono trackers achieve `< 52%` 1-to-1 Hungarian accuracy (`ICI = 0.2145`, `AMP = 0.5158`, `ICI_AMP = 0.4431`, `ICI_AMP_SPEC = 0.4405`), `ARI = 0.0376–0.2179`, and **`39.2%–46.4%` within-track switch rates**.
   - Across **`8` disjoint zero-circularity cross-date same-deployment synthetic mixtures** (`25,847` exact-ground-truth pairs across all four physical recorders), `natural_snr` reproduces the real-overlap amplitude gain (**`ΔBER_AMP = +0.2324`**, `8/8` positive; `M_ALL = 0.1733`), while `equalized_snr` collapses `M_AMP` (`0.1792 → 0.4011`) and `AMP` streaming `ARI` (`+0.4727 → −0.0082`) yet preserves gain-invariant `M_SPEC` (`0.2774`, **`ΔBER_SPEC = +0.1000`**, `8/8` positive).

No discovery changed. `README.md` and `assets/progress.json` are unchanged (Stage 1 `HEAR` remains at level 3).

## Provenance, split discipline, and `#1127` orthogonal invariance

- **Reuse & anti-leakage provenance:** All `33` deep-station FLACs (`7` dev FLACs across `3` spent dates + `26` evaluation FLACs across `26` dates) are reused unmodified from merged [#1060](https://github.com/DenisSergeevitch/whales2human/pull/1060) (`experiments/adeon-listener.sha256`, `26/26` evaluation FLACs verified internally before decoding). Because `#1060` previously ran 4-channel 3D-DOA tracking on these `26` dates for a separate Stage 4 behavioral-bend question, the approximate multi-whale date count (`~16`) was already public. **Zero single-hydrophone attribution features, classifiers, streaming trackers, or attribution errors were computed or inspected on any of the `26` evaluation dates before freezing Commit #1 (`6d90218c`, plan) and Commit #2 (`88f4abf4`, scorer).**
- **Per-deployment 6-DOF calibration:** All four operational deployments passed unmodified `#1060` 6-DOF orthogonal-triad calibration identically (`amar384`: `43,676` clicks, `L_eff = 49.14 cm`, `CV = 2.17%`, `leg_CV = 0.70%`; `amar705`: `34,995`, `49.20 cm`, `2.16%`, `0.92%`; `amar509`: `19,547`, `49.24 cm`, `1.66%`, `1.01%`; `amar679`: `16,289`, `47.79 cm`, `4.03%`, `4.05%`; all `best_corner = Ch3`, `passed = True`).
- **Response to [#1127](https://github.com/DenisSergeevitch/whales2human/pull/1127) (`theories/failed/coda-1127.md`):** Unlike a symmetric regular tetrahedron where all 6 channel swaps tie under centered TDOA norms, ADEON's right-angle orthogonal triad breaks vertex symmetry (`Ch3` uniquely minimizes corner dispersion `CV = 1.66%–4.03%`, and `tau_13` upper-hemisphere asymmetry locks `Ch1` as the upward `+Z` mast). Under any full 3D orthogonal transformation $Q \in O(3)$ (rotations, reflections, unknown lander tilt, or signed axis permutations), pairwise 3D separations $\arccos(u_i \cdot u_j)$ and causal 3D tracking `track_whales_3d` are exact invariants (`--selftest`: signed permutation `0.0 deg`, random $O(3)$ improper rotation `2.25e-11 deg`, identical tracks). Under the remaining horizontal symmetry group $O(2)$ (arbitrary unknown compass heading + horizontal-arm swap `Ch2 <-> Ch4`), `el_deg`, `az_diff_deg`, `cluster_whales_no_chaining`, and **100% of ground-truth click-pair labels** are identically invariant (`--selftest`: raw 4-ch waveform `Ch2 <-> Ch4` swap `max_ang_diff = 7.49e-12 deg`, `0` changed cluster or pair labels). Unknown lander tilt (rotating `+Z`) remains unmeasured and can shift `el_deg`/`az_diff_deg` inside multipath clustering while leaving pairwise 3D angles strictly $O(3)$-invariant.

## Out-of-sample LODO single-hydrophone click-pair attribution (`16` dates, `490,590` pairs)

Every model was fit strictly out-of-sample by Leave-One-Date-Out (LODO) L2 logistic regression (`reg = 1.0`, training-fold standardization, equal-date balanced class weights, fixed `p >= 0.5` threshold) using purely mono-`Ch1` features (zero 4-ch TDOAs, zero ground-truth labels, zero overlap-boundary leakage).

| Model | Mono `Ch1` Feature Set | `BER` Mean (`95%` t-CI) | `BER` Range | `ROC-AUC` Mean (`95%` t-CI) | Bal. Brier | Bal. LogLoss | `K=999` Null `BER` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **`M_IPI_16K`** | `16 kHz` envelope & cepstral `\|ΔIPI\|` (`2`) | `0.4647 [0.4385, 0.4910]` | `0.3075–0.5014` | `0.5722 [0.5398, 0.6046]` | `0.2482` | `0.6897` | `0.4998 ± 0.0025` |
| **`M_ICI`** | Causal mono rhythm + comb + ICI tracker (`13`) | `0.4395 [0.4183, 0.4607]` | `0.3481–0.4940` | `0.5951 [0.5614, 0.6288]` | `0.2424` | `0.6780` | `0.5000 ± 0.0021` |
| **`M_AMP`** | `2–7.5 kHz` peak & RMS `\|ΔdB\|` (`2`) | `0.2781 [0.2317, 0.3246]` | `0.0818–0.4143` | `0.7974 [0.7541, 0.8406]` | `0.1898` | `0.5721` | `0.5000 ± 0.0022` |
| **`M_ICI_AMP`** | **`M_ICI` + `M_AMP` (`15`, primary focal)** | **`0.2750 [0.2338, 0.3162]`** | `0.1173–0.3827` | **`0.8003 [0.7583, 0.8423]`** | `0.1865` | `0.5632` | `0.5000 ± 0.0022` |
| **`M_SPEC`** | Gain-invariant `0.5–7.8` & `2–7.5 kHz` shape (`5`) | **`0.2662 [0.2343, 0.2981]`** | `0.1656–0.3777` | **`0.8209 [0.7811, 0.8608]`** | `0.1790` | `0.5456` | `0.5001 ± 0.0023` |
| **`M_ALL`** | **All mono `Ch1` cues combined (`22`)** | **`0.2186 [0.1845, 0.2527]`** | `0.1047–0.3410` | **`0.8618 [0.8238, 0.8998]`** | **`0.1548`** | **`0.4883`** | `0.5001 ± 0.0024` |

- **Primary focal contrast `ΔBER_AMP = BER(M_ICI) − BER(M_ICI_AMP)`:** **`+0.1645`** (`SD = 0.0758`, `SE = 0.0190`, `95%` t-CI **`[+0.1241, +0.2049]`**, exact `2^16` two-sided **`p_date = 0.00003`**, `16/16` dates positive, LODO deletion range `[+0.1538, +0.1740]`, max single-date leverage **`12.3%`** on `2019-04-30`, `K = 999` null `ΔBER = −0.00003 ± 0.00270`, `p_perm = 0.0010`).
- **Secondary focal contrast `ΔBER_SPEC = BER(M_ICI_AMP) − BER(M_ALL)`:** **`+0.0565`** (`SD = 0.0503`, `SE = 0.0126`, `95%` t-CI **`[+0.0296, +0.0833]`**, exact `2^16` two-sided **`p_date = 0.00003`**, `16/16` dates positive, LODO range `[+0.0480, +0.0599]`, max single-date leverage `20.3%` on `2018-11-29`, `K = 999` null `ΔBER = −0.00011 ± 0.00166`, `p_perm = 0.0010`).
- **Precision check:** Realized date-level `SD(ΔBER_AMP) = 0.0758` closely matches the dev-calibrated prior (`0.0771`), yielding a `±0.0404` `95%` t-CI half-width. Per our precision rule, we do not claim to exclude any effect lying inside the reported `95%` t-CIs (e.g., true `BER(M_ALL)` between `0.1845` and `0.2527`, or `ΔBER_AMP` between `0.1241` and `0.2049`).

## All 26 evaluation dates accounted for (no replacement)

Across all `26` frozen FLACs (`35,036` pairs excluded for `sep < 15°`, `711` pairs excluded for `check_multipath_link == True`), **`16` dates** met the pre-registered `>= 50` same / `>= 50` diff floor (`min = 271` diff pairs on `2020-04-12 SAV`) and **`10` dates** had `0` multi-whale overlap pairs:

| Date (UTC) | Site | Dep | `SW` Tracks | `SW` Clicks (`Ov`) | Pairs (`Same / Diff`) | `M_ICI` | `M_AMP` | `M_ICI_AMP` | `M_SPEC` | `M_IPI` | `M_ALL` | `ΔBER_AMP` | `ΔBER_SPEC` | Status / Unscored Reason |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `2018-11-29` | `BLE` | `ADEON3` | 6 | 561 (355) | 1,798 (913/885) | 0.4041 | 0.4143 | 0.3827 | 0.2054 | 0.4733 | 0.1992 | +0.0215 | +0.1834 | Scored (low-ΔAMP, high-SPEC case) |
| `2018-12-18` | `BLE` | `ADEON3` | 6 | 4,863 (4,863) | 101,897 (34,074/67,823) | 0.4747 | 0.2678 | 0.2674 | 0.3279 | 0.4989 | 0.2625 | +0.2073 | +0.0049 | Scored |
| `2019-01-30` | `BLE` | `ADEON3` | 2 | 346 (0) | 0 | — | — | — | — | — | — | — | — | `2` non-overlapping `SW` tracks |
| `2019-02-21` | `BLE` | `ADEON3` | 0 | 0 (0) | 0 | — | — | — | — | — | — | — | — | `1` cluster vetoed (`MINKE`, `SW=0`) |
| `2019-08-26` | `BLE` | `ADEON3` | 7 | 4,480 (4,480) | 86,992 (25,813/61,179) | 0.4744 | 0.3299 | 0.3309 | 0.3264 | 0.4828 | 0.3038 | +0.1435 | +0.0271 | Scored (dense chorus, `M_ALL=30.4%`) |
| `2019-10-15` | `BLE` | `ADEON3` | 2 | 1,750 (617) | 5,953 (3,407/2,546) | 0.4386 | 0.3652 | 0.3570 | 0.2789 | 0.4584 | 0.2619 | +0.0815 | +0.0951 | Scored |
| `2019-10-30` | `BLE` | `ADEON4` | 10 | 3,442 (3,442) | 60,928 (16,898/44,030) | 0.4560 | 0.2660 | 0.2642 | 0.3121 | 0.4932 | 0.2526 | +0.1918 | +0.0116 | Scored |
| `2019-11-05` | `BLE` | `ADEON4` | 3 | 1,810 (1,741) | 17,460 (8,171/9,289) | 0.4398 | 0.3184 | 0.3079 | 0.2488 | 0.4943 | 0.2058 | +0.1319 | +0.1021 | Scored |
| `2020-04-14` | `BLE` | `ADEON4` | 5 | 1,504 (1,345) | 10,837 (4,968/5,869) | 0.3995 | 0.1598 | 0.1528 | 0.1656 | 0.4654 | 0.1367 | +0.2467 | +0.0161 | Scored |
| `2020-06-08` | `BLE` | `ADEON4` | 6 | 4,021 (4,020) | 84,081 (41,856/42,225) | 0.4796 | 0.3603 | 0.3513 | 0.3777 | 0.4779 | 0.3410 | +0.1283 | +0.0103 | Scored (worst `M_ALL=34.1%`) |
| `2020-06-15` | `BLE` | `ADEON4` | 4 | 2,268 (2,268) | 25,003 (9,788/15,215) | 0.4284 | 0.3480 | 0.3255 | 0.1701 | 0.5001 | 0.1919 | +0.1030 | +0.1336 | Scored (`M_SPEC=17.0%` beats `M_ALL`) |
| `2020-08-16` | `BLE` | `ADEON4` | 1 | 21 (0) | 0 | — | — | — | — | — | — | — | — | Single `SW` track |
| `2020-10-24` | `BLE` | `ADEON4` | 0 | 0 (0) | 0 | — | — | — | — | — | — | — | — | `1` cluster vetoed (`WEAK`, `SW=0`) |
| `2019-04-17` | `SAV` | `ADEON3` | 11 | 3,362 (3,362) | 50,261 (17,887/32,374) | 0.4424 | 0.2282 | 0.2262 | 0.2132 | 0.4909 | 0.1696 | +0.2162 | +0.0566 | Scored |
| `2019-04-30` | `SAV` | `ADEON3` | 6 | 1,220 (276) | 2,123 (1,528/595) | 0.4420 | 0.0818 | 0.1173 | 0.3005 | 0.3075 | 0.1047 | +0.3247 | +0.0126 | Scored (max `ΔBER_AMP`, lev `12.3%`) |
| `2019-05-01` | `SAV` | `ADEON3` | 2 | 671 (372) | 2,742 (1,991/751) | 0.4940 | 0.2579 | 0.2963 | 0.2770 | 0.4940 | 0.2300 | +0.1977 | +0.0663 | Scored (`14 h` after `04-30`) |
| `2019-06-07` | `SAV` | `ADEON3` | 3 | 338 (0) | 0 | — | — | — | — | — | — | — | — | `3` non-overlapping `SW` tracks |
| `2019-06-16` | `SAV` | `ADEON3` | 1 | 221 (0) | 0 | — | — | — | — | — | — | — | — | Single `SW` track + `1` `MINKE` |
| `2020-01-12` | `SAV` | `ADEON4` | 0 | 0 (0) | 0 | — | — | — | — | — | — | — | — | `0` coherent clicks (`ADEON4_SAV`*) |
| `2020-04-02` | `SAV` | `ADEON4` | 5 | 1,408 (1,318) | 9,367 (3,722/5,645) | 0.3481 | 0.2787 | 0.2495 | 0.2506 | 0.4455 | 0.2154 | +0.0987 | +0.0341 | Scored (`ADEON4_SAV`*) |
| `2020-04-12` | `SAV` | `ADEON4` | 4 | 303 (197) | 902 (631/271) | 0.3794 | 0.1972 | 0.1854 | 0.2812 | 0.4081 | 0.1419 | +0.1940 | +0.0435 | Scored (`ADEON4_SAV`*) |
| `2020-05-03` | `SAV` | `ADEON4` | 4 | 2,480 (2,172) | 21,662 (12,937/8,725) | 0.4581 | 0.3576 | 0.3500 | 0.3051 | 0.4440 | 0.2844 | +0.1082 | +0.0656 | Scored (`ADEON4_SAV`*) |
| `2020-05-16` | `SAV` | `ADEON4` | 2 | 120 (0) | 0 | — | — | — | — | — | — | — | — | `2` non-overlapping `SW` (`ADEON4_SAV`*) |
| `2020-06-22` | `SAV` | `ADEON4` | 2 | 67 (0) | 0 | — | — | — | — | — | — | — | — | `2` non-overlapping `SW` (`ADEON4_SAV`*) |
| `2020-09-28` | `SAV` | `ADEON4` | 4 | 1,434 (680) | 8,584 (5,108/3,476) | 0.4726 | 0.2192 | 0.2359 | 0.2185 | 0.5014 | 0.1956 | +0.2367 | +0.0403 | Scored (`ADEON4_SAV`*) |
| `2020-11-02` | `SAV` | `ADEON4` | 0 | 0 (0) | 0 | — | — | — | — | — | — | — | — | `0` `SW` tracks (`ADEON4_SAV`*) |
| **Equal-date mean (`16` d)** | | | **96** | **36,690 (31,508)** | **490,590 (189,692/300,898)** | **0.4395** | **0.2781** | **0.2750** | **0.2662** | **0.4647** | **0.2186** | **+0.1645** | **+0.0565** | **Verdict: `PASS` (`16/16` positive)** |

*\*`ADEON4_2019-10_SAV.csv` lacked a `ValidatedSeismic` column (`8` dates, `4` scored); excluding all `ADEON4_SAV` dates yields `12/12` positive, `ΔBER_AMP = +0.1662 [0.1145, 0.2178]`, `p_date = 0.00049`.*

## Subgroups, sensitivities, and acoustic mechanism checks

| Check / Sensitivity Subset | Dates | `M_ICI` `BER` | `M_ICI_AMP` `BER` | `M_SPEC` `BER` | `M_ALL` `BER` | `ΔBER_AMP` (`95%` t-CI / `AUC(spec_bp_l2)`) | Interpretation |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| **Primary (`>= 15°`, `SNR >= 6 dB`)** | `16` | `0.4395` | `0.2750` | `0.2662` | `0.2186` | **`+0.1645`** `[+0.1241, +0.2049]` | `16/16` pos, `p_date = 0.00003` (`PASS`) |
| **Station: `BLE` / `SAV`** | `9` / `7` | `0.4439` / `0.4338` | `0.3044` / `0.2372` | — | `0.2395` / `0.1917` | **`+0.1395`** / **`+0.1966`** | Consistent across both stations (`ΔBER_SPEC +0.0649 / +0.0456`) |
| **Deployment: `ADEON3` / `ADEON4`** | `7` / `9` | `0.4529` / `0.4291` | `0.2825` / `0.2692` | — | `0.2188` / `0.2184` | **`+0.1703`** / **`+0.1599`** | Consistent across both years/landings |
| **Strict separation (`>= 25°`)** | `16` | `0.4389` | `0.2784` | `0.2653` | `0.2232` | **`+0.1606`** (`spec_bp AUC 0.7983`) | Unchanged at stricter `>= 25°` geometry |
| **High SNR (`>= 12 dB`)** | `16` | `0.4377` | `0.2801` | `0.2602` | `0.2173` | **`+0.1576`** (`spec_bp AUC 0.8037`) | Rules out near-floor `6–12 dB` artifact |
| **Very high SNR (`>= 18 dB`)** | `14` | `0.4204` | `0.2871` | `0.2448` | `0.2156` | **`+0.1333`** (`spec_bp AUC 0.8314`) | Persists at `>= 18 dB`; `M_ALL` floor stays `21.6%` |
| **No-buzz (`local ICI >= 0.20 s`)** | `16` | `0.4227` | `0.2204` | `0.2259` | `0.1692` | **`+0.2023`** (`spec_bp AUC 0.8497`) | Stronger on regular clicks; floor still `16.9%` |
| **Raw mono-`Ch1` stream (incl. echoes)** | `16` | `0.4719` | `0.2742` | — | — | **`+0.1977`** `[+0.1495, +0.2459]`, `p=0.00003` | Realistic uncleaned mono degrades `M_ICI` further |
| **Drop `< 24 h` adjacent `2019-05-01`** | `15` | — | — | — | — | **`+0.1622`** `[+0.1191, +0.2054]`, `p=0.00006` | `15/15` positive, `max_lev = 13.3%` |
| **Exclude `ADEON4_SAV` (no seismic col)** | `12` | — | — | — | — | **`+0.1662`** `[+0.1145, +0.2178]`, `p=0.00049` | `12/12` positive, `max_lev = 16.3%` |
| **Same-elevation (`\|Δel\| < 2°`, `\|Δaz\| >= 20°`)** | `13` | `0.4333` | `0.2931` | **`0.2830`** | `0.2451` | **`+0.1402`** (`spec_bp AUC 0.7916`) | Rules out flat-seabed elevation comb as sole cue |
| **Amplitude-matched (`\|Δpk\| <= 2.0 dB`)** | `15` | `0.4196` | **`0.4666`** | **`0.2267`** | `0.2891` | **`−0.0470`** (`spec_bp AUC 0.8509`) | **Loudness breaks when matched; `M_SPEC` holds!** |

## Secondary streaming causal mono click-train attribution (`16` dates)

Running the four frozen bounded-convex causal streaming trackers sequentially from `t = 0` on each file's full `all_sw` click stream (`max_gap = 10.0 s`, `max_cost = 1.50`, evaluated on overlap clicks, averaged equally across `16` dates):

| Causal Streaming Tracker | Pred. Tracks | Purity (`95%` CI) | Completeness (`95%` CI) | `F1` (`95%` CI) | 1-to-1 Hungarian (`95%` CI) | `ARI` (`95%` CI) | Switch Rate (`95%` CI) | False-Split Rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`ICI`** | `23.5` | `0.5181 [0.4444, 0.5918]` | `0.2263 [0.1850, 0.2676]` | `0.3097 [0.2597, 0.3597]` | `0.2145 [0.1756, 0.2535]` | `0.0376 [0.0157, 0.0596]` | **`0.4638 [0.3794, 0.5482]`** | `0.7368` |
| **`AMP`** | `10.4` | `0.6070 [0.5229, 0.6911]` | **`0.6267 [0.5414, 0.7119]`** | **`0.6094 [0.5333, 0.6855]`** | **`0.5158 [0.4186, 0.6130]`** | **`0.2179 [0.1024, 0.3334]`** | **`0.3916 [0.2907, 0.4926]`** | `0.1913` |
| **`ICI_AMP`** | `13.4` | **`0.6232 [0.5435, 0.7028]`** | `0.5401 [0.4323, 0.6478]` | `0.5625 [0.4771, 0.6480]` | `0.4431 [0.3500, 0.5362]` | `0.1929 [0.1021, 0.2837]` | **`0.4057 [0.3023, 0.5090]`** | `0.2238` |
| **`ICI_AMP_SPEC`** | `10.8` | `0.5893 [0.5103, 0.6683]` | `0.5767 [0.4522, 0.7012]` | `0.5585 [0.4769, 0.6401]` | `0.4405 [0.3518, 0.5291]` | `0.1405 [0.0644, 0.2165]` | **`0.4106 [0.3100, 0.5112]`** | **`0.1328`** |

All amplitude-informed streaming trackers roughly double 1-to-1 Hungarian accuracy and quadruple `ARI` relative to `ICI` alone (`0.2145 → 0.4405–0.5158`; `ARI 0.0376 → 0.1405–0.2179`), yet **two critical limitations emerge**: (1) in this frozen heuristic causal tracker, adding `ICI` or `SPEC` to `AMP` did **not** beat `AMP`-only on Hungarian accuracy (`0.5158` vs `0.4431 / 0.4405`) or `ARI` (`0.2179` vs `0.1929 / 0.1405`), even though `ICI_AMP` had the highest purity (`0.6232`) and `ICI_AMP_SPEC` achieved the lowest false-split rate (`0.1328`); and (2) **every causal mono tracker still suffers `39%–46%` within-track switch rates and `< 52%` 1-to-1 click accuracy** during multi-whale overlaps.

## Zero-circularity cross-date same-deployment synthetic control (`n = 8` mixtures, `25,847` pairs)

Pairing disjoint donor `SW` tracks from **different UTC dates on the exact same physical deployment/hydrophone** (`2` pairs each on `amar384`, `amar509`, `amar679`, `amar705`; `±16 ms` Tukey-tapered real isolated high-SNR clicks superposed onto a shared real quiet noise bed; scored strictly out-of-sample with LODO models trained on real dates `∉ {Date A, Date B}`) eliminates all 3D-DOA tracker circularity:

| Synthetic Regime (`8` same-hydrophone pairs) | `M_ICI` `BER` | `M_AMP` `BER` | `M_ICI_AMP` `BER` | `M_SPEC` `BER` | `M_IPI_16K` `BER` | `M_ALL` `BER` | `ΔBER_AMP` | `ΔBER_SPEC` | Stream `ARI` (`ICI / AMP / I+A / +SP`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`natural_snr`** (true received gaps `2.6–27.0 dB`) | `0.4113` | `0.1792` | `0.1789` | `0.2924` | `0.4663` | `0.1733` | **`+0.2324`** (`8/8` pos) | `+0.0056` | `0.0125 / 0.4727 / 0.3638 / 0.4071` |
| **`equalized_snr`** (median gap `0.02–0.75 dB`) | `0.4113` | **`0.4011`** | **`0.3708`** | **`0.2774`** | `0.4756` | **`0.2708`** | `+0.0406` (`7/8` pos) | **`+0.1000`** (`8/8` pos) | `0.0125 / −0.0082 / 0.0236 / 0.0309` |

Under exact speaker ground truth, `natural_snr` reproduces the large amplitude gain (`+0.2324`, `8/8` positive; `M_ICI = 0.4113`, `M_IPI_16K = 0.4663`), ruling out 3D-tracker circularity. Equalizing median loudness collapses `M_AMP` (`0.1792 → 0.4011`) and `AMP` streaming `ARI` (`+0.4727 → −0.0082`), while gain-invariant `M_SPEC` stays unchanged (`0.2924 → 0.2774`), driving a `+0.1000` `ΔBER_SPEC` gain (`8/8` positive) yet still leaving a **`27.1%` pairwise balanced error floor** and near-zero streaming `ARI` (`0.031`).

## Representative counterexamples and failure cases

1. **`2018-11-29 BLE` (`1,798` pairs, `6` `SW` tracks) — Loudness fails, spectral shape rescues:** `M_AMP` (`0.4143`) loses to `M_ICI` (`0.4041`), leaving `ΔBER_AMP = +0.0215` (lowest of all 16 dates), whereas gain-invariant `M_SPEC` drops error to `0.2054` (`M_ALL = 0.1992`, `ΔBER_SPEC = +0.1834`).
2. **`2020-06-15 BLE` (`25,003` pairs, `4` `SW` tracks) — Pure spectrum beats full feature set:** `M_SPEC` alone reaches `0.1701` while `M_AMP = 0.3480`, `M_ICI_AMP = 0.3255`, and `M_ALL = 0.1919`.
3. **`2020-06-08 BLE` (`84,081` pairs, `6` `SW` tracks) & `2019-08-26 BLE` (`86,992` pairs, `7` `SW` tracks) — Dense multi-whale choruses defeat all mono cues:** `M_ICI` is near chance (`0.4796` and `0.4744`), `M_ICI_AMP` sits at `0.3513` and `0.3309`, and even `M_ALL` retains `34.10%` and `30.38%` balanced error.
4. **`2019-04-30 SAV` (`2,123` pairs, `6` `SW` tracks) — Loud-vs-quiet best case:** Large received-level separation drives `M_AMP = 0.0818` (`M_ICI_AMP = 0.1173`, `ΔBER_AMP = +0.3247`, `M_ALL = 0.1047`), yet dropping it still leaves `ΔBER_AMP = +0.1538`.

## Independent blind verification and cross-tracker sensitivity

An independent blind second implementation ([adeon_attribution_check.py](../../experiments/adeon_attribution_check.py)) was written from scratch purely from the frozen plan ([adeon-attribution-plan.md](../../experiments/adeon-attribution-plan.md), Commit `6d90218c`) without inspecting `experiments/adeon_attribution.py` or any primary outputs (only replacing its scratch directory path with `Path(__file__).resolve().parent` when integrating into `experiments/`). It decodes all `26` FLACs via an independent `flac -dc` 24-bit WAV pipe (verified bit-exact `max_abs_diff = 0.0` against `soundfile`), implements independent mono-`Ch1` feature extraction, IRLS/LODO, streaming trackers, permutation nulls, and synthetic cross-date superpositions, and was run both on `#1060`'s primary 3D tracks (`primary1060`, exact plan-spec parity) AND as an extra cross-tracker sensitivity on `#1060`'s independent blind 3D tracker (`checker1060`, [adeon_listener_check.py](../../experiments/adeon_listener_check.py)). **All three runs return `PASS` with close numerical agreement:**

| Metric | Primary (`88f4abf4`, `soundfile`) | Blind Checker (`primary1060`, `flac -dc`) | Cross-Tracker (`checker1060`, `#1060` blind 3D) |
| --- | ---: | ---: | ---: |
| **Eligible dates (`BLE` / `SAV`)** | `16` (`9` / `7`) | `16` (`9` / `7`) | `15` (`9` / `6`) |
| **Ordered click pairs (`same` / `diff`)** | `490,590` (`189,692` / `300,898`) | `490,593` (`189,693` / `300,900`) | `383,416` (`163,420` / `219,996`) |
| **Excluded pairs (`<15°` / `multipath`)** | `35,036` / `711` | `35,036` / `711` | `21,526` / `644` |
| **`M_IPI_16K` `BER` (`AUC`)** | `0.4647` (`0.5722`) | `0.4617` (`0.5707`) | `0.4845` (`0.5441`) |
| **`M_ICI` `BER` (`AUC`)** | `0.4395` (`0.5951`) | `0.4400` (`0.5960`) | `0.4408` (`0.5912`) |
| **`M_AMP` `BER` (`AUC`)** | **`0.2781`** (`0.7974`) | **`0.2781`** (`0.7974`) | `0.2974` (`0.7785`) |
| **`M_ICI_AMP` `BER` (`AUC`)** | `0.2750` (`0.8003`) | `0.2743` (`0.8014`) | `0.2936` (`0.7819`) |
| **`M_SPEC` `BER` (`AUC`)** | **`0.2662`** (`0.8209`) | **`0.2662`** (`0.8209`) | `0.2422` (`0.8516`) |
| **`M_ALL` `BER` (`95%` t-CI) / `AUC`** | **`0.2186 [0.1845, 0.2527]`** / `0.8618` | **`0.2195 [0.1859, 0.2530]`** / `0.8618` | **`0.2140 [0.1847, 0.2434]`** / `0.8752` |
| **Primary `ΔBER_AMP` (`95%` t-CI)** | **`+0.1645 [+0.1241, +0.2049]`** | **`+0.1657 [+0.1212, +0.2102]`** | **`+0.1471 [+0.1032, +0.1911]`** |
| **Exact `p_date` / LODO / `max_lev`** | `0.00003` / `[+0.1538, +0.1740]` / `12.3%` | `0.00003` / `[+0.1535, +0.1764]` / `13.1%` | `0.00012` / `[+0.1356, +0.1581]` / `14.0%` |
| **Secondary `ΔBER_SPEC` (`95%` t-CI)** | **`+0.0565 [+0.0296, +0.0833]`** (`p=0.00003`) | **`+0.0548 [+0.0287, +0.0809]`** (`p=0.00003`) | **`+0.0796 [+0.0428, +0.1164]`** (`p=0.00018`) |
| **Raw mono-`Ch1` `ΔBER_AMP`** | `+0.1977 [+0.1495, +0.2459]` | `+0.1976 [+0.1486, +0.2467]` | `+0.1740 [+0.1254, +0.2226]` |
| **Station split `ΔBER_AMP` (`BLE` / `SAV`)** | `+0.1395` / `+0.1966` | `+0.1375` / `+0.2019` | `+0.1346` / `+0.1659` |
| **Dep split `ΔBER_AMP` (`ADEON3` / `ADEON4`)** | `+0.1703` / `+0.1599` | `+0.1709` / `+0.1616` | `+0.1535` / `+0.1415` |
| **Sens: `>=25°` / `SNR>=12` / `no-buzz` `ΔBER_AMP`** | `+0.1606` / `+0.1576` / `+0.2023` | `+0.1612` / `+0.1600` / `+0.2024` | `+0.1584` / `+0.1400` / `+0.1690` |
| **Sens: drop `05-01` / excl `ADEON4_SAV`** | `+0.1622` / `+0.1662` | `+0.1627` / `+0.1676` | `+0.1471` / `+0.1567` |
| **Sens: `amp-matched <=2 dB` (`ΔAMP` / `M_SPEC`)** | `−0.0470` / `0.2267` | `−0.0458` / `0.2267` | `−0.0422` / `0.2027` |
| **Sens: `same-el <2°` (`ΔAMP` / `M_SPEC`)** | `+0.1402` / `0.2830` | `+0.1365` / `0.2830` | `+0.1400` / `0.2527` |
| **`K=999` null `BER` (`ICI / I+A / ALL`)** | `0.5000 / 0.5000 / 0.5001` | `0.5000 / 0.5000 / 0.5001` | `0.5000 / 0.5000 / 0.5000` |
| **Stream `AMP` (`Hung / ARI / Sw`)** | `0.5158 / 0.2179 / 0.3916` | `0.5158 / 0.2179 / 0.3916` | `0.4950 / 0.2021 / 0.4049` |
| **Stream `ICI_AMP_SPEC` (`Hung / ARI / Sw`)** | `0.4405 / 0.1405 / 0.4106` | `0.4433 / 0.1925 / 0.3971` | `0.4094 / 0.1752 / 0.3969` |
| **Synthetic `natural_snr` (`n`, `ΔAMP`, `M_ALL`)** | `n=8`, `+0.2324`, `0.1733` | `n=8`, `+0.2340`, `0.1690` | `n=7`, `+0.2616`, `0.1316` |
| **Synthetic `equalized_snr` (`M_AMP / M_SPEC / ΔSP`)** | `0.4011 / 0.2774 / +0.1000` | `0.3902 / 0.2720 / +0.0990` | `0.3977 / 0.2067 / +0.1451` |
| **Final verdict** | **`PASS`** | **`PASS`** | **`PASS`** |

**Why primary and blind checker (`primary1060`) show minor residual deltas (`≤ 0.0012` on every primary `BER`/contrast, documented transparently from `#103`):**
1. **3-pair IEEE-754 boundary tolerance (`490,590` vs `490,593`, `0.0006%`):** The checker used `PAIR_DT_MIN_S − 1e−12 <= dt <= PAIR_DT_MAX_S + 1e−12` whereas primary used strict `0.05 <= dt <= 2.50`; `3` exact sample-grid boundary pairs (`1` each on `2019-04-17`, `2019-08-26`, `2020-06-08`) fell within `1e−12` of the boundary (`711` multipath and `35,036` `< 15°` exclusions match identically; `M_AMP = 0.2781`, `M_SPEC = 0.2662`, and all `7` streaming `AMP` metrics match to 4 decimals).
2. **Six minor frozen-plan underspecifications flagged by the blind checker:** (i) whether total LODO sample weights are scaled to `N_pairs_train` (both implementations scaled to `N_pairs_train`; checker also confirmed unscaled weights shift dev `ΔBER_AMP` by only `0.0024`), (ii) explicit `c_ici` harmonic denominator `|dt − m·P| / P` (both used `P`) and initial-link `ici_err` (`0.20 / 0.35` in primary vs `0.50` in checker, accounting for the `0.0005` `M_ICI` and streaming `ICI`/`ICI_AMP` differences), (iii) cepstrum windowing in `M_IPI_16K` (Hanning-tapered in primary vs untapered in checker; `0.4647` vs `0.4617`), (iv) inline formulas for streaming completeness, switch rate, and false-split rate (both independently chose identical canonical definitions, yielding 4-decimal parity on `AMP`), (v) Control 1 quiet-block ranking (RMS vs peak `env0`; both gave `+0.2324` vs `+0.2340` natural and `+0.1000` vs `+0.0990` equalized `ΔBER_SPEC`), and (vi) sensitivity-subset minimum pairs per class per date (`>= 20` in primary vs `>= 10` in checker, giving `14` vs `15` dates on `SNR >= 18 dB` while leaving all sensitivity conclusions identical).

## Limitations and next step

- **Deep-foraging clicks at `16 kHz` ≠ high-rate social codas:** ADEON bottom landers record deep-foraging echolocation clicks (`16 kHz`, `8 kHz` Nyquist) at `1–4 km` range (`790–900 m` depth). High-sample-rate (`>= 96 kHz`) social coda recordings resolve IPI far more precisely than `62.5 µs`, and close-range tag attachments have different multipath/SNR regimes.
- **Reused recordings & offline preprocessing:** These `26` dates reuse `#1060`'s pinned holdout recordings (`18 / 47` validated `BLE`/`SAV` dates and `121 / 152` validated dates across all seven `ADEON3`–`ADEON4` stations remain untouched). Ground-truth clicks inherit `#1060`'s `min_SNR >= 6 dB` 4-ch coherence floor (audited at `>= 12 dB` and `>= 18 dB`) and `sosfiltfilt` bandpass preprocessing (making this a conditional retrospective benchmark rather than a sample-by-sample causal online filter).
- **Stage 1 `HEAR` takeaway & next step:** Single-hydrophone amplitude and gain-invariant spectral shape substantially reduce pairwise click attribution error over ICI rhythm alone (`0.4395 → 0.2750 → 0.2186`), but loudness breaks on matched-level whales (`0.4666` BER) and even all mono cues combined leave a `~22%` pairwise error floor and `39%–46%` streaming switch rates. Reliable caller attribution during overlapping vocalizations requires multi-sensor localization (arrays or synchronized multi-tag kinematics) rather than single-hydrophone heuristics; next, benchmark high-sample-rate (`>= 96 kHz`) social coda overlaps on an independent localized array or synchronized multi-tag deployment where true IPI and coda rhythm can be tested against loudness-free spatial ground truth.
