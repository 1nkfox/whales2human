# T-1416 · Distinct non-wearer callers before descent (Bousquet et al. 2011 quorum test)

**Verdict: Inconclusive (low power, exploratory, reused dates).** Conditioning on coda-active pre-decision shallow windows (`depth < 20 m`, at least two clean non-wearer codas with valid pulse intervals in the trailing `300 s`, spaced `>= 60 s`), counting *distinct* non-wearer voices `V_ipi` (clustered by exact `0.10 ms` IPI tolerance, excluding wearer-like IPIs) did **not** improve out-of-sample forecasting of deep-dive onset (`20 → >= 300 m` within `900 s`) beyond total coda count/rate and wearer kinematics (`depth`, vertical speed, `pitch`, `roll`, time since last `>= 100 m`). Across **92 shallow anchors on 8 dates** (`7` informative dates with both `V_ipi = 1` and `V_ipi >= 2`; `38` dives), leave-one-date-out log-loss changed from `0.86445` to `0.87551` (`ΔLL = −0.01106`, date-bootstrap 95% CI `−0.08091` to `+0.05442`), and the fitted slope for `log2(V_ipi)` was **negative in 8 of 8 folds** (weak-ridge OR `0.465`, CR1 date-clustered 95% CI `0.158–1.368`). Across **all depths (`n = 189`, `14` dates)**, where the baseline was well calibrated (`AUC = 0.720`, `LL = 0.42706`), the departure-quorum prediction **failed** (`ΔLL = −0.01891`, CI `−0.04637` to `−0.00259`, within-tag IPI shift `p = 0.9950`).

