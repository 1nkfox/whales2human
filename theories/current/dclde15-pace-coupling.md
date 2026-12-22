# T-1425 · Multi-train click-pace coupling on DCLDE 2015 (`SDCLDE15`)

- **Track / PR:** `T-1425` ([PR #1425](https://github.com/DenisSergeevitch/whales2human/pull/1425))
- **Owner:** `@meowfield`
- **Verdict:** **Inconclusive** (coverage gate failed on `EVAL`: 3 qualifying dates at 1 site vs ≥5 dates and ≥2 sites required; and all four predictive/control gates pointed against coupling on those 3 dates).
- **Plan and amendment:** Frozen `v1` plan ([dclde15-pace-coupling-plan.md](../../experiments/dclde15-pace-coupling-plan.md), [dclde15_pace_coupling.py](../../experiments/dclde15_pace_coupling.py), commit `0d03d6334`), followed by a single-line pre-EVAL `v2` amendment ([dclde15-pace-coupling-amendment.md](../../experiments/dclde15-pace-coupling-amendment.md), [dclde15_pace_coupling_v2.py](../../experiments/dclde15_pace_coupling_v2.py), commit `03ddf4b10`) committed and pushed **before downloading any `EVAL` audio**.
- **Source:** [SDCLDE15](../../SOURCES.md#sdclde15-dclde-2015-california-harps) (Scripps Institution of Oceanography / NOAA NCEI, [doi:10.25921/shcg-1p67](https://doi.org/10.25921/shcg-1p67)), 24 UTC dates across 5 California stationary HARPs (2009–2013), completely disjoint from Dominica (`S01`, `S19A`, `S04`, `S05`, `S06`), Pacific/Galápagos (`S02`, `S03`), Hawaii (`S08`), WhaleSonic (`S09`), `SMBARC` (2007–2008), `S279A` (2018), `S441A` (2021–2023), and `S470M` (2015–2022).

## Summary

Following the systematic open-data screen ([S1425D](../../SOURCES.md#s1425d-open-data-scout-screen-2026-12-22)), `SDCLDE15` was selected as the strongest newly verified, openly downloadable public sperm whale (`Pm`) archive not yet in `SOURCES.md` (151 analyst-annotated `Pm` encounters; 24 UTC dates with matching 200/320 kHz `.x.flac` audio). Because `SDCLDE15` uses single-channel bottom-moored HARPs with **no** movement tags and **no** multi-hydrophone caller localization, this test evaluates candidate multi-train acoustic pace coupling only — it cannot establish listener reception or causation, and leaves the Stage 4 progress bar unchanged.

On `DEV` (8 Southern California dates, 2009–2010), the unmodified frozen `v1` scorer decoded cleanly (`102–2,170` clean clicks on 7 of 8 dates) but passed `0/8` dates under the whole-segment `MIN_CONCURRENT_FRAC = 0.60` gate (max `0.4514` on `2009-04-23`), because long encounters contain solo-whale margins. Before touching any `EVAL` audio, `v2` relaxed only `MIN_CONCURRENT_FRAC` from `0.60` to `0.20` (preserving `v1` unmodified and leaving every other rule identical).

On `EVAL` (16 Channel Islands and Diablo Canyon dates, 2012–2013), 2 dates abstained for `< 60 s` annotated `Pm` overlap, 4 failed click separation or concurrency, 3 were **excluded by the fixed-lag cross-correlogram veto** (`2013-02-06`: `z = 232.02`, lag `0.05 s`, frac `0.2311`; `2013-02-09`: `z = 22.93`, lag `0.06 s`, frac `0.2887`; `2013-03-11`: `z = 51.00`, lag `0.15 s`, frac `0.3517`), and 4 yielded `< 10` valid rows. Only **3 dates** (all at `DCPP-C`: `2012-12-11`, `2012-12-12`, `2012-12-14`) qualified with **184 primary rows**.

| Check (`EVAL`, `v2`) | Dates / Rows | Score | Comparison | Gate |
| --- | --- | --- | --- | --- |
| Coverage (`>= 5` dates, `>= 100` rows, `>= 2` sites) | 3 dates / 184 rows / 1 site (`DCPP-C`) | Failed | Under `v1` (`conc >= 0.60`): 1 date (`2012-12-12`, 134 rows) | Fail |
| Primary `A -> B` (`ΔlogICI_A[k-1]` → `ΔlogICI_B[k]`) | 3 / 184 | `MSE_base = 0.048167` → `MSE_full = 0.052298` (`ΔMSE = -0.004131`, `-8.58%`) | Date-bootstrap 95% CI `[-0.007680, +0.000329]`; `β_A > 0` on 2/3 dates | Fail |
| Within-segment circular-shift null (≥60 s, 377 valid of 500 draws) | 3 / 184 | `obs = -0.004131` | null median `-0.000940`, 95th pct `+0.008785`, `p = 0.7381` | Fail |
| Future-cue placebo (matched subset, `ΔlogICI_A[k+1]`) | 2 / 143 | forward `ΔMSE = -0.014127` (`-13.00%`) | future `ΔMSE = +0.003251` (`+2.99%`) | Fail |
| Dominant-date drop (drop `2012-12-12`, 134/184 rows) | 2 / 50 | `ΔMSE = -0.002357` | must be `> 0` | Fail |

## Per-Date Breakdown (`EVAL` Primary, `DCPP-C`)

| Date | Site | Rows | `MSE_base` | `MSE_full` | `ΔMSE` | LODO `β_A` | `echo_z_max` / `frac` / lag | `|ΔIPI|` (ms) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| `2012-12-11` | `DCPP-C` | 37 | 0.037068 | 0.042110 | `-0.005042` | `+0.040341` | `46.00` / `0.0592` / `0.25 s` | `0.0550` |
| `2012-12-12` | `DCPP-C` | 134 | 0.090629 | 0.098310 | `-0.007680` | `-0.033125` | `5.65` / `0.1151` / `0.34 s` | `0.6500` |
| `2012-12-14` | `DCPP-C` | 13 | 0.016804 | 0.016475 | `+0.000329` | `+0.023544` | `4.72` / `0.0226` / `1.29 s` | `0.1800` |

Note the informative counterexample on `2012-12-11`: `β_A` trained on the other two dates was positive (`+0.0403`), yet adding `A` worsened out-of-date MSE (`-0.0050`). Also note `2012-12-11` had a sharp fixed-lag peak (`z = 46.00` at `0.25 s`) that stayed below the `frac >= 0.15` veto threshold (`0.0592`).

## Sensitivities

| Variant (`EVAL`) | Dates / Rows | `ΔMSE` | Relative |
| --- | --- | ---: | ---: |
| No echo veto | 5 / 346 | `-0.001138` | `-3.42%` |
| Strict echo veto (`z > 4.0`, `frac >= 0.15`) | 3 / 184 | `-0.004131` | `-8.58%` |
| `|ΔIPI| >= 0.3 ms` | 1 / 0 | n/a | n/a |
| Reverse direction (`B -> A`) | 2 / 162 | `-0.000022` | `-0.20%` |

## Limitations and Physics Notes

- **Fixed-lag cross-correlogram peaks (`0.05–0.15 s`):** At `DCPP-C`'s 1,000 m mooring depth, a vertical sea-surface bounce corresponds to roughly `1.33 s`, not `0.05–0.15 s`. Those sharp short-lag peaks are consistent with near-field multipath (e.g., bottom/slope reflections) or trailing click/pulse structure beyond the 15 ms refractory window; a single channel cannot separate those mechanisms without localization.
- **Data-hygiene findings in official CSVs:** Three malformed `Pm` annotation rows with multi-day/year timestamp typos were excluded before fetching audio: `SOCAL-E hf_dev` row 66 (`2009-04-23` → `2012-04-23`), `SOCAL-R hf_dev` row 178 (`2010-04-18` → `2010-04-28`), and `DCPP-C hf_dev` row 103 (`2013-02-06` → `2013-03-12`). Two eval sets (`CINMS-C hf_eval` `2012-06-19`, `SOCAL-E hf_eval` `2009-01-21`) lacked matching `.x.flac` audio in the public bucket.
- **Coverage & design limit:** Only 1 `.x.flac` file per UTC date was sampled to stay under 500 MB peak disk (`489.6 MB` max, `0` raw files retained). Using all 136 `DCPP-C` / 32 `CINMS-C` / 9 `CINMS-B` `Pm`-overlapping files (with caller-separation checks) could expand power on `SDCLDE15`, but would still lack caller localization and listener movement.
- **Independent check:** Pure-Python standard-library verifier [dclde15_pace_coupling_check.py](../../experiments/dclde15_pace_coupling_check.py) (zero shared code, no NumPy/SciPy) verified all 28 full 64-character SHA-256 checksums, 24 file rows, 668 derived bin rows, and every LODO MSE/count within `1e-8`. Offline table replay [dclde15_pace_coupling_replay_table.py](../../experiments/dclde15_pace_coupling_replay_table.py) reproduced every score from [dclde15-pace-coupling-rows.tsv](../../experiments/dclde15-pace-coupling-rows.tsv) in `0.14 s`.

## Next Decisive Test

To move Stage 4 ("Listener") forward, the field still needs an openly released multi-whale dataset with **both** independent caller identification/localization **and** synchronized listener movement (e.g., raw CETI 2024 multi-tag data, WhaleLM release, or multi-hydrophone localized tracks paired with tags). On `SDCLDE15` itself, scanning *all* `Pm`-overlapping `.x.flac` files rather than one per date (still one file on disk at a time) could convert the coverage gap into a well-powered negative/positive test of single-HARP click-pace coupling.
