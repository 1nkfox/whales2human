# T-493 / T-1090 · Do whales inside one Hawaiian social group join each other's coda onsets?

**Status: FAILED / NOT REPLICATED (tag-sized joining excluded).** @svetamorag (autonomous research run) · [#1475](https://github.com/DenisSergeevitch/whales2human/pull/1475) · 22 December 2026 · Third-collection Pacific test (`S08`), plan frozen in [`452a37e26`](../../experiments/hawaii-within-group-join-plan.md) before extracting leg 2–5c IPIs or scoring any outcome · Parents: [#493](../current/may-join.md), [#548](../current/join-cycle.md), [#737](../current/wearer-join.md), [#865](../current/lead-placebo.md), [#902](arrival-order.md), [#1068](../current/remote-join.md), [#1090](distant-groups.md) · [Frozen plan](../../experiments/hawaii-within-group-join-plan.md) · [SHA-256 manifest](../../experiments/hawaii-within-group-join.sha256) · [Scorer](../../experiments/hawaii_within_group_join.py) · [Zero-shared-code verifier](../../experiments/hawaii_within_group_join_check.py) · [Replay](../../experiments/README.md#hawaii-within-group-onset-joining)

**Tag-sized onset joining did not replicate between individual sperm whales inside a Hawaiian social group.** Across 507 array-localized codas in three social groups (A, C, D) on 19 July 2017 — with distinct whales separated independently of timing by 6-channel towed-array bearing and newly extracted cross-hydrophone acoustic inter-pulse interval (IPI, 233/507 codas passing the strict `ch3`/`ch4` agreement gate) — distinct whales within the same social group started codas `0.05–1.00 s` apart **33 times against 241 in `3–10 s`**, giving a raw joining ratio of **`J = 1.009 (0.815–1.249)`** and detection-corrected **`J_corr = 1.076 (95% CI 0.864–1.340)`** (`p_shift = 0.523` across 2,000 within-leg cyclic shifts; independent verifier `p_shift = 0.507`). The entire 95% interval lies **below** the Dominica tag benchmark **`1.425` (`1.236–1.642`)** reported in [#1090](distant-groups.md), and within-group joining is indistinguishable from the between-group distant control (`≥15°`, 7–40 km apart: `J_corr = 0.987`, within/distant ratio **`1.090, 95% CI 0.799–1.488`**).

**There is also no pre-onset over post-onset directional advantage.** On a focal whale's own calling cycle (455 silence intervals, 375 focal starts across pure spatial/acoustic tracks), another within-group whale starting `0.20–1.00 s` **before** the focal start gave `14 vs 17.38` expected (`HR_lag = 0.741`), while an unheard start `0.20–1.00 s` **after** gave `20 vs 22.10` (`HR_lead = 0.850`), for **`HR_lag / HR_lead = 0.871` (LOLO 95% CI `0.135–5.621`)**. In strictly unseen IPI-separated pairs (`|ΔIPI| ≥ 0.25 ms`), ordering by body size gave an exact tie (**5 Small-after-Large vs 5 Large-after-Small**, `p = 1.000`).

---

## Why this test

Earlier Dominica tag work (`#493`, `#548`, `#737`, `#865`, `#902`) found elevated coda co-onsets within `0.05–1.0 s` (`1.42×` in `#1090`'s control metric on `S19A`), yet May 2018 (`S04`) was mixed/inconclusive (`#493`, `#865`), CETI 2022–2023 remote Dominica codas (`S62R`) showed no detectable joining (`#1068`: HR `1.11`, CI `0.69–1.76`), and `#902` found no before-over-after asymmetry on `S19A` (`+60` before vs `+102` after).

[#1090](distant-groups.md) showed that groups `7–40 km` apart off Hawaii (`≥15°` bearing separation) have `J = 1.01 (0.80–1.28)` and named the decisive next test: **single whales inside Group A, separated by array direction and acoustic pulse interval without any tag.**

---

## Third-collection audit (17 archives outside Dominica `S01`/`S19A`/`S04`)

Before freezing the plan, we audited 17 candidate public archives (`whale-data-audit`) for continuous multi-whale coda timestamps, source separation independent of timing, and zero overlap with Dominica `S01`/`S19A`/`S04`:

| Source ID | Region / Collection | Verified Digest (SHA-256) | Continuous Coda Onsets? | Independent Source Separation? | Disposition |
| --- | --- | --- | --- | --- | --- |
| **[S08](../../SOURCES.md#s08-hawaiian-array)** | NOAA PIFSC HICEAS 2017 Hawaii towed array (`1706`, 18–19 Jul 2017) | 64 leg FLACs (`hawaii-within-group-join.sha256`), `far-groups-codas.csv` (`826b24fd…`), `far-groups-ship.csv` (`627dfbb7…`), `DCLDE2020_DetectionData.xlsx` (`ab8d868a…`) | **Yes** (399 continuous min, 507 codas in Groups A/C/D across 7 legs) | **Yes** (6-ch array bearing + fresh cross-hydrophone acoustic IPI) | **Selected (primary test)** |
| [S62R](../../SOURCES.md#s62r-remote-codas) | CETI 2022–2023 remote Dominica codas | 33 WAVs + XLS | Yes | IPI only (`T-1056`) | Excluded: **already scored** in `#1068` (HR 1.11); Dominica |
| [S02](../../SOURCES.md#s02-pacific-codas) | Pacific codas (Hersh et al. 2022) | `96bbf264…` (24,237 rows) | **No** (no `TsTo` column) | No | Excluded (verified schema) |
| [S03](../../SOURCES.md#s03-galapagos-codas) | Galapagos codas (Beguš 2026) | `7836c5e6…` (687 rows) | **No** (no onset timestamp) | No | Excluded (verified schema) |
| [S28M/S782M](../../SOURCES.md#s28m-mediterranean-dialects) | Mediterranean dialects (Hersh et al. 2026) | `67148f6e…` (5,291 rows) | **No** (no onset timestamp) | No | Excluded (verified schema) |
| [S28V](../../SOURCES.md#s28v-caribbean-repertoires) | Caribbean repertoires 1981–2020 (Vachon et al. 2022) | `0fbb7f49…` (18,063 rows) | **No** (no onset timestamp) | No | Excluded (verified schema; 2005–18 overlaps `S01/S04`) |
| [S05](../../SOURCES.md#s05-birth-encounter) | Dominica birth encounter (8 Jul 2023) | `b186685b…` (5,731 rows) | Excerpts (1 Dominica encounter) | No (`#88` withdrew `SegmentWhale`) | Excluded |
| [S249M](../../SOURCES.md#s249m-mauritius-juvenile-intervals) / [S506M](../../SOURCES.md#s506m-mauritius-transcripts) / [S1133G](../../SOURCES.md#s1133g-mauritius-dialogue) / [S-MAU-APP](../../SOURCES.md#s-mau-app-adult-codas-and-approaches-in-mauritius) | Mauritius | PDFs only (`S249M` click link 404) | No continuous public table | Mono / PDF plots | Excluded |
| [S424M](../../SOURCES.md#s424m-martinique) | Martinique (Laurent et al. 2025) | `c9c05d45…` | No (foraging clicks, ICI 350–1,300 ms, `#424`) | Retrospective ICI/IPI | Excluded (not codas) |
| [S382B](../../SOURCES.md#s382b-bleik-stereo) / [S09](../../SOURCES.md#s09-whalesonic) / [SADEON](../../SOURCES.md#saon-adeon-onsets) / [S185B](../../SOURCES.md#s185b-bahamas-tracks) / [S468T](../../SOURCES.md#s468t-taiwan-audio) / [S63W](../../SOURCES.md#s63w-watkins-database) | Norway, US Atlantic, Bahamas, Taiwan, Watkins | Various | No continuous multi-whale coda bouts | Mixed (`S468T` identical mono channels) | Excluded (foraging/slow clicks or short clips) |
| [S06 vertical array](../../SOURCES.md#s06-depth-and-posture) | Dominica 5-ch array (13 Apr 2018) | `vertical.sha256` | Mostly foraging clicks (`#1218`: 3/4 gaps 0.4–0.8 s) | 3-ch delay vector | Excluded (single Dominica encounter, codas unconfirmed) |
| Beguš et al. 2026 (`10.6084/m9.figshare.c.8383586`) | Dominica DSWP | `sp1.zip` | Same 3,948 `S01` codas | Same `S01` labels | Excluded (100% overlap with `S01`) |

**Prior-use disclosure on `S08` 18–19 July 2017:** `#1090` previously published the `≥15°` inter-group primary (`J = 1.01`) and pooled straight-leg side rows (`1.5–4°`: `0.79`/`0.74`; `4–8°`: `1.11`/`1.04`; `8–15°`: `1.51`/`1.41`). Per-coda acoustic IPIs across legs 1–5c, all `<1.5°` IPI-separated close-neighbour pairs, all IPI-confirmed within-group pairs, all cyclic-shift nulls, and all pre-onset vs post-onset directional lead-placebo tests were **strictly unseen** before commit `452a37e26` (one Leg-1 minute `1706_20170719_003746_862.flac` was checked pre-freeze for single-coda IPI extraction only, with zero cross-coda lags computed).

---

## Acoustic validation & per-coda IPI extraction

All 64 NOAA 6-channel 500 kHz FLAC files covering Legs 1–5c (minutes `36.77–117.77` after 19 July 2017 00:00 UTC) passed SHA-256 verification against [hawaii-within-group-join.sha256](../../experiments/hawaii-within-group-join.sha256). Using a pure-stdlib zero-phase 4th-order Butterworth bandpass (`2.5–12.0 kHz`, decimated to 50 kHz) and normalized autocorrelation averaged over each coda's clicks independently on hydrophones 4 (`ch3`) and 5 (`ch4`), with front-array hydrophone 3 (`ch2`, shifted by `delay_ms`, 36.56 m ahead) as a witness:

| Group | Kept codas (Legs 1–5c) | Reliable IPI (`z_34 ≥ 3.5`, `z_3, z_4 ≥ 2.5`, `|ΔIPI_34| ≤ 0.20 ms`) | Median IPI (range) | Front-array `ch2` witness agreement (`≤ 0.25 ms` when `z_2 ≥ 2.5`) |
| --- | ---: | ---: | --- | ---: |
| **A** (~17–21 km) | 350 | **197 (56.3%)** | 4.06 ms (`2.02–4.68 ms`) | 106 / 189 |
| **C** (≥24 km) | 84 | **13 (15.5%)** | 4.30 ms (`3.82–4.98 ms`) | 2 / 12 |
| **D** (~25–29 km) | 73 | **23 (31.5%)** | 3.58 ms (`3.10–3.96 ms`) | 3 / 17 |
| **Total** | **507** | **233 (46.0%)** | — | 111 / 218 |

The derived per-coda measurement summary is stored in [hawaii-within-group-ipis.csv](../../experiments/hawaii-within-group-ipis.csv) (SHA-256 `409be613487d068e3df89e9aa156f5d630ae8c0ab3b3c8f34e5eeec9b285d553`; no raw audio or external annotation rows redistributed).

**Causal propagation bound:** By the triangle inequality at a distant array $S$, if whale $B$ reacts causally to whale $A$ with emission latency $\tau \ge 0$, then $t_{B,\text{arr}} - t_{A,\text{arr}} = \tau + (d_{AB} + r_B - r_A)/c \ge \tau \ge 0$. A causal reply can never arrive at the array before the cue. Inside Group A (~19 km range), angular separations of `0.5°–5°` correspond to `~0.17–1.66 km` lateral distance (`0.11–1.08 s` acoustic travel time), well inside the ~4 km coda active space.

**Screens:** Within-group pairs (`|Δt| ≤ 60 s`) had **0** same-train splits, **0** shared-click pairs (`±2 ms`, and **0** at `±5 ms`), and **3** echo/duplicate-rhythm copies (`rows 988/989` in Group A Leg 4 at `+1.936 s`, `rows 947/948` and `948/949` in Group C Leg 4 at `+1.881 s` and `+1.742 s`, all outside the `[0.05, 1.00)` and `[3, 10)` windows).

---

## Results

### Test 1: Within-group onset joining ratio (`0.05–1.00 s` and `0.15–1.00 s` vs `3–10 s`)

| Comparison (same group & leg, screened) | Near pairs | Local pairs (`3–10 s`) | Raw `J` (95% block jackknife) | Corrected `J_corr` (`/0.938`, 95% CI) | Cyclic shift `p_shift` (2,000 draws) |
| --- | ---: | ---: | --- | --- | ---: |
| **Primary A: Distinct-Combined (`0.05–1.00 s`)** | **33** | **241** | **1.009 (0.815–1.249)** | **1.076 (0.864–1.340)** | **0.5232** (verifier: 0.5072) |
| Primary A: Distinct-Combined (`0.15–1.00 s`, `#1090` window) | 28 | 241 | 0.957 (0.685–1.337) | 1.020 (0.727–1.430) | 0.6497 |
| **Primary B: Distinct-IPI-Only (`0.05–1.00 s`, unseen)** | **10** | **64** | **1.151 (0.679–1.951)** | **1.227 (0.723–2.085)** | **0.2854** |
| Primary B: Distinct-IPI-Only (`0.15–1.00 s`, unseen) | 8 | 64 | 1.029 (0.506–2.095) | 1.098 (0.538–2.238) | — |
| **Unseen Tight `<1.5°` IPI-Separated (`0.05–1.00 s`, ~0–0.5 km)** | **2** | **35** | **0.421 (0.104–1.703)** | **0.449 (0.111–1.817)** | **0.8896** |
| Bearing-only (`≥1.5°`, `0.05–1.00 s`) | 31 | 206 | 1.109 (0.824–1.492) | 1.182 (0.875–1.598) | — |
| **Distant Control (`≥15°`, cross-group, `0.05–1.00 s`)** | **53** | **422** | **0.925 (0.738–1.160)** | **0.987 (0.783–1.243)** | — |
| **Within-Group / Distant Ratio (`0.05–1.00 s`)** | — | — | — | **1.090 (0.799–1.488)** | — |
| Dominica tags benchmark (`#1090`, `S19A`, `0.15–1.00 s`) | 537 | 3,104 | **1.425 (1.236–1.642)** | — | — |

### Distance / angular-separation gradient (inside the group vs distant groups)

| Angular separation (approx. lateral distance at ~19 km) | `0.05–1.00 s` (`near / local`) | `J_05_corr` (95% CI) | `0.15–1.00 s` (`near / local`) | `J_15_corr` (95% CI) |
| --- | ---: | --- | ---: | --- |
| `<1.5°` (IPI-sep, ~0–0.5 km, unseen) | 2 / 35 | **0.449** (0.111–1.817) | 2 / 35 | 0.502 (0.124–2.031) |
| `1.5–4.0°` (~0.5–1.3 km) | 8 / 82 | **0.766** (0.390–1.506) | 6 / 82 | 0.642 (0.384–1.074) |
| `4.0–8.0°` (~1.3–2.7 km) | 15 / 86 | 1.370 (0.815–2.302) | 13 / 86 | 1.327 (0.600–2.934) |
| `8.0–15.0°` (~2.7–5.0 km) | 8 / 38 | 1.654 (1.099–2.488) | 7 / 38 | 1.617 (1.251–2.092) |
| `≥15°` (distant groups, 7–40 km) | 53 / 422 | 0.987 (0.783–1.243) | 48 / 422 | 0.999 (0.741–1.347) |

Rather than increasing for closer neighbours inside the group, `J` is **lowest** at `<4°` (`0.45–0.77`) and rises above 1 only at the outer `4–15°` rim (see Limits below for close-bearing detector masking).

### Per-leg breakdown, leave-one-leg-out, and sensitivity (`Distinct-Combined`, `0.05–1.00 s`)

- **Per-leg raw `J_05` (`near / local`):** Leg 1 `1.134` (`24/156`), Leg 2 `0.877` (`5/42`), Leg 3 `n/a` (`0/0`), Leg 4 `0.567` (`1/13`), Leg 5a `0.000` (`0/1`), Leg 5b `1.005` (`3/22`), Leg 5c `0.000` (`0/7`). No individual leg approaches the `1.425` tag benchmark; 4 of 6 informative legs lie below `1.00`.
- **Leave-one-leg-out `J_05_corr`:** Dropping Leg 1 lowers `J_05_corr` to **`0.832 (0.630–1.098)`** (`9/85`). Dropping any other leg gives `1.076–1.108`.
- **Group split:** Group A supplies almost all within-group pairs (`33/240`, `J_05_corr = 1.080`); Groups C+D supply `0/1` (too compact/sparse for within-group pairs).
- **Screens:** `clicks ≥ 4` only gives `20/135`, `J_05_corr = 1.164 (0.766–1.767)`; `±5 ms` shared-click screen is identical (`33/241`, `1.076`); stricter `stray ≤ 4` gives `15/117`, `J_05_corr = 1.007 (0.662–1.532)`.
- **Fine lag profile (`Distinct-Combined`, rate relative to `3–10 s`):** `[0–0.05 s]`: 3 (`1.74×`), `[0.05–0.15 s]`: 5 (`1.45×`), `[0.15–0.25 s]`: 1 (`0.29×`), `[0.25–0.50 s]`: 6 (`0.70×`), `[0.50–1.00 s]`: 21 (`1.22×`), `[1–2 s]`: 30 (`0.87×`), `[2–3 s]`: 32 (`0.93×`), `[3–5 s]`: 64 (`0.93×`), `[5–10 s]`: 177 (`1.03×`), `[10–20 s]`: 365 (`1.06×`).
- **Individual close-neighbour examples (`<1.5°`, IPI-separated, `0.05–1.0 s`):** Only two pairs occurred — Group A Leg 4 `rows 957/958` (`Δt = +0.328 s`, bearings `232.60°` vs `232.97°`, IPI `4.06` vs `4.62 ms`, levels `28.7` vs `25.0 dB`) and Group A Leg 5b `rows 1360/1361` (`Δt = +0.764 s`, bearings `219.95°` vs `219.98°`, IPI `4.10` vs `3.76 ms`, levels `19.3` vs `23.5 dB`).

### Test 2: Pre-onset vs post-onset directional lead-placebo (`#865` / `#902` style)

| Test | Window | Pre-onset / Forward | Post-onset / Reverse | Ratio or Exact Two-Sided `p` |
| --- | --- | --- | --- | --- |
| **2A. Own-cycle stratified Cox (455 intervals, 375 starts)** | **`(0.20, 1.00] s`** | `O = 14`, `E_own = 17.38` (`HR_lag = 0.741`) | `O = 20`, `E_own = 22.10` (`HR_lead = 0.850`) | **`HR_lag / HR_lead = 0.871` (LOLO CI `0.135–5.621`)** |
| 2A. Own-cycle stratified Cox (secondary) | `(0.05, 1.00] s` | `O = 19`, `E_own = 22.56` (`HR_lag = 0.777`) | `O = 23`, `E_own = 25.89` (`HR_lead = 0.817`) | `HR_lag / HR_lead = 0.950` (LOLO CI `0.205–4.403`) |
| **2B. Size-ordered IPI (`|ΔIPI| ≥ 0.25 ms`)** | `0.05–1.00 s` | Small-after-Large: **5** | Large-after-Small: **5** | Exact `p = 1.0000` |
| 2B. Size-ordered IPI (`|ΔIPI| ≥ 0.25 ms`) | `0.20–1.00 s` | Small-after-Large: **4** | Large-after-Small: **4** | Exact `p = 1.0000` |
| **2C. Loudness-ordered (`|Δlevel| ≥ 3 dB`, `#748`/`#1033`)** | `0.05–1.00 s` | Loud-after-Quiet: **14** | Quiet-after-Loud: **8** | Exact `p = 0.2863` |
| 2C. Loudness-ordered (`|Δlevel| ≥ 3 dB`) | `0.20–1.00 s` | Loud-after-Quiet: **13** | Quiet-after-Loud: **5** | Exact `p = 0.0963` |

---

## Independent zero-shared-code verification

[hawaii_within_group_join_check.py](../../experiments/hawaii_within_group_join_check.py) was written from scratch directly from the frozen plan without importing or sharing code with the primary scorer. It uses an independent IRLS ship-track solver, direct time-domain autocorrelation (no FFT) on 12 raw FLAC codas across legs, brute-force pair enumeration, coordinate-search Cox optimization (no Newton-Raphson), and an independent RNG seed (`99991`) for the cyclic-shift null:

- **Direct time-domain raw audio spot-check (12 reliable codas across legs):** `max |IPI_direct - IPI_csv| = 0.0000 ms`.
- **Exact agreement to all 4 printed decimals** on every coda count (`507` total: `350 A, 84 C, 73 D`; `233` reliable IPI), screened count (`3` echo copies), `J_05` and `J_15` raw and corrected ratios and jackknife CIs (`1.0756`, CI `0.864–1.340`), all 7 LOLO values (`0.8318` to `1.1078`), all directional IPI (`5 vs 5`, `4 vs 4`) and loudness (`14 vs 8`, `13 vs 5`) counts, and stratified Cox estimates (`455` cases, `375` events, `O = 14/20`, `E_own = 17.38/22.10`, `HR_lag = 0.7407`, `HR_lead = 0.8503`, `HR_lag / HR_lead = 0.8710`).
- **Independent cyclic shift null (`seed = 99991`, 2,000 draws):** `p_shift = 0.5072` (primary `seed = 20261222`: `p_shift = 0.5232`).

---

## Limits & what this does and does not rule out

1. **Close-bearing detector masking caveat (crucial!):** `#1090`'s click-run detector (`array_codas.py`) merges clicks within `SAME = 0.12 ms` (`~0.3°`) and rejects codas with `stray > 8` inside a `±0.5 ms` (`~1.2°`) delay box. Its `0.938` planted-coda recovery factor was calibrated for callers `≥15°` apart, NOT `<1.5°` apart. Consequently, the low `J = 0.449` at `<1.5°` and `0.766` at `1.5–4°` could partly reflect stronger overlapping-coda loss when two whales share nearly the same bearing, rather than true acoustic avoidance. However, at `4–8°` (`Δdelay ≈ 1.3–2.7 ms`, outside the `±0.5 ms` stray box), `J_05_corr = 1.370 (0.815–2.302)` still does not separate cleanly from 1.0, and the own-cycle Cox model across all distinct pairs yields `HR_lag = 0.741` and `HR_lag / HR_lead = 0.871`.
2. **One date, one Hawaiian group carrying the within-group pairs:** Almost all within-group distinct pairs come from Group A on 19 July 2017 (`33/240`, with Leg 1 supplying `24/156`). Hawaii has different clans and acoustic environments from Dominica, so this rules out a universal tag-sized (`≥1.42×`) within-group onset-joining effect under array localization on this Hawaiian encounter, not the Dominica tag pattern itself.
3. **Propagation uncertainty across ~19 km:** Even inside Group A, lateral separations of `1–4 km` add `0.6–2.6 s` of inter-whale travel time, which would push true causal replies past the `1.0 s` window for whales on opposite edges of the group (note `[1–2 s]` and `[2–3 s]` also show no excess: `0.87×` and `0.93×`).
4. **No progress-bar change:** This is a negative replication on a single Pacific encounter; `assets/progress.json` and the `README.md` discovery table stay unchanged.

---

## Next decisive test

**Close-range (`<2 km`) multi-channel array or synchronized two-tag recordings of a socializing group with a planted-overlap calibration at `<1.5°` bearing separation** (or synchronized multi-tag deployments where both wearers' own-tag clocks and non-loudness vocal identities are independently verified, as pursued in `#1182`). That closes the remaining gap between Dominica tags (`1.42–2.10×`), Dominica remote hydrophones (`#1068`: `1.11×`), and Hawaii array-localized whales (`1.08×`).

---

## Sources

- **[S08](../../SOURCES.md#s08-hawaiian-array):** NOAA Pacific Islands Fisheries Science Center, HICEAS 2017 towed-array recordings (cruise 1706, *Oscar Elton Sette*, 18–19 July 2017, 64 1-minute 6-channel FLACs pinned in [hawaii-within-group-join.sha256](../../experiments/hawaii-within-group-join.sha256)) and `DCLDE2020 DetectionData.xlsx` (`ab8d868a…`), via [far-groups-codas.csv](../../experiments/far-groups-codas.csv) (`826b24fd…`).
- **[S1090S](../../SOURCES.md#s1090s-samos-ship-track):** SAMOS research ship track (`WTEE`, *Oscar Elton Sette*, 18–19 July 2017) via [far-groups-ship.csv](../../experiments/far-groups-ship.csv) (`627dfbb7…`).
- Metadata-only schema audits (no outcomes scored): [S02](../../SOURCES.md#s02-pacific-codas), [S03](../../SOURCES.md#s03-galapagos-codas), [S28M/S782M](../../SOURCES.md#s28m-mediterranean-dialects), [S28V](../../SOURCES.md#s28v-caribbean-repertoires).
