# T-1429 · A whale's 6-second click-rate shift did not positively predict another whale's next click-rate shift on California Current vertical stereo arrays

[#1429](https://github.com/DenisSergeevitch/whales2human/pull/1429) · Stage 4 (`LISTENER`) · `@meowfield` with Google Antigravity · 2026-12-22 · Pre-registered test · [Frozen plan](../../experiments/california-rate-coupling-plan.md) · [Manifest](../../experiments/california-rate-coupling-manifest.tsv) · [Primary scorer](../../experiments/california_rate_coupling.py) · [Independent checker](../../experiments/california_rate_coupling_check.py) · [Derived table](../../experiments/california-rate-coupling-rows.tsv) · [Archive SHA-256](../../experiments/california-rate-coupling-archives.sha256) · [Offline replay](../../experiments/california_rate_coupling_replay_table.py)

**Overall verdict: `FAIL` (not supported).** Across `64` streamed 2-channel vertical-stereo FLAC recordings (`2.79 GB`, `27` calendar dates across `PASCAL 2016` [S285P](../../SOURCES.md#s285p-pascal-recordings) and `CCES 2018` [S279A](../../SOURCES.md#s279a-california-current-audio)), a vertically separated click train `A`'s recent 6-second log click-rate shift `u_A(t0)` did **not** positively predict a second vertically separated train `B`'s post-guard (`[t0 + 1.0, t0 + 7.0) s`) log click-rate shift beyond `B`'s own prior pace persistence, broadband noise-floor slope, `999` within-file circular time-shift permutations, and a reverse-time placebo. No discovery changed and the progress bar stays unchanged.

- **`P1_UNTOUCHED` (4 scored strictly untouched dates, 490 windows, 18 ordered pairs; `< 5` dates -> `INCONCLUSIVE` underpowered per frozen plan):** `Δ_r = −0.0619` (`95%` Student-t CI `[−0.1670, +0.0432]`, `p_shift = 0.4910`, `p_date = 0.1575`), `LODO MSE_gain = +0.00794` (`1.05054 → 1.04260`, negative-slope fit on 4 dates), reverse-time placebo **`Δ_rev = +0.0714`** (`p_fwd_rev = 0.1030`), secondary `A_BURST` contrast `−0.1065` (`4` dates).
- **`P2_DISJOINT_DENSE` (7 scored file-disjoint high-density dates across `CCES 2018` [5 d] and `PASCAL 2016` [2 d], 3,518 windows, 130 ordered pairs -> `FAIL`):** `Δ_r = −0.0230` (`95%` Student-t CI `[−0.1189, +0.0728]`, `p_shift = 0.7000`, `p_date = 0.5776`), `LODO MSE_gain = −0.00050` (`1.02144 → 1.02193`, loses to recipient persistence `M0`), reverse-time placebo **`Δ_rev = +0.0202`** (`p_fwd_rev = 0.0484`, opposite direction from the predicted `Δ_fwd > Δ_rev`), secondary `A_BURST` contrast `−0.1611` (`7` dates).
- **`+1.037 s` channel-shift decoy control (all 64 FLACs):** Matched stereo clicks fell **`16,212 → 1,701` (`89.51%` collapse)**, yielding **`0` decoy tracks and `0` decoy eligible pairs on all `64/64` files**. We disclose explicitly that `89.51%` is below the frozen `98%` numeric click-collapse threshold because dense multi-whale choruses produce ~10% chance coincidences inside `±7 ms` (for example, `1,887 → 205` on `2016-09-09`), even though zero coherent tracks or pairs survive.

## Pre-registration and archive survey

Plan commit `51eec8e10` froze [california-rate-coupling-plan.md](../../experiments/california-rate-coupling-plan.md) and [california_rate_coupling.py](../../experiments/california_rate_coupling.py) before downloading any held-out audio; PR [#1429](https://github.com/DenisSergeevitch/whales2human/pull/1429) was opened as a draft to claim Track `T-1429`. Two pure mechanical fixes preceded any scored outcome and are disclosed openly:
1. Commit `000bce82a` restored the exact 64-file [manifest](../../experiments/california-rate-coupling-manifest.tsv) after an in-place CRLF-to-LF shell one-liner truncated it to `0` bytes prior to any download.
2. Commit `54fddb842` replaced an exact-divisible `reshape` in the decimated clipping mask with padding (`(-len) % step`) after file #4 (`sr = 288 kHz`) raised `ValueError` during preprocessing (`0` pairs had been scored in files 1–3). Zero scientific thresholds, windows, filters, or verdict gates changed.

Why `S279A` + `S285P`: [SMBARC](../../SOURCES.md#smbarc-mbarc-flip-raw-audio) was retired in `T-1207` (timing violations and `0` confirmed sperm whale encounters in `196.76 s`), [S2BM](../../SOURCES.md#s2bm-bombyx) has only two short supplementary WAVs from one encounter, [S365O](../../SOURCES.md#s365o-azores-arrival-angles) holds PDF figures only, [S744A](../../SOURCES.md#s744a-azores-click-trains) is a single tagged whale, and [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) has already been extensively mined across `T-1060`, `T-1152`, open `#1255`, and open `#1302`. In contrast, `S279A` (`CCES 2018`, `47,235` unused GCS FLACs) and `S285P` (`PASCAL 2016`, `51,857` unused GCS FLACs) provide openly downloadable `192–576 kHz` 2-channel vertical-stereo drifter audio (`~23–58 MB` per 120 s FLAC, streamed one file at a time with `< 65 MB` peak disk). All `585` filenames appearing in `shared-drift.sha256`, `shared-repeat.sha256`, `late-arrivals.sha256`, `late-cces.sha256`, `beam-cces.sha256`, and open PR manifests `#279`, `#285`, and `#410` were excluded; `P1_UNTOUCHED` additionally excluded every calendar date appearing in those manifests.

## Funnel and coverage

| Panel | Files | Dates | Files w/ clicks | Files w/ ≥2 tracks | Files w/ eligible pairs | Real clicks | Decoy clicks | Real / decoy tracks | Vetoed pairs | Ordered pairs | Windows | `A_BURST` / ord / `rapid≥2` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P1_UNTOUCHED` | 36 | 12 | 29 | 12 | 6 | 7,389 | 625 | 43 / 0 | 24 | 18 | 490 | 196 / 150 / 146 |
| `P2_DISJOINT_DENSE` | 28 | 15 | 24 | 16 | 10 | 8,823 | 1,076 | 74 / 0 | 96 | 130 | 3,518 | 1,536 / 1,203 / 1,130 |
| **Total** | **64** | **27** | **53** | **28** | **16** | **16,212** | **1,701** | **117 / 0** | **120** | **148** | **4,008** | **1,732 / 1,353 / 1,276** |

Dates with `0` eligible pairs (kept visible, no replacement):
- `P1_UNTOUCHED` (`8/12` unscored): `2016-08-28`, `2016-09-02`, `2016-09-03`, `2018-08-19`, `2018-09-17`, `2018-10-07`, `2018-11-01`, `2018-11-08`.
- `P2_DISJOINT_DENSE` (`8/15` unscored): `2016-09-04`, `2016-09-10`, `2016-09-14`, `2016-09-25`, `2016-09-28`, `2018-08-10`, `2018-08-18`, `2018-11-14`.

Full per-file click, track, veto, pair, and decoy counts live in [california-rate-coupling-files.tsv](../../experiments/california-rate-coupling-files.tsv), and all `64` 64-character SHA-256 archive checksums live in [california-rate-coupling-archives.sha256](../../experiments/california-rate-coupling-archives.sha256).

## Date-level results

| Panel | Date (UTC) | Windows | `A_BURST` / ord | `r_obs` | `r_shift_eq` | `Δ_d` (fwd) | `Δ_rev_d` | `LODO M0` | `LODO M1` | Burst diff |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P1_UNTOUCHED` | `2018-09-28` | 306 | 124 / 108 | −0.0467 | +0.0151 | −0.0618 | −0.0386 | 0.84272 | 0.83462 | +0.1639 |
| `P1_UNTOUCHED` | `2018-09-29` | 46 | 19 / 14 | −0.1188 | −0.0256 | −0.0932 | +0.1889 | 0.90261 | 0.91398 | +0.6525 |
| `P1_UNTOUCHED` | `2018-10-04` | 70 | 38 / 14 | +0.0184 | −0.0115 | +0.0299 | +0.0961 | 1.43460 | 1.41208 | −0.4450 |
| `P1_UNTOUCHED` | `2018-11-02` | 68 | 15 / 14 | −0.1486 | −0.0260 | −0.1226 | +0.0394 | 1.02224 | 1.00972 | −0.7972 |
| `P2_DISJOINT_DENSE` | `2016-09-09` | 2,092 | 1,112 / 830 | +0.0030 | −0.0007 | +0.0037 | +0.0429 | 0.86323 | 0.86339 | +0.0369 |
| `P2_DISJOINT_DENSE` | `2016-09-27` | 64 | 29 / 11 | +0.1290 | −0.0220 | +0.1509 | +0.1119 | 1.56205 | 1.56276 | +0.0393 |
| `P2_DISJOINT_DENSE` | `2018-08-01` | 78 | 12 / 23 | −0.1389 | −0.0292 | −0.1097 | −0.0587 | 1.17731 | 1.17742 | −0.6627 |
| `P2_DISJOINT_DENSE` | `2018-10-19` | 74 | 47 / 36 | −0.1657 | +0.0082 | −0.1739 | −0.1348 | 0.66069 | 0.66196 | −0.0004 |
| `P2_DISJOINT_DENSE` | `2018-11-10` | 934 | 229 / 245 | −0.0376 | +0.0071 | −0.0447 | −0.0235 | 0.78626 | 0.78621 | +0.0114 |
| `P2_DISJOINT_DENSE` | `2018-11-12` | 102 | 31 / 18 | +0.0090 | +0.0249 | −0.0159 | +0.0816 | 0.86343 | 0.86357 | −0.6220 |
| `P2_DISJOINT_DENSE` | `2018-11-20` | 174 | 76 / 40 | +0.0264 | −0.0018 | +0.0282 | +0.1219 | 1.23709 | 1.23824 | +0.0696 |

## Subgroups and sensitivities (descriptive, no vote)

| Subset | Dates | Windows | `r_obs` | `Δ_r` (`95%` t-CI) | `p_shift` | `p_date` | `LODO gain` | `Δ_rev` | `p_fwd_rev` | Burst diff |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P1_UNTOUCHED` (frozen) | 4 | 490 | −0.0739 | −0.0619 (`[−0.1670, +0.0432]`) | 0.4910 | 0.1575 | +0.00794 | +0.0714 | 0.1030 | −0.1065 |
| `P2_DISJOINT_DENSE` (frozen) | 7 | 3,518 | −0.0250 | −0.0230 (`[−0.1189, +0.0728]`) | 0.7000 | 0.5776 | −0.00050 | +0.0202 | 0.0484 | −0.1611 |
| `ALL_POOLED` | 11 | 4,008 | −0.0428 | −0.0356 (`[−0.0979, +0.0268]`) | 0.4930 | 0.2325 | −0.00059 | +0.0346 | 0.0275 | −0.1412 |
| `CCES_2018` | 9 | 1,852 | −0.0669 | −0.0609 (`[−0.1171, −0.0047]`) | 0.2240 | 0.0371 | −0.00039 | +0.0288 | 0.0122 | −0.1811 |
| `PASCAL_2016` | 2 | 2,156 | +0.0660 | +0.0965 (`[−1.0944, +1.2874]`) | 0.4140 | 0.4908 | −0.05709 | +0.0715 | 0.7650 | +0.0381 |
| `SM3_ONLY` | 6 | 3,450 | −0.0199 | −0.0167 (`[−0.0745, +0.0410]`) | 0.7300 | 0.4897 | −0.00089 | +0.0428 | 0.0051 | −0.2686 |
| `SOUNDTRAP_ONLY` | 5 | 558 | −0.0702 | −0.0574 (`[−0.2200, +0.1051]`) | 0.5800 | 0.3823 | −0.00998 | +0.0304 | 0.2211 | +0.0116 |
| `SEP_GE_1p5MS` | 7 | 2,018 | −0.0648 | −0.0823 (`[−0.1652, +0.0007]`) | 0.2070 | 0.0514 | −0.00093 | −0.0329 | 0.0773 | −0.1373 |
| `P1_UNTOUCHED` (`+3 s` guard) | 4 | 484 | −0.0468 | −0.0386 (`[−0.2315, +0.1543]`) | 0.6890 | 0.5693 | +0.00056 | +0.1148 | 0.0732 | −0.0473 |
| `P2_DISJOINT_DENSE` (`+3 s` guard) | 7 | 3,436 | −0.0130 | −0.0159 (`[−0.0594, +0.0277]`) | 0.7940 | 0.4070 | −0.00036 | +0.0393 | 0.0169 | −0.0352 |

In both `P2_DISJOINT_DENSE` and `ALL_POOLED`, raising the vertical separation threshold to `≥ 1.5 ms` moved `Δ_r` further negative (`−0.0823`) and flipped the single positive small date (`2016-09-27`, `n = 64` → `32`) from `+0.1509` to **`−0.1481`**. The two densest dates in the entire study (`2016-09-09`, `2,092` windows; `2018-11-10`, `934` windows) yielded `Δ_d = +0.0037` and `−0.0447` respectively, both consistent with zero under the circular-shift null.

## Independent verification and offline replay

1. **Offline table replay (`2.32 s`, zero downloads):** `california_rate_coupling_replay_table.py` reads only [california-rate-coupling-rows.tsv](../../experiments/california-rate-coupling-rows.tsv) and verifies all `64` 64-character checksums in [california-rate-coupling-archives.sha256](../../experiments/california-rate-coupling-archives.sha256). It reproduces `r_obs` (`P1 −0.073924`, `P2 −0.024964`, `ALL −0.042768`), `LODO MSE_gain` (`P1 +0.007943`, `P2 −0.000497`, `ALL −0.000586`), and `burst_diff` (`−0.1065`, `−0.1611`, `−0.1412`) to rounding precision. Note that its fast row-level `uA` circular shift (`row_shift_Δ`: `P1 −0.0699, p = 0.351`; `P2 +0.0001, p = 0.997`; `ALL −0.0261, p = 0.479`) is a table-only diagnostic distinct from the full click-timestamp circular shift in the primary scorer.
2. **Independent zero-shared-code checker ([california_rate_coupling_check.py](../../experiments/california_rate_coupling_check.py)):** Uses FFT raised-cosine bandpass (vs Butterworth `sosfiltfilt`), FFT cross-correlation (vs `scipy.signal.correlate`), greedy NMS peak picking (vs `find_peaks`), and pure-NumPy normal-equations/pseudo-inverse regression (zero `scipy` imports).
   - **6-file raw-audio FFT-detector audit:** `6/6` SHA-256 hashes verified; `0` decoy tracks on all `6/6` files (`clicks`: `0` vs `0`, `1,021` vs `998`, `231` vs `230`, `0` vs `2`, `56` vs `88`, `708` vs `624`; `tracks`/`pairs` exact on `5/6` files and `6/6` vs `8/12` in the densest chorus `SM3-3_0_1_20181120_015600.flac`, reflecting expected boundary sensitivity between FFT and Butterworth filtering).
   - **Full statistical replay (`--verify-stats`):** Both panels matched to `< 1e-4` (rounding from 3-decimal `noise_db` and 5-decimal click times in `pairs_compact.jsonl`): `P1_UNTOUCHED` (`dates 4/4`, `win 490/490`, `r_obs −0.073948` vs `−0.073924`, `Δ_r −0.061946` vs `−0.061925`, `LODO_gain +0.007942` vs `+0.007943`, `Δ_rev +0.071449` vs `+0.071448`) and `P2_DISJOINT_DENSE` (`dates 7/7`, `win 3,518/3,518`, `r_obs −0.024965` vs `−0.024964`, `Δ_r −0.023050` vs `−0.023045`, `LODO_gain −0.000497` vs `−0.000497`, `Δ_rev +0.020159` vs `+0.020162`).

## Limits and what we do not claim

- **No negative biological effect is claimed:** Although point estimates of `Δ_r` are mildly negative (`−0.023` to `−0.082`) and `Δ_rev` mildly positive (`+0.020` to `+0.071`, with paired-date `p_fwd_rev = 0.0484` on `P2`, `0.0122` on `CCES_2018`, and `0.0051` on `SM3_ONLY`), every single panel and subgroup fails the within-file circular-shift null (`p_shift = 0.2070–0.7940`). We do not attribute the small forward-vs-reverse sign gap to acoustic masking, turn-taking, or avoidance without testing those mechanisms directly.
- **2-channel vertical array limits:** Vertical elevation delay `tau` provides no azimuth, no range, no acoustic travel time between whales, no individual/species verification beyond band/spacing filters, and cannot prove that `B` heard `A`.
- **Short 120 s duty-cycled clips:** Longer continuous multi-channel recordings with true 3D/calibrated localization, verified direct paths, and prey/noise monitoring remain necessary to rule out weaker (`|r| < 0.05`) or slower (`> 10 s`) rate coupling.
- **No overlap with Dominica:** These results come exclusively from the Eastern North Pacific (`PASCAL 2016` and `CCES 2018`) and complement the negative foraging-click coupling results from Atlantic `ADEON` landers (`T-1060`, `T-1152`, open `#1255`).
