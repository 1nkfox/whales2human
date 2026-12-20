# T-345 - Depth transition of S58B coda vowels (a/i) and S82R ship-noise (URN) confounding audit

**Status.** Exploratory measurement, confounding, and data-integrity audit (no discovery in [README.md](../../README.md) changed).

- **Owner:** `@antonakulov`
- **Agents and independent verification:** Gemini 4 Neon (Antigravity) wrote the analysis and report; OpenAI Codex (`gpt-6.3-astra`) independently recomputed every headline metric directly from the raw `Results.xlsx`, `codasp_w_urn.csv`, `S58B` `codamd.csv`, and `S06` files and audited coda-type confounding (`1+1+3`), date-clustered `M3` sensitivity, `BOTH_1` dual-focal separation (`51` vs `50`), `AIS_Data` framing, and exact shared-coda timestamps.
- **Plan:** [experiments/ship-noise-vowel-depth-plan.md](../../experiments/ship-noise-vowel-depth-plan.md)
- **Replay script:** [experiments/ship_noise_vowel_audit.py](../../experiments/ship_noise_vowel_audit.py)
- **Sources:** [S82R](../../SOURCES.md#s82r-recording-identifiers) (`Results.xlsx`, SHA-256 `eafc86ec...`, and `codasp_w_urn.csv`, SHA-256 `7da160c7...`), [S58B](../../SOURCES.md#s58b-spectral-labels) (`codamd.csv`, SHA-256 `e3fc6b40...`; `1,375/1,375` exact `codanum`, `handv`, `codatype`, and `Duration` parity with `codasp_w_urn.csv`), and [S06](../../SOURCES.md#s06-depth-and-posture) v2 (23 matched DTAG `.mat` files, reading exact per-file `fs` including the `12.5 Hz` tags audited in [#295](https://github.com/DenisSergeevitch/whales2human/pull/295)).
- **Related tracks:** Directly informs [T-58](spectral-entry.md), [T-82](../failed/later-repertoire.md), [#244](https://github.com/DenisSergeevitch/whales2human/pull/244), [#293](https://github.com/DenisSergeevitch/whales2human/pull/293), and [#295](https://github.com/DenisSergeevitch/whales2human/pull/295).

## One-sentence takeaway

Across the `1,375` Dominica focal codas shared by `S58B` and `S82R`, the `a`/`i` coda-vowel distinction transitions strongly with whale depth even strictly within the single `1+1+3` coda type (`35.5%` shallow `< 20 m` to `95.4%` deep `>= 40 m`, `p = 5.49e-53`; `78.4%` pooled / `83.4%` equal-date leave-one-date-out accuracy from depth alone), which heavily confounds unadjusted `S82R` ship-noise (`URN`) contrasts (`URN = 1` occurs 5.2x deeper and 4.3x faster vertically, `p = 1.75e-36`) while leaving any small residual within-tag `URN` effect on manual labels unresolved across clustering schemes (`bout-boot p = 0.132` vs `date-boot p = 0.012`; automatic labels null throughout, `p = 0.238-0.288`).

## 1. Primary finding: robust depth transition of `S58B` `a`/`i` coda vowels (including strictly within `1+1+3`)

Joining `codasp_w_urn.csv` (`1,375/1,375` exact parity with `S58B` `codamd.csv`) to `S06` DTAG pressure `p` and vertical velocity `dp/dt` (`n = 1,114` rows with manual `handv` in `{a, i}` and `URN` in `{0, 1}`):

- **`a`-codas (`n = 725`):** median depth **`82.4 m`**, median `abs(dp/dt) = 0.930 m/s`.
- **`i`-codas (`n = 389`):** median depth **`6.8 m`**, median `abs(dp/dt) = 0.164 m/s`.
- **Separation and out-of-sample generalization:** Mann-Whitney `p = 5.01e-101` (depth) and `p = 2.95e-47` (`abs(dp/dt)`). A single-predictor logistic model using only `log(1 + depth/10)` achieves **`83.7%`** in-sample accuracy and **`78.4%` pooled (`83.4%` equal-date mean)** leave-one-date-out (LODO) out-of-sample accuracy on `handv` (`77.6%` pooled / `81.2%` equal-date on `autovbycoda`).
- **Not driven by coda-type switching (`1+1+3` only):** Restricting strictly to the single `1+1+3` coda type preserves the full transition (`< 20 m` vs `>= 40 m`):

| Subset (strictly `1+1+3` codas) | Shallow (`< 20 m`) `% a` | Deep (`>= 40 m`) `% a` | Fisher `p` |
| --- | --- | --- | --- |
| All `1+1+3` (`URN` in `{0, 1}`) | `169 / 476` (`35.5%`) | `188 / 197` (`95.4%`) | `5.49e-53` |
| Quiet `1+1+3` only (`URN = 0`) | `143 / 405` (`35.3%`) | `115 / 121` (`95.0%`) | `4.59e-35` |
| Excluding dual-focal `BOTH_1` calls | `157 / 459` (`34.2%`) | `176 / 185` (`95.1%`) | `1.81e-51` |

Every qualifying tag with `>= 5` shallow and `>= 5` deep `1+1+3` codas shifts toward `a` at depth (`5 / 5` tags). (`5R1` and `5R3` have too few shallow observations for a standalone split.)

- **Symmetric on descent, ascent, and level swimming** (consistent with depth/pressure rather than dive-start context alone, though the exact physiological mechanism is not proven by observational data):

| Vertical phase (`S06` `dp/dt`) | Shallow (`< 20 m`) `% a` | Deep (`>= 40 m`) `% a` |
| --- | --- | --- |
| Descending (`dp/dt > +0.3 m/s`) | `13 / 49` (`26.5%`) | `356 / 376` (`94.7%`) |
| Ascending (`dp/dt < -0.3 m/s`) | `12 / 53` (`22.6%`) | `114 / 118` (`96.6%`) |
| Level (`abs(dp/dt) <= 0.3 m/s`) | `169 / 445` (`38.0%`) | `32 / 34` (`94.1%`) |

- **Within-tag transitions (`< 20 m` vs `>= 40 m`, `>= 5` codas each):** **`8 / 8` tags (`6` named whales: ATWOOD, FORK, LAIUS, PINCHY, SOPH, TBB)** shift toward `a` at depth overall (`7 / 7` tags strictly under `URN = 0`; `7 / 7` tags excluding dual-focal `BOTH_1` calls; `6 / 6` excluding `BOTH_1` under `URN = 0`):

| Tag (Whale) | `< 20 m` (`% a`) | `>= 40 m` (`% a`) | Shift |
| --- | --- | --- | --- |
| `sw061b` (ATWOOD) | `5 / 145` (`3.4%`) | `194 / 197` (`98.5%`) | `+95.0 pp` (`URN=0`: `0.9% -> 98.5%`) |
| `sw085a` (FORK) | `94 / 158` (`59.5%`) | `22 / 22` (`100.0%`) | `+40.5 pp` |
| `sw090a` (PINCHY) | `40 / 102` (`39.2%`) | `36 / 36` (`100.0%`) | `+60.8 pp` |
| `sw090b` (FORK) | `4 / 14` (`28.6%`) | `17 / 17` (`100.0%`) | `+71.4 pp` |
| `sw091a` (TBB) | `0 / 8` (`0.0%`) | `28 / 41` (`68.3%`) | `+68.3 pp` |
| `sw100b` (SOPH) | `0 / 14` (`0.0%`) | `14 / 14` (`100.0%`) | `+100.0 pp` |
| `sw119b` (TBB) | `16 / 24` (`66.7%`) | `29 / 29` (`100.0%`) | `+33.3 pp` |
| `sw134a` (LAIUS, `12.5 Hz` S06) | `3 / 9` (`33.3%`) | `5 / 5` (`100.0%`) | `+66.7 pp` |

- **Counterexamples preserved:** Out of `528` codas at `>= 40 m`, `26` (`4.9%`) are labeled `i`, concentrated in `sw091a` bout 13 (`10/26`, `URN = 0`), followed by `sw106a` bout 7 (`4`), `sw091a` bout 6 (`3`), `sw061b` bout 11 (`2`), and `sw100a` bout 4 (`2`).

## 2. Sensitivity audit of `S82R` `URN` labels: depth/speed confounding and model dependence

Across all `1,398` labeled focal codas joined to `S06`, `URN = 1` codas occur **5.2x deeper** and **4.3x faster vertically** than `URN = 0` codas (raising hydrodynamic flow-noise and deep-dive confounding risks):

- `URN = 0` (`n = 922`): median depth **`15.9 m`**, median `abs(dp/dt)` **`0.253 m/s`**.
- `URN = 1` (`n = 476`): median depth **`82.7 m`**, median `abs(dp/dt)` **`1.077 m/s`**.
- Mann-Whitney `p = 1.57e-20` (depth), **`p = 1.75e-36`** (`abs(dp/dt)`), and `p = 1.075e-13` (unadjusted coda duration).

### Stratified contrasts (`handv`)

| Stratum | `URN = 0` (`% a`) | `URN = 1` (`% a`) | Diff | Fisher `p` |
| --- | --- | --- | --- | --- |
| Unadjusted (all `n = 1,114`) | `442 / 758` (`58.3%`) | `283 / 356` (`79.5%`) | `+21.2 pp` | `1.71e-12` |
| Shallow (`< 25 m`) | `174 / 468` (`37.2%`) | `29 / 93` (`31.2%`) | `-6.0 pp` | `0.290` |
| Mid (`25-100 m`) | `105 / 111` (`94.6%`) | `116 / 119` (`97.5%`) | `+2.9 pp` | `0.320` |
| Deep (`>= 100 m`) | `163 / 179` (`91.1%`) | `138 / 144` (`95.8%`) | `+4.8 pp` | `0.120` |
| Slow (`abs(dp/dt) < 0.4 m/s`) | `206 / 476` (`43.3%`) | `28 / 78` (`35.9%`) | `-7.4 pp` | `0.266` |
| Fast (`abs(dp/dt) >= 0.8 m/s`) | `176 / 198` (`88.9%`) | `230 / 249` (`92.4%`) | `+3.5 pp` | `0.248` |

In finer bins, `0-10 m` (`19.3%` vs `23.5%`), `10-20 m` (`58.3%` vs `42.1%`), `20-40 m` (`70.8%` vs `80.0%`), `40-80 m` (`98.6%` vs `98.4%`), and `80-150 m` (`98.3%` vs `93.9%`) show no consistent `URN = 1` increase; `150-400 m` shows a difference (`73/87 = 83.9%` vs `88/90 = 97.8%`, Fisher `p = 0.00129`) that drops to `p = 0.1483` once the single outlier bout `sw091a` bout 13 is excluded. At the pure-bout level (`80` `URN = 0` vs `46` `URN = 1` bouts), the unadjusted difference (`p = 1.79e-04`) is null in both shallow (`< 25 m`, `p = 0.616`) and deep (`>= 25 m`, `p = 0.836`) bouts.

### Multivariable logistic models and cluster bootstraps (`1,000` replicates)

| Model | Target | Point `beta_URN` (naive `p`) | Date-cluster bootstrap 95% CI (`p_boot`) | Bout-cluster bootstrap 95% CI (`p_boot`) |
| --- | --- | --- | --- | --- |
| M1: `URN` only | `handv` (`n = 1,114`) | `+1.019` (`1.27e-11`) | — | — |
| M2: `URN + log_depth + abs(dp/dt)` | `handv` | `-0.040` (`0.844`) | `[-0.730, +1.369]` (`0.888`) | `[-0.990, +0.961]` (`0.998`) |
| M3: M2 + `depth` + `dp/dt` + Tag FE | `handv` | `+0.828` (`0.0013`) | **`[+0.222, +1.713]` (`0.012`)** | **`[-0.226, +2.058]` (`0.132`)** |
| M3 (excl. `BOTH_1`) | `handv` | — | `[+0.180, +1.598]` (`0.010`) | — |
| M3 (1 tag per date) | `handv` | — | `[+0.164, +1.582]` (`0.012`) | — |
| M1: `URN` only | `autovbycoda` (`n = 1,054`) | `+0.872` (`2.77e-08`) | — | — |
| M2: `URN + log_depth + abs(dp/dt)` | `autovbycoda` | `+0.168` (`0.380`) | — | — |
| M3: M2 + `depth` + `dp/dt` + Tag FE | `autovbycoda` | `+0.455` (`0.090`) | `[-0.282, +1.558]` (`0.238`) | `[-0.379, +1.850]` (`0.288`) |

**Honest reading:** Pooled depth adjustment (`M2`), pure-bout strata, and automatic vowels (`autovbycoda`) across all models (`M2`, `M3` date-boot, `M3` bout-boot) show no reliable `URN` effect, whereas manual `handv` `M3` with tag fixed effects is **sensitive to the clustering unit** (`p = 0.012` clustering by 12 dates vs `p = 0.132` clustering by 137 bouts). Thus, while unadjusted `S82R` comparisons are severely confounded by depth and vertical speed, whether a small residual within-whale `URN` effect exists on manual labels remains **unresolved** on these 12 dates.

### Coda duration and next recorded non-focal coda

- **Duration by exact `codatype` and depth:** Unadjusted duration across `1,398` focal codas differs strongly (`p = 1.075e-13`), largely from shallow `1+1+3` vs deep `5R1` mix. Within `1+1+3` overall (`n = 813`), `1.1412 s` vs `1.1399 s` (`p = 0.199`; shallow `< 25 m`: `1.1417 s` vs `1.1509 s`, `p = 0.980`), while deep `1+1+3` (`>= 25 m`) shows `1.1360 s` vs `1.0908 s` (`p = 0.0275`). Deep `5R1` shows `0.3284 s` vs `0.3245 s` (`-3.9 ms`, `p = 0.00323`; all `5R1` `p = 0.0045`), and `5R3` shows `p = 0.340` (`deep p = 0.519`).
- **Next recorded non-focal coda within `5 s`:** Across `1,398` focal calls, `807` have a subsequent non-focal coda within `5 s` (`335` begin before the focal coda ends, so these include overlaps rather than strictly completed replies). Neither onset-based nor strictly post-offset incidence differs by `URN` within depth strata (post-offset shallow `p = 0.852`, deep `p = 0.493`).

## 3. Simultaneous two-tag `URN` audit: separating `BOTH_1` identical codas from distinct co-occurring calls

Aligning simultaneous Dominica paired tags (`sw119a/b`, `sw078a/c`, `sw090a/b`, `sw091a/b`) via acoustic shared-coda offsets (`#295`) yields `101` nearest-neighbor focal pairs within `<= 15 s` (mapping to `85` unique Tag-B rows). Crucially, exact `<= 2 ms` ICI matching splits these into two distinct subsets:

| Subset (window `<= 15 s`) | `n` pairs | `(0,0)` | `(0,1)` | `(1,0)` | `(1,1)` | Disagreement | Cohen's `kappa` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All focal pairs within `15 s` | `101` | `19` | `29` | `11` | `42` | `40 / 101` (`39.6%`) | `+0.192` |
| Identical shared coda (`BOTH_1`, `<= 2 ms` ICI) | `51` | `19` | `3` | `3` | `26` | **`6 / 51` (`11.8%`)** | **`+0.764`** |
| Distinct focal calls within `15 s` | `50` | `0` | `26` | `8` | `16` | **`34 / 50` (`68.0%`)** | **`-0.206`** |

On the `51` identical codas credited as focal to both tags (`BOTH_1`: `37` on `sw119`, `8` on `sw090`, `6` on `sw091`), both tags usually agree on `URN` (`45/51`, `kappa = +0.764`). On the `50` distinct near-simultaneous focal calls emitted by the two neighboring whales within `15 s`, disagreement rises to `34/50` (`68.0%`), driven strongly by `sw091a/sw091b`, where `sw091b` carries constant `URN = 1` on all `36` matched rows (`17/36` disagree, `kappa = 0.000`).

## 4. `TagOnTime` 1-hour discrepancies, `#NUM!` cells, and public `AIS_Data` coverage

Comparing wall-clock `TagOnTime` differences in `Results.xlsx` against acoustic shared-coda offsets (`#295`):

| Date | Pair | Acoustic offset | `TagOnTime` diff | Discrepancy |
| --- | --- | --- | --- | --- |
| `2014-04-29` | `sw119a/sw119b` | `-1,870.2 s` | `-1,870.0 s` | `+0.2 s` |
| `2015-03-19` | `sw078a/sw078c` | `-2,466.8 s` | `-6,066.0 s` | **`-3,599.2 s` (`-1.000 h`)** |
| `2015-03-31` | `sw090a/sw090b` | `-1,449.7 s` | `+2,150.0 s` | **`+3,599.7 s` (`+1.000 h`)** |
| `2015-04-01` | `sw091a/sw091b` | `-2,000.2 s` | `-2,010.0 s` | `-9.8 s` |
| `2016-05-12` | `sw133a/sw133b` | `-109.2 s` | `sw133a` missing | `NA` (`31` `URN = '-'`) |

- **Confirmed shared-coda 1-hour proof:** On `sw090a/sw090b`, confirmed identical shared coda `codaNUM2018 = 6998` (`sw090a`, `1.2044 s`) and `7284` (`sw090b`, `1.2043 s`, `max abs(dICI) = 0.025 ms`) are stamped **`10:25:09`** and **`09:25:09`** in `Tag on + TsTo` (an exact 1-hour wall-clock discrepancy; timezone/DST mismatch is a plausible hypothesis, not established here).
- `sw090a` also contains `17` `#NUM!` formula errors in `Tag on + TsTo`.
- **Public `AIS_Data` table limitation:** In the published `codasp_w_urn.csv` release, `AIS_Data` (`0`: `388`, `1`: `306`, `1*`: `11`) is populated only on `URN = 0` rows, while all `471` `URN = 1` rows carry `-1`. (Diamant et al. 2026 describe combining acoustic and AIS observations in their study, so this documents a limitation of the public CSV release rather than proving absence of internal AIS matches.) Within the populated `AIS_Data` subset, `AIS = 1` shows no overall `a`-vowel shift (`54.5%` vs `59.3%`, `p = 0.262`), and the shallow (`< 25 m`) difference (`47.6%` vs `22.1%`, `-25.5 pp`, `p = 1.33e-07`) reverses to null once `sw061b` is excluded (`51.1%` vs `57.1%`, `+6.1 pp`, `p = 0.464`).

## Exact replay command

```sh
python3 -I experiments/ship_noise_vowel_audit.py \
  --results-xlsx "$D/S82R/Results.xlsx" \
  --codasp-urn "$D/S82R/codasp_w_urn.csv" \
  --s06 "$D/S06" \
  --s58b "$D/S58B/codamd.csv" \
  --boot-reps 1000
```

## Next test

1. **For spectral/vowel tracks (`T-58`, `#244`, `#293`):** Control tightly for continuous depth (`log(1 + depth/10)`) and exclude `BOTH_1` dual-focal duplicates whenever testing `a`/`i` spectral labels as communicative cues.
2. **For ship-noise studies (`S82R`):** Resolve the `1-hour` `TagOnTime` offsets before AIS matching, publish AIS coverage on `URN = 1` rows, and measure ambient noise on stationary or depth/speed-matched multi-tag sensors to separate passing ships from hydrodynamic flow noise.
