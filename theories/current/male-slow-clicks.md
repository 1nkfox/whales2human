# T-1439 · Male slow-click bouts and companion click rate on S09

**Verdict: Inconclusive (underpowered).** Across 8 untouched [S09 WhaleSonic](../SOURCES.md#s09-whalesonic) dates (210.8 minutes streamed across 3-4 GPS-locked buoys, 110-2,366 m baselines), we detected **69 slow-click bouts** (median 3 clicks, max 12, median ICI 5.18 s, median peak frequency 3,900 Hz, median 1.5-6 kHz energy share 0.83) on 7 of 8 dates. However, only **16 eligible cue-recipient pairs across 3 dates** (`2023-12-01` n=12, `2023-12-29` n=2, `2024-01-11` n=2) had an independently localized, actively regular-clicking second male (`|daz| >= 15 deg`) at the causal confirmation time, below the pre-registered floor of 20 pairs across 4 dates and giving only **36% synthetic power** at `-0.20 clicks/s` (floor: 70%).

- **Track / PR:** `T-1439` · [#1439](https://github.com/DenisSergeevitch/whales2human/pull/1439)
- **Owner:** `@meowfield`
- **Frozen plan & primary scorer:** commit `2d15f2e1d` ([male-slow-clicks-plan.md](../../experiments/male-slow-clicks-plan.md), [male_slow_clicks.py](../../experiments/male_slow_clicks.py), [archive SHA-256 manifest](../../experiments/male-slow-clicks-archives.sha256)) — unchanged after holdout access
- **Derived replay table:** [male-slow-clicks-rows.tsv](../../experiments/male-slow-clicks-rows.tsv) (341 derived rows, 41.5 KB, SHA-256 `5727f8f1e5193bd4a63cca14350633c9ab1554a96c753ddd52506d47f967b16e`; zero raw audio, GPS coordinates, or local paths)
- **Independent checks:** [male_slow_clicks_check.py](../../experiments/male_slow_clicks_check.py) (zero shared code) and [male_slow_clicks_replay_table.py](../../experiments/male_slow_clicks_replay_table.py) (<5 s offline replay from TSV)
- **Related work:** [S378O / #378](../failed/slow-ascent.md) (2005 tag depth forecast, failed), [S382B / #382](../failed/bleik-clangs.md) (2011 stereo hull hydrophones, 0 warnings), [S441A / #441](../failed/adrift-hours.md) (hourly presence logs, zero overlap), open [PR #1030](https://github.com/DenisSergeevitch/whales2human/pull/1030) and [PR #1064](https://github.com/DenisSergeevitch/whales2human/pull/1064) (regular click pace coupling, not slow clicks)

## What happened by date

`2023-12-15` (`240..1140 s`) was the sole development/pilot date and is permanently excluded from holdout scoring.

| Date | Role | Tier | Buoys | Events | Decoy (+1.37 s) | Slow clicks | Bouts (`>=2`) | Bouts (`>=3`) | Decoy bouts (`>=2`) | Cue pairs | Control rows | Future placebo | Reg onset |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2023-12-15` | dev | dev | 4 | 1,090 | 104 | 31 | 6 | 3 | 2 | 5 | 47 | 5 | 2 |
| `2023-12-01` | holdout | T1_clang | 3 | 3,583 | 1,436 | 254 | 39 | 20 | 15 | 12 | 99 | 13 | 2 |
| `2023-12-19` | holdout | T1_clang | 4 | 34 | 2 | 20 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| `2023-12-28` | holdout | T1_clang | 4 | 195 | 2 | 52 | 13 | 9 | 0 | 0 | 4 | 0 | 0 |
| `2024-01-12` | holdout | T1_clang | 4 | 44 | 0 | 11 | 1 | 1 | 0 | 0 | 2 | 0 | 0 |
| `2023-12-07` | holdout | T2_sw | 4 | 87 | 1 | 10 | 1 | 1 | 0 | 0 | 5 | 0 | 0 |
| `2023-12-24` | holdout | T2_sw | 4 | 882 | 172 | 14 | 0 | 0 | 0 | 0 | 39 | 0 | 0 |
| `2023-12-29` | holdout | T2_sw | 4 | 1,412 | 1,154 | 134 | 10 | 4 | 4 | 2 | 25 | 3 | 0 |
| `2024-01-11` | holdout | T2_sw | 4 | 1,431 | 1,101 | 39 | 3 | 2 | 0 | 2 | 49 | 0 | 2 |

On `2023-12-19` (1.05-2.37 km wide baseline, 0 speaker emissions), the first detected 6-click clang bout began at `t = 851.6 s` (`10:59:39 UTC`, `ICI = 6.69 s`, `f_pk = 3,317 Hz`, `az = +84.5 deg`), matching the field log note that clicks and clangs appeared after engine noise dropped at `10:58 UTC`, followed by a 9-click bout at `t = 1040.4 s` (`ICI = 4.15 s`, `f_pk = 3,167 Hz`, `az = +85.1 deg`). However, no distinct regular-clicking whale was simultaneously localized across all 4 wide-baseline buoys on `2023-12-19`, `2023-12-28`, `2024-01-12`, or `2023-12-07`.

## Frozen primary score and controls (holdout only)

All forecast scores are leave-one-date-out (LODO) ridge regression residuals (`r_post - r_pred`, in `clicks/s` over `(t_issue, t_issue + 20 s]`, trained strictly on other dates' matched-control rows), averaged equally across eligible dates.

| Test / control | Pairs | Dates | `Delta_rate` (clicks/s) | `Delta_MSE` | Neg dates | LODO drop range |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Primary (`t_1 + 0.5 s`, `>=2` clicks)** | **16** | **3** | **-0.045683** | **-0.057877** | **2/3 (66.7%)** | **-0.126153 to +0.012672** |
| Future-cue placebo (`t_0 - 30 s`) | 16 | 2 | +0.107395 | -0.110307 | 0/2 (0.0%) | +0.106815 to +0.107975 |
| Regular-click onset control | 2 | 1 | -0.481229 | 0.000000 | 1/1 | n/a |
| Sensitivity: `t_0 + 0.5 s` onset | 19 | 2 | -0.076217 | -0.087462 | 2/2 | -0.122176 to -0.030258 |
| Sensitivity: 4-buoy dates only | 4 | 2 | -0.023569 | -0.012455 | 1/2 | -0.162394 to +0.115257 |
| Sensitivity: `>=3` slow clicks only | 9 | 2 | -0.142918 | -0.125444 | 2/2 | -0.162394 to -0.123441 |

Per-date primary breakdown:
- `2023-12-01` (3 buoys, `n = 12`): cue residual `+0.13613`, matched control `+0.22604`, diff **`-0.08991`**, MSE `0.191792 -> 0.273907` (persistence MAE `0.53750` vs history MAE `0.33299`), stop fraction `0/12`.
- `2023-12-29` (4 buoys, `n = 2`): cue residual `-0.05829`, matched control `-0.17355`, diff **`+0.11526`**, MSE `0.099202 -> 0.113110` (persistence MAE `0.17500` vs history MAE `0.30952`), stop fraction `0/2`.
- `2024-01-11` (4 buoys, `n = 2`): cue residual `-0.30394`, matched control `-0.14155`, diff **`-0.16239`**, MSE `0.103917 -> 0.181525` (persistence MAE `0.15000` vs history MAE `0.30394`), stop fraction `1/2`.

Key null, uncertainty, and secondary figures:
- Date-bootstrap 95% CI on `Delta_rate` (2,000 draws across 3 dates): **`[-0.16239, +0.11526]`**.
- Within-recording circular time-shift null (999 shifts, seed `20261222`): **`p_shift = 0.311`** (null median `-0.007647`, p05 `-0.138445`, p95 `+0.145056`).
- Synthetic planted-effect power calibration (200 draws per size from pure control-pool null): false-positive rate at `0.00` = `0.0%`; power at `-0.10` = `12.5%`, at **`-0.20` = `36.0%`**, at `-0.30` = `70.0%`.
- Secondary endpoints (descriptive only): 20 s cessation was `1/16` (`6.25%`) on cue rows vs `25/223` (`11.21%`) on control rows; slow-click reply at `az_B +/- 6 deg` within 45 s was `1/16` (`6.25%`); azimuth-drift rate change was `+0.0869 deg/s` (`n = 13`).

## Pre-registered gate status

| Gate | Requirement | Observed | Status |
| --- | --- | --- | --- |
| Support: pairs | `>= 20` cue pairs | `16` | FAIL |
| Support: dates | `>= 4` eligible dates | `3` | FAIL |
| Support: power | `>= 70%` at `-0.20 clicks/s` | `36.0%` | FAIL |
| G1: effect size | `Delta_rate <= -0.05` | `-0.045683` | FAIL |
| G2: out-of-date MSE | `Delta_MSE > 0` | `-0.057877` | FAIL |
| G3: circular shift | `p_shift < 0.05` | `0.311` | FAIL |
| G4: LODO & dates | max drop `< 0` and `>= 75%` neg | `+0.012672`, `66.7%` | FAIL |
| G5: future placebo | beats `t_0 - 30 s` | `-0.0457` vs `+0.1074` | PASS |
| G6: reg onset | beats regular-click onset | `-0.0457` vs `-0.4812` (`n=2`) | FAIL |
| G7: decoy shift | `+1.37 s` decoy bouts `<= 10%` | `19/69 (27.5%)` | FAIL |

## Crucial methodological finding (post-hoc decoy audit)

Under the frozen `>= 2`-click bout rule, shifting `Rec-D` by `+1.37 s` yielded **19 decoy bouts vs 69 real bouts (`27.5%`)**, driven by dense click traffic on 3-buoy `2023-12-01` (`15/39` decoy) and 4-buoy `2023-12-29` (`4/10` decoy). The five quieter 4-buoy dates had **`0/17` decoy bouts**.

As a **post-hoc diagnostic only** (not altering the frozen primary verdict), tightening the bout requirement to **`>= 3` slow clicks** cuts decoy bouts sharply across both array types:
- All holdout dates (`>= 3` clicks): `39` real bouts, **`2` decoy bouts (`5.1%`)**.
- 4-buoy holdout dates (`>= 3` clicks): `19` real bouts, **`1` decoy bout (`5.3%`)**.
- 3-buoy `2023-12-01` (`>= 3` clicks): `20` real bouts, **`1` decoy bout (`5.0%`)**.

Note also that **even on the `>= 3`-click subset**, `Delta_MSE` remained negative (`-0.125444` across 9 pairs on 2 dates).

## Limits and next decisive test

- **No animal reception or causal inference:** A localized buoy arrival time does not prove whale B heard whale A's slow click, especially across multi-kilometre separations where arrival order at B can lag `Rec-B`.
- **Small sample and 3-buoy concentration:** 12 of 16 primary cue pairs came from 3-buoy `2023-12-01`, where TDOA has zero overdetermination residual and high decoy rate at `n >= 2`.
- **What would settle Stage 4 for male slow clicks:** Scale a frozen `>= 3`-click slow-bout rule (with tighter 4-buoy `rms3 <= 1.0 ms` and optional 7-channel 4 km `BottomHydrophones` localization to retain long-range recipients) across **at least 15-20 full-length quiet S09 recordings** (including the full 4.5-hour `2024-01-11` and remaining hours of `2023-12-29`, `2023-12-07`, `2024-01-01`, and `2024-01-02`) to reach `>= 60` distinct 4-buoy cue pairs across `>= 6` dates and `>= 80%` power at `-0.15 clicks/s`.
- **Progress bar / discoveries:** Unchanged (`INCONCLUSIVE_UNDERPOWERED`).