[Frozen plan (commit `79e6c76a5`, before reading any S06 `.mat` file)](../../experiments/quorum-descent-plan.md) · [Primary scorer](../../experiments/quorum_descent.py) · [Zero-shared-code checker](../../experiments/quorum_descent_check.py) · [Offline replay](../../experiments/quorum_descent_replay_table.py) · [Derived table](../../experiments/quorum-descent-rows.tsv) · [SHA-256 manifest](../../experiments/quorum-descent-archives.sha256) · [PR #1416](https://github.com/DenisSergeevitch/whales2human/pull/1416) · @meowfield · parent [T01](dive-intention.md) · sources [S19A](../../SOURCES.md#s19a-retagged-deployment), [S06](../../SOURCES.md#s06-depth-and-posture), [S-BQ11](../../SOURCES.md#s-bq11-quorum-calls)

## Why this does not duplicate earlier tests

| Prior work | Difference from T-1416 |
| --- | --- |
| [W02 / T-211](../failed/long-return.md) | Single-caller fast five-click opening (`<500 ms`), not a multi-caller quorum count. |
| [T-474](chorus-dive.md) | Tests `1+1+3` coda *type* with callers pooled; no caller separation, pitch, or roll. |
| [T-514](surface-chorus.md) | Binary "any non-focal call in 30 s" at wearer surface calls (186/193 = 1); no voice count. |
| [T-446](audience-identity.md) | Predicts `1+1+3` coda *type* from unverified local `Whale` labels, not dive onset from physical IPI clusters. |
| [PR #128](https://github.com/DenisSergeevitch/whales2human/pull/128) | Forward 10 s grid points vs mostly unannotated silence (161/207 stays had 0 voices; 0/21 dives vs 0.67 expected); no rate/kinematics model or session-swap/future controls. |
| [PR #155](https://github.com/DenisSergeevitch/whales2human/pull/155) | Dive-anchored 2 min window where only 2/78 dives had *any* annotated voice; no count/rate or pitch/roll model. |
| [PR #1405](https://github.com/DenisSergeevitch/whales2human/pull/1405) | Binary coda presence before 10 joint surface departures; no quorum count. |

By conditioning on `>= 2` clean non-wearer codas in `[t0 − 300 s, t0]`, T-1416 compares multi-voice windows against single-voice windows **within annotated active periods** rather than against unannotated silence. All 14 S19A/S06 dates have been examined in earlier repository studies, so this analysis is **exploratory (reused dates)**; no progress-bar check moves.

## Funnel and cohort

- S19A rows read: `3,933` (`3,919` valid gap sums, `11` recovered via T-416 `Duration`-matched positive gaps, `3` unknown end).
- `1` tag skipped before depth loading: `sw133b` (zero `Focal` labels).
- Non-wearer exclusions: `2` unknown end, `4` missing IPI, `840` within `0.10 ms` of the wearer's median focal IPI.
- Candidate coda-active anchors (`>= 2` clean non-wearer codas in trailing `300 s`, spaced `>= 60 s`): `197` (`1,225` too close, `85` `< 2` clean non-wearer codas).
- Sensor exclusions: `6` outside sensor history, `2` possible release follow-up (`t0 + 900 s > last_below_20m`).
- Scored: **`189` all-depth anchors across `14` dates** (`59` dives); **`92` shallow pre-decision anchors across `8` dates** (`38` dives, `54` non-dives, `7` informative dates).

All `23` source SHA-256 digests (`S19A` + `22` `S06` `.mat` files) matched existing repository manifests identically; see [quorum-descent-archives.sha256](../../experiments/quorum-descent-archives.sha256).

### Shallow pre-decision breakdown by date

| Date | Anchors | Dives / n | `V_ipi = 1` | `V_ipi >= 2` |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 1 | 1/1 | 0/0 | 1/1 |
| 2014-04-29 | 5 | 3/5 | 0/1 | 3/4 |
| 2015-03-02 | 22 | 6/22 | 2/2 | 4/20 |
| 2015-03-19 | 13 | 4/13 | 1/2 | 3/11 |
| 2015-03-26 | 17 | 5/17 | 0/2 | 5/15 |
| 2015-03-31 | 25 | 12/25 | 3/8 | 9/17 |
| 2015-04-01 | 3 | 3/3 | 2/2 | 1/1 |
| 2015-04-10 | 6 | 4/6 | 2/2 | 2/4 |
| **Total** | **92** | **38/92** | **10/19 (52.6%)** | **28/73 (38.4%)** |

Descriptively (not adjusted for kinematics or rate), dive onset occurred after `10/19` (`52.6%`) at `V_ipi = 1`, `15/31` (`48.4%`) at `V_ipi = 2`, `3/5` (`60.0%`) at `V_ipi = 3`, and `10/37` (`27.0%`) at `V_ipi >= 4` (median `N_nw`: `2, 2, 9, 19`). For physically simultaneous overlapping non-wearer codas (`O_overlap`, `|ΔIPI| > 0.10 ms`), shallow dives followed `3/19` (`15.8%`) overlapping windows vs `35/73` (`47.9%`) non-overlapping windows.

## Out-of-sample LODO CV and falsification controls

Models use date-equal ridge logistic regression (`λ = 5.0`), training-only standardization, and strict Leave-One-Date-Out folds keeping all tags on the same date together.

| Cohort | `n` (dates / info) | `LL(M0)` → `LL(M1)` | `ΔLL` (date-equal) | `ΔBrier` | Info dates up | Coef `> 0` folds | Verdict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Primary: shallow `< 20 m`, `Y_dive`** | 92 (8 / 7) | 0.86445 → 0.87551 | **−0.01106** | −0.00195 | 4/7 | **0/8** | **Inconclusive (low power)** |
| Secondary A: all depths, `Y_dive` | 189 (14 / 11) | 0.42706 → 0.44597 | −0.01891 | −0.00626 | 1/11 | 3/14 | **Failed (exploratory)** |
| Secondary B: not descending (`v10 < 0.5`, `pitch > −20°`) | 71 (8 / 6) | 0.91659 → 0.91782 | −0.00123 | +0.00219 | 3/6 | 0/8 | Inconclusive (low power) |
| Secondary C: shallow, `Y_long` (`>= 20 min` below `10 m`) | 92 (8 / 7) | 0.54197 → 0.53084 | +0.01113 | +0.00460 | 5/7 | **0/8** | Inconclusive (opposite sign) |
| Secondary D: shallow, 1 tag/date | 67 (6 / 5) | 0.86142 → 0.87056 | −0.00914 | −0.00177 | 3/5 | 0/6 | (descriptive) |
| Secondary E: shallow, post-skip removed | 89 (7 / 6) | 1.02497 → 1.04422 | −0.01925 | −0.00620 | 3/6 | 0/7 | (descriptive) |

* **Do not confuse negative-slope `ΔLL > 0` with quorum support.** On `Primary`, `M0_rate` (`+0.01012`), `M0_kin` (`+0.02821`), `M0_compact` (`+0.00296`), `λ = 30.0` (`+0.01432`), `V_gt272` (`+0.00881`), `O_overlap` (`+0.03914`), `V_tol15` (`+0.02877`), `V_tol20` (`+0.04851`), and Secondary C `Y_long` (`+0.01113`, OR `0.422`, CR1 95% CI `0.183–0.973`, shift `p = 0.0439`, perm `p = 0.0519`, swap `p = 0.1045`) all had **`0/8` positive folds**: more distinct voices pointed toward *fewer* imminent deep dives or long excursions, opposite to the Bousquet et al. (2011) departure-quorum hypothesis. Nine of the 12 `Y_long = 1` anchors come from just two dates (`2015-03-02`: 6, `2015-04-01`: 3; `0/25` on `2015-03-31`).
* **Primary falsification controls (`n = 92`):**
  * Leave dominant date (`2015-03-31`) out: `ΔLL = +0.03325` (still negative slope).
  * Within-tag IPI circular shift (`1,000` draws): null median `+0.01042`, p95 `+0.07753`, **`p = 0.7892`**.
  * Date × `N_nw` bin permutation (`1,000` draws): null median `−0.00315`, p95 `+0.03342`, **`p = 0.6603`**.
  * Cross-date session swap (`200` draws): null median `−0.00821`, p95 `+0.03510`, **`p = 0.5920`**.
  * **Future-quorum control (`+900..+1200 s`):** Full-sample `ΔLL = +0.10667` — nearly 10× larger than the pre-decision cue! This is a diving-coverage artifact: future non-wearer codas were present in only **`5%` (`2/38`) of `Y_dive = 1`** windows vs **`46%` (`25/54`) of `Y_dive = 0`** windows because diving whales move underwater. On the non-empty future subset (`n = 27`), `ΔLL = −0.00790`.
  * **Past-dive time-mirror placebo (`[t0 − 1200, t0 − 300)`):** `y_past = 0` on all `72` covered shallow anchors (`158` all-depth anchors), because whales near the surface rarely began a `300 m` dive `5–20 min` earlier; the mirror score is therefore undefined (`nan`).
  * **Planted-effect power (gates 1, 2, 3, 5):** `OR = 1.5: 0.24`, `OR = 2.0: 0.34`, **`OR = 3.0: 0.56`**, **`OR = 5.0: 0.80`**. Because power at `OR = 3.0` is below `80%` and the date-bootstrap CI upper bound (`+0.05442`) exceeds `+0.010`, the frozen primary verdict is `INCONCLUSIVE (LOW POWER, EXPLORATORY)` rather than `FAILED`.
  * **Ridge calibration diagnostic:** With `12` features on `92` shallow rows and date-equal weights (giving `1`- and `3`-row dates full weight), `λ = 5.0` overfits (`LL(M0) = 0.86445`, `AUC = 0.390`). Regularizing more strongly lowered `LL(M0)` (`λ = 1: 0.94866`, `λ = 5: 0.86445`, `λ = 10: 0.82638`, `λ = 30: 0.77320`). On all depths (`n = 189`), `M0` calibrated cleanly (`LL = 0.42706`, `AUC = 0.720`) and adding `log2(V_ipi)` strictly hurt forecasts (`−0.01891`, CI `−0.04637` to `−0.00259`).
* **Frozen primary gates:** `G1=False`, `G2=False`, `G3=False`, `G4=False`, `G5=True`, `G6=False`.

## Independent verification

- Zero-shared-code implementation ([quorum_descent_check.py](../../experiments/quorum_descent_check.py)) using `Decimal` arithmetic, sliding-window causal 5-sample median, and a Cholesky-based Newton solver reproduced **`189/189` anchors (`92` shallow) with `0` mismatches** and identical 5-decimal LODO scores (`Primary`: `0.86445 → 0.87551`, `ΔLL = −0.01106`, `0/8` positive folds; `All depths`: `0.42706 → 0.44597`, `ΔLL = −0.01891`, `3/14` positive folds).
- Offline table replay ([quorum_descent_replay_table.py](../../experiments/quorum_descent_replay_table.py)) reproduces all LODO metrics, bootstrap CIs, permutations, swaps, and secondary cues from [quorum-descent-rows.tsv](../../experiments/quorum-descent-rows.tsv) without re-downloading S06 or S19A.

## Limits and next decisive test

- **Reused dates and low power:** Only `8` dates contributed shallow coda-active windows, and the primary cohort had `80%` power only at `OR ≈ 5.0` per doubling of `V_ipi`.
- **IPI errors and caller identity:** As [T-748](audio-ipi.md) showed on `sw061b`, ~22.5% of non-wearer table IPIs at `<= 2.72 ms` contain errors. Neither `V_gt272` nor physical simultaneous overlap `O_overlap` yielded a positive-slope quorum signal (`0/8` positive folds for both).
- **Strongest competing explanation for the opposite sign:** Extended multi-voice socializing at the surface (keeping whales shallow longer rather than triggering departure). That opposite hypothesis was *not* pre-registered here and cannot be promoted from reused dates.
- **Next decisive test:** On new, continuously annotated multi-tag or array-localized deployments (outside the 2014–2016 DSWP tags) with verified caller separation, pre-register a **two-sided** test contrasting *departure quorum* (`OR > 1`) vs *socializing hold* (`OR < 1`) with at least `~250` shallow coda-active anchors across `>= 15` dates and a compact `<= 6`-feature kinematics+rate baseline.
