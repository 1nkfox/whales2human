# T-2465 · Transit-column faster clicking on ascent failed out-of-sample replication on S299R (Norway) and S744A (Azores 2017)

**Verdict:** **Replication failed (`REPLICATION_FAILED`).** The frozen strict transit-column prediction from [T-2463](https://github.com/DenisSergeevitch/whales2human/pull/2463) (`Δ <= −0.05`, ~10% faster clicking on ascent at `z <= 0.75 * z_max`) **failed on both completely unseen, manually-audited archives and flipped to the opposite sign (slower clicking on ascent)**:
- **`S299R` (13 unseen baseline `BP` Norway tags, excluding `sw16_131a`/`sw16_134a`):** Strict transit `Δ = +0.0337` (`+3.42%`, `p = .763`, 7/12 tags positive); speed-matched strict transit **`+0.1714` (`+18.70%`, `p = .092`, 7/10 pos)**; all-band **`+0.1835` (`+20.14%`, `p = .0150`, 11/13 pos)**; bottom layer **`+0.2215` (`+24.80%`, `p = .0053`, 11/13 pos)**.
- **`S744A` (Azores 2017 `sw17_196a`, CC0, 20 unseen strict-transit dives):** Strict transit `Δ = +0.0878` (`+9.17%`, `p = .109`, 12/20 dives positive); speed-matched strict transit **`+0.1005` (`+10.58%`, `p = .206`, 8/14 pos)**; all-band **`+0.1535` (`+16.59%`, `p = .0001`, 23/25 dives pos)**; bottom layer **`+0.1790` (`+19.60%`, `p = .0001`, 23/25 dives pos)**.

- **PR:** [#2465](https://github.com/DenisSergeevitch/whales2human/pull/2465) · **Owner:** @kviz781 · **Date:** 2026-12-24
- **Parent track:** [T-2463](https://github.com/DenisSergeevitch/whales2human/pull/2463) (`S429C` 7-ocean ascent vs. descent click pace)
- **Frozen plan:** [experiments/transit-click-pace-replication/plan.md](../../experiments/transit-click-pace-replication/plan.md)
- **Primary scorer:** [experiments/transit-click-pace-replication/score.py](../../experiments/transit-click-pace-replication/score.py)
- **Independent checker:** [experiments/transit-click-pace-replication/check.py](../../experiments/transit-click-pace-replication/check.py) (agrees to `1.388e-17 < 1e-9` across all 8 checks)
- **Stage / scope:** Out-of-sample replication of Stage 2/3 echolocation kinematics (no social call or listener claim). `README.md` discovery table and `assets/progress.json` unchanged.

## Primary and guard results (frozen)

`Δ = median(ln ICI_asc) − median(ln ICI_desc)` matched within the **same dive and same 50-m depth band** (negative = faster clicking on ascent, as predicted by `T-2463`; positive = slower clicking on ascent). Two-sided sign-flip `p` and bootstrap 95% CI (10,000 resamples, seed `20261224`):

| Cohort | Subset / Guard | Units (Dives, Bands) | Mean `Δ` | % ICI shift | 95% CI | `p` (sign-flip) | Pos / Neg |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **`S299R` Norway (unseen `BP`)** | **Strict transit (`z <= 0.75 z_max`)** | 12 tags (63, 84) | **+0.0337** | +3.42% | [−0.1222, +0.2204] | .7628 | 7 / 5 |
| **`S299R` Norway (unseen `BP`)** | Strict transit + speed-matched (`abs(Δ_vz) <= 0.30`) | 10 tags (37, 45) | +0.1714 | +18.70% | [+0.0055, +0.4441] | .0921 | 7 / 3 |
| **`S299R` Norway (unseen `BP`)** | Strict transit (day clusters) | 10 days (63, 84) | +0.0535 | +5.49% | [−0.1105, +0.2661] | .7493 | 6 / 4 |
| **`S299R` Norway (unseen `BP`)** | All bands | 13 tags (114, 342) | **+0.1835** | **+20.14%** | [+0.0537, +0.3407] | **.0150** | 11 / 2 |
| **`S299R` Norway (unseen `BP`)** | Bottom layer (`z > 0.75 z_max`) | 13 tags (105, 258) | **+0.2215** | **+24.80%** | [+0.0932, +0.3661] | **.0053** | 11 / 2 |
| **`S744A` Azores 2017 (`sw17_196a`)** | **Strict transit (`z <= 0.75 z_max`)** | 20 dives (20, 47) | **+0.0878** | +9.17% | [−0.0046, +0.1913] | .1093 | 12 / 8 |
| **`S744A` Azores 2017 (`sw17_196a`)** | Strict transit + speed-matched (`abs(Δ_vz) <= 0.30`) | 14 dives (14, 26) | +0.1005 | +10.58% | [−0.0205, +0.2401] | .2065 | 8 / 6 |
| **`S744A` Azores 2017 (`sw17_196a`)** | All bands | 25 dives (25, 139) | **+0.1535** | **+16.59%** | [+0.1105, +0.1987] | **.0001** | 23 / 2 |
| **`S744A` Azores 2017 (`sw17_196a`)** | Bottom layer (`z > 0.75 z_max`) | 25 dives (25, 92) | **+0.1790** | **+19.60%** | [+0.1322, +0.2239] | **.0001** | 23 / 2 |

## Why `S429C` and `S299R`/`S744A` gave opposite signs

1. **Sign-convention audit:** Verified directly on `S299R` that `depth_last - depth_first` and `vspeed_mean` share the exact same sign on `5,316/5,316` rows (`0` disagreements), confirming `vspeed_mean > 0` = descent and `< 0` = ascent, matching `S744A`'s `CLreg_depth` directly.
2. **Archive/curation contrast:** Both `S299R` (manually audited regular search trains) and `S744A` (`CLreg`, manually cleaned focal regular clicks with buzzes and non-focal clicks removed) show **slower clicking on ascent** (`+16.6%` to `+20.1%` overall; `+3.4%` to `+9.2%` in strict transit). Even the two overlapping Norway tags (`sw16_131a`, `sw16_134a`) show positive ascent shifts (`+0.019` and `+0.485`) inside `S299R`. Thus, `T-2463`'s `−9.7%` faster-on-ascent transit signal in `S429C` (`clall.txt`) **does not generalize** to manually audited focal regular-click archives and may reflect unfiltered buzz/companion clicks, detector thresholds, or social-group vs. solitary-male differences in `clall.txt`.

## Verification and what to preserve

- `score.py --self-test` passed; independent checker `check.py` verified both SHA-256 digests and matched all 8 cohort/guard checks to `max_abs_diff = 1.388e-17 < 1e-9`.
- **What to preserve:** Do not treat `S429C` `clall.txt` ascent-vs-descent ICI contrasts as a universal biosonar law without verifying on manually audited focal regular-click streams (`CLreg` / `S299R`), which actually show **16–20% slower** clicking on ascent overall.
