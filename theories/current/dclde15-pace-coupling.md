# T-1425 · Multi-train click-pace coupling on DCLDE 2015 (`SDCLDE15`)

- **Track / PR:** `T-1425` ([PR #1425](https://github.com/DenisSergeevitch/whales2human/pull/1425))
- **Owner:** `@meowfield`
- **Verdict:** **Inconclusive** (coverage gate failed on `EVAL`: 3 qualifying dates at 1 site vs ≥5 dates and ≥2 sites required; primary skill, circular-shift null, and future-cue placebo all failed on those 3 dates, whereas a true dominant-date drop refit without `2012-12-12` gave `+0.000355` / `+4.21%` with `β_A < 0` on both folds, correcting the frozen scorer's un-refitted fold average of `-0.002357`).
- **Plan and amendment:** Frozen `v1` plan ([dclde15-pace-coupling-plan.md](../../experiments/dclde15-pace-coupling-plan.md), [dclde15_pace_coupling.py](../../experiments/dclde15_pace_coupling.py), commit `0d03d6334`), followed by a single-line pre-EVAL `v2` amendment ([dclde15-pace-coupling-amendment.md](../../experiments/dclde15-pace-coupling-amendment.md), [dclde15_pace_coupling_v2.py](../../experiments/dclde15_pace_coupling_v2.py), commit `03ddf4b10`) committed and pushed **before downloading any `EVAL` audio**. Both frozen scorers remain unmodified; post-review corrections are implemented in the offline replay and checker scripts.
- **Source:** [SDCLDE15](../../SOURCES.md#sdclde15-dclde-2015-california-harps) (Scripps Institution of Oceanography / NOAA NCEI, [doi:10.25921/shcg-1p67](https://doi.org/10.25921/shcg-1p67)), 24 UTC dates across 5 California stationary HARPs (2009–2013), completely disjoint from Dominica (`S01`, `S19A`, `S04`, `S05`, `S06`), Pacific/Galápagos (`S02`, `S03`), Hawaii (`S08`), WhaleSonic (`S09`), `SMBARC` (2007–2008), `S279A` (2018), `S441A` (2021–2023), and `S470M` (2015–2022).

## Summary

Following the systematic open-data screen ([S1425D](../../SOURCES.md#s1425d-open-data-scout-screen-2026-12-22)), `SDCLDE15` was selected as the strongest newly verified, openly downloadable public sperm whale (`Pm`) archive not yet in `SOURCES.md` (151 analyst-annotated `Pm` encounters; 24 UTC dates with matching 200/320 kHz `.x.flac` audio). Because `SDCLDE15` uses single-channel bottom-moored HARPs with **no** movement tags and **no** multi-hydrophone caller localization, this test evaluates candidate multi-train acoustic pace coupling only — it cannot establish listener reception or causation, and leaves the Stage 4 progress bar unchanged.

On `DEV` (8 Southern California dates, 2009–2010), the unmodified frozen `v1` scorer decoded cleanly (`102–2,170` clean clicks on 7 of 8 dates) but passed `0/8` dates under the whole-segment `MIN_CONCURRENT_FRAC = 0.60` gate (max `0.4514` on `2009-04-23`), because long encounters contain solo-whale margins. Before touching any `EVAL` audio, `v2` relaxed only `MIN_CONCURRENT_FRAC` from `0.60` to `0.20` (preserving `v1` unmodified and leaving every other rule identical).

On `EVAL` (16 Channel Islands and Diablo Canyon dates, 2012–2013), 2 dates abstained for `< 60 s` annotated `Pm` overlap, 4 failed click separation or concurrency, 3 were **excluded by the fixed-lag cross-correlogram veto** (`2013-02-06`: `z = 232.02`, lag `0.05 s`, frac `0.2311`; `2013-02-09`: `z = 22.93`, lag `0.06 s`, frac `0.2887`; `2013-03-11`: `z = 51.00`, lag `0.15 s`, frac `0.3517`), and 4 yielded `< 10` valid rows. Only **3 dates** (all at `DCPP-C`: `2012-12-11`, `2012-12-12`, `2012-12-14`) qualified with **184 primary rows**.

| Check (`EVAL`, `v2`) | Dates / Rows | Score | Comparison | Gate |
| --- | --- | --- | --- | --- |
| Coverage (`>= 5` dates, `>= 100` rows, `>= 2` sites) | 3 dates / 184 rows / 1 site (`DCPP-C`) | Failed | Under `v1` (`conc >= 0.60`): 1 date (`2012-12-12`, 134 raw rows, 0 LODO-scorable) | Fail |
| Primary `A -> B` (`ΔlogICI_A[k-1]` → `ΔlogICI_B[k]`) | 3 / 184 | `MSE_base = 0.048167` → `MSE_full = 0.052298` (`ΔMSE = -0.004131`, `-8.58%`) | Date-bootstrap 95% CI `[-0.007680, +0.000329]`; `β_A > 0` on 2/3 dates | Fail |
| Within-segment circular-shift null (≥60 s, 377 valid of 500 draws) | 3 / 184 | `obs = -0.004131` | null median `-0.000940`, 95th pct `+0.008785`, `p = 0.7381` | Fail |
| Future-cue placebo (matched subset, `ΔlogICI_A[k+1]`) | 2 / 143 | forward `ΔMSE = -0.014127` (`-13.00%`) | future `ΔMSE = +0.003251` (`+2.99%`) | Fail |
| Dominant-date drop **true refit** (drop `2012-12-12`, 134/184 rows; refit on 2 remaining dates) | 2 / 50 | `MSE_base = 0.008431` → `MSE_full = 0.008076` (`ΔMSE = +0.000355`, `+4.21%`) | `β_A < 0` on 2/2 folds (`-0.0041`, `-0.0384`); frozen `v2` scorer bug gave `-0.002357` (averaged folds still trained on `2012-12-12`) | Pass (`> 0` only; `β_A < 0`) |

## Per-Date Breakdown (`EVAL` Primary, `DCPP-C`)

| Date | Site | Rows | `MSE_base` | `MSE_full` | `ΔMSE` | LODO `β_A` | `echo_z_max` / `frac` / lag | `|ΔIPI|` (ms) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| `2012-12-11` | `DCPP-C` | 37 | 0.037068 | 0.042110 | `-0.005042` | `+0.040341` | `46.00` / `0.0592` / `0.25 s` | `0.0550` |
| `2012-12-12` | `DCPP-C` | 134 | 0.090629 | 0.098310 | `-0.007680` | `-0.033125` | `5.65` / `0.1151` / `0.34 s` | `0.6500` |
| `2012-12-14` | `DCPP-C` | 13 | 0.016804 | 0.016475 | `+0.000329` | `+0.023544` | `4.72` / `0.0226` / `1.29 s` | `0.1800` |

Note the informative counterexample on `2012-12-11`: `β_A` trained on the other two dates was positive (`+0.0403`), yet adding `A` worsened out-of-date MSE (`-0.0050`). Also note `2012-12-11` had a sharp fixed-lag peak (`z = 46.00` at `0.25 s`) that stayed below the `frac >= 0.15` veto threshold (`0.0592`).

### True Dominant-Date Drop Refit (`2012-12-12` Excluded From Both Training and Evaluation)

The frozen `v2` scorer (`dclde15_pace_coupling_v2.py`, preserved unmodified) averaged the two remaining primary fold scores (`2012-12-11` and `2012-12-14`), yielding `-0.002357`, even though both models had still been trained on `2012-12-12`. Properly dropping `2012-12-12` and refitting LODO on only `2012-12-11` and `2012-12-14` gives `MSE_base = 0.008431` → `MSE_full = 0.008076`, `ΔMSE = +0.000355` (`+4.21%`), with negative `β_A` on both folds:

| Date | Rows | `MSE_base` | `MSE_full` | `ΔMSE` | Refit LODO `β_A` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `2012-12-11` | 37 | 0.014271 | 0.013513 | `+0.000758` | `-0.004121` |
| `2012-12-14` | 13 | 0.002590 | 0.002639 | `-0.000049` | `-0.038438` |

## Sensitivities

| Variant (`EVAL`) | Dates / Rows | `ΔMSE` | Relative | Notes |
| --- | --- | ---: | ---: | --- |
| Concurrency `>= 0.40` (promised in `v2` amendment) | 2 / 171 | `-0.005386` | `-7.54%` | `2012-12-11` (37) and `2012-12-12` (134); `MSE_base = 0.071425` → `0.076811`; `β_A > 0` on 1/2 dates; `2012-12-14` (`0.3942`) drops out and `2013-02-05` (`0.4076`) has only 2 rows `< 10` |
| Concurrency `>= 0.60` (`v1` gate) | 1 / 0 (134 raw) | n/a | n/a | Only `2012-12-12` qualifies (`conc_frac = 0.9321`); cannot run LODO on 1 date |
| No echo veto | 5 / 346 | `-0.001138` | `-3.42%` | Includes `2013-02-06` and `2013-02-09` |
| Strict echo veto (`z > 4.0`, `frac >= 0.15`) | 3 / 184 | `-0.004131` | `-8.58%` | Identical qualifying dates to primary veto |
| `|ΔIPI| >= 0.3 ms` | 1 / 0 | n/a | n/a | Only `2012-12-12` (`0.650 ms`) clears `0.3 ms` |
| Reverse direction (`B -> A`) | 2 / 162 | `-0.000022` | `-0.20%` | Same segments with cue/target swapped |

## Limitations and Physics Notes

- **The two trains may be one whale:** Trains `A` and `B` are separated by marginal loudness (`log10(amp)` Otsu split) alone with no bearing or localization. On two of the three qualifying dates, the median `|ΔIPI|` difference between `A` and `B` is below our own `0.3 ms` body-size separation mark (`0.055 ms` on `2012-12-11` and `0.180 ms` on `2012-12-14`; only `2012-12-12` reached `0.650 ms`).
- **11 and 12 December may be one encounter:** The `2012-12-11` file (`16:18:45–16:56:15 UTC`) and `2012-12-12` file (`00:26:15–01:03:45 UTC`) come from the same HARP (`DCPP-C`) only **7.5 hours apart** (end-to-start `7.50 h`, start-to-start `8.12 h`), split only by UTC midnight, and may belong to a single prolonged encounter rather than independent dates.
- **First-click interval binning overlap (up to 2 s):** Regular click intervals (`[0.25, 2.00] s`) are assigned to 10-s bins by their **first click** (`bin_stream_log_ici`). A cue interval assigned to bin `k-1` whose first click falls near the bin edge can therefore end up to **2.0 seconds inside the target bin `k`**.
- **Fixed-lag cross-correlogram peaks (`0.05–0.15 s`):** At `DCPP-C`'s 1,000 m mooring depth, a vertical sea-surface bounce corresponds to roughly `1.33 s`, not `0.05–0.15 s`. Those sharp short-lag peaks are consistent with near-field multipath (e.g., bottom/slope reflections) or trailing click/pulse structure beyond the 15 ms refractory window; a single channel cannot separate those mechanisms without localization.
- **Data-hygiene findings in official CSVs:** Three malformed `Pm` annotation rows with multi-day/year timestamp typos were excluded before fetching audio: `SOCAL-E hf_dev` row 66 (`2009-04-23` → `2012-04-23`), `SOCAL-R hf_dev` row 178 (`2010-04-18` → `2010-04-28`), and `DCPP-C hf_dev` row 103 (`2013-02-06` → `2013-03-12`). Two eval sets (`CINMS-C hf_eval` `2012-06-19`, `SOCAL-E hf_eval` `2009-01-21`) lacked matching `.x.flac` audio in the public bucket.
- **Coverage & design limit:** Only 1 `.x.flac` file per UTC date was sampled to stay under 500 MB peak disk (`489.6 MB` max, `0` raw files retained). Using all 136 `DCPP-C` / 32 `CINMS-C` / 9 `CINMS-B` `Pm`-overlapping files (with caller-separation checks) could expand power on `SDCLDE15`, but would still lack caller localization and listener movement.
- **Offline replay and checker scope (what is vs. is not verified offline):** Both 10-s binned log-ICI series (`r_a`, `r_b`) for all 10 qualifying `EVAL` segments are committed in [dclde15-pace-coupling-bins.tsv](../../experiments/dclde15-pace-coupling-bins.tsv) (1,872 bin rows, zero raw audio or coordinates). Offline replay [dclde15_pace_coupling_replay_table.py](../../experiments/dclde15_pace_coupling_replay_table.py) (`~0.9 s`, requires NumPy) reproduces all LODO scores, the true dominant-date drop refit (`+0.000355`, `+4.21%`) alongside the frozen scorer's fold-average bug (`-0.002357`), the `0.40` concurrency sensitivity (`2` dates, `171` rows, `-0.005386`, `-7.54%`), the 2,000-draw date bootstrap CI (`[-0.007680, +0.000329]`), and the exact 500-draw circular-shift null (`377/500` valid, `p = 0.7381`, median `-0.000940`, p95 `+0.008785`). Pure-Python standard-library verifier [dclde15_pace_coupling_check.py](../../experiments/dclde15_pace_coupling_check.py) (`~0.4 s`, zero shared code, no NumPy/SciPy) verifies SHA-256 string format and manifest coverage, rebuilds all 668 derived forecast rows in [dclde15-pace-coupling-rows.tsv](../../experiments/dclde15-pace-coupling-rows.tsv) from `bins.tsv`, verifies all LODO scores, true dominant-date drop refit, legacy bug, `0.40`/`0.60` concurrency sensitivities, and exact/stdlib bootstrap CI within `1e-8`, and runs an independent pure-Python 500-draw circular-shift null (`398/500` valid, `p = 0.7318`). **Not verified offline:** recomputing SHA-256 digests from raw `.x.flac` archive bytes and verifying raw-audio click extraction/separation/binning require re-streaming the recordings from public NOAA NCEI GCS storage via `dclde15_pace_coupling_v2.py`.

## Next Decisive Test

To move Stage 4 ("Listener") forward, the field still needs an openly released multi-whale dataset with **both** independent caller identification/localization **and** synchronized listener movement (e.g., raw CETI 2024 multi-tag data, WhaleLM release, or multi-hydrophone localized tracks paired with tags). On `SDCLDE15` itself, scanning *all* `Pm`-overlapping `.x.flac` files rather than one per date (still one file on disk at a time) could convert the coverage gap into a well-powered test of single-HARP click-pace coupling, though single-channel separation and encounter independence would still need explicit controls.
