# T-2459 · Does a sperm whale coda's relative rhythm stay invariant when made faster?

**Verdict:** **Failed (both exact isometric scaling and a universal cross-ocean departure sign are falsified).** Relative rhythm spread `SD(ln ICI)` changes strongly with tempo inside the same `(date, coda_type)` cell, **but in opposite directions across oceans**: strongly **negative** in the Pacific (`S02`: uneven `−0.3195`, `p = .0001`; even `−0.1532`, `p = .0001`) and Mediterranean (`S782M`: uneven `−0.1946`, `p = .0037`; even `−0.1609`, `p = .092`), yet **positive** in the Caribbean (`S01`: uneven `+0.1653`, `p = .0090`; even `−0.0427`, `p = .274`) and in Dominica single tagged wearers (`S19A` `Focal == 1`: uneven `+0.1860`, `p = .319`; even `+0.0958`, `p = .415`). Post hoc gap-elasticity analysis shows the sign is **coda-type-specific** — which gap is stiff vs. elastic determines whether faster codas become flatter (`rho > 0`) or more uneven (`rho < 0`).

- **PR:** [#2459](https://github.com/DenisSergeevitch/whales2human/pull/2459) · **Owner:** @kviz781 · **Date:** 2026-12-24
- **Parent track:** [T-1644](ratios.md) ("Does the ratio of gaps hold still when one whale makes the same type faster?")
- **Frozen plan:** [experiments/tempo-rhythm-invariance/plan.md](../../experiments/tempo-rhythm-invariance/plan.md)
- **Primary scorer:** [experiments/tempo-rhythm-invariance/score.py](../../experiments/tempo-rhythm-invariance/score.py)
- **Independent stdlib checker:** [experiments/tempo-rhythm-invariance/check.py](../../experiments/tempo-rhythm-invariance/check.py) (agrees to `5.551e-17 < 1e-9` across all 4 cohorts)
- **Stage / status:** Exploratory Stage 2 cross-ocean structural test on reused catalogues (`S02`, `S01`, `S782M`, `S19A`). No listener claim; `README.md` discovery table and `assets/progress.json` unchanged.

## Question and frozen hypotheses

If a whale scales a coda proportionally (`ICI_k -> c * ICI_k`), then `ln(c * ICI_k) = ln(c) + ln(ICI_k)` shifts every log-interval by the same constant, leaving `SD(ln ICI)` mathematically invariant (`rho = 0`). We tested three competing predictions within every `(date, coda_type)` cell (`n >= 10` codas, `4 <= nClicks <= 40`, all `ICI_k > 0.005 s`), split into **even** (`type median SD(ln ICI) < 0.25`) and **uneven** (`>= 0.25`) types:

1. **Exact isometric scaling (`rho = 0`):** `SD(ln ICI)` does not vary with `tempo = mean(ln ICI)`.
2. **Biomechanical floor (`rho > 0` in uneven types):** Short gaps hit a floor, forcing long gaps to compress disproportionately when codas speed up.
3. **Fixed additive motor/annotation jitter (`rho < 0` in even types):** Constant absolute timing noise inflates relative log-spread at shorter tempos.

The frozen cross-ocean rule required the **same sign** and two-sided date sign-flip `p <= 0.0125` in at least **two of three oceans** (`S02`, `S01`, `S782M`) **AND the same sign in single-wearer `S19A`**.

## Primary results (frozen)

Equal-date mean Spearman `rho(tempo, SD(ln ICI))` with 10,000-flip date sign-flip `p` and 10,000-resample date-cluster bootstrap 95% CI (seed `20261224`):

| Cohort | Subset | Cells (Dates, Codas) | Mean `rho` (`SD`) | 95% CI | `p` (sign-flip) | Pos / Neg dates | Mean `rho` (`IQR`) | `p` (`IQR`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **S02 Pacific** | All | 420 (146, 12,215) | **−0.2554** | [−0.3081, −0.2032] | **.0001** | 26 / 120 | −0.1805 | .0001 |
| **S02 Pacific** | Even | 215 (93, 7,689) | **−0.1532** | [−0.2178, −0.0862] | **.0001** | 27 / 66 | −0.1390 | .0001 |
| **S02 Pacific** | Uneven | 205 (90, 4,526) | **−0.3195** | [−0.3930, −0.2425] | **.0001** | 16 / 74 | −0.1999 | .0001 |
| **S782M Mediterranean** | All | 123 (56, 2,782) | **−0.1674** | [−0.2766, −0.0584] | **.0041** | 21 / 35 | −0.1740 | .0028 |
| **S782M Mediterranean** | Even | 28 (15, 521) | −0.1609 | [−0.3422, −0.0017] | .0920 | 6 / 9 | −0.1849 | .0606 |
| **S782M Mediterranean** | Uneven | 95 (52, 2,261) | **−0.1946** | [−0.3149, −0.0745] | **.0037** | 19 / 33 | −0.1976 | .0028 |
| **S01 Caribbean** | All | 165 (85, 6,863) | +0.0589 | [−0.0207, +0.1381] | .1593 | 49 / 36 | +0.0624 | .1212 |
| **S01 Caribbean** | Even | 80 (61, 2,682) | −0.0427 | [−0.1171, +0.0325] | .2737 | 26 / 35 | −0.0615 | .0963 |
| **S01 Caribbean** | Uneven | 85 (62, 4,181) | **+0.1653** | [+0.0421, +0.2857] | **.0090** | 44 / 18 | +0.2005 | .0015 |
| **S19A Dominica wearers** | All | 30 (13, 1,171) | +0.1460 | [−0.1128, +0.3851] | .2801 | 8 / 5 | +0.1732 | .1019 |
| **S19A Dominica wearers** | Even | 14 (9, 313) | +0.0958 | [−0.1146, +0.3040] | .4153 | 5 / 4 | +0.0538 | .5759 |
| **S19A Dominica wearers** | Uneven | 16 (10, 858) | +0.1860 | [−0.1733, +0.4996] | .3191 | 7 / 3 | +0.2406 | .1132 |

### Pre-specified guards

1. **Single-whale verification (`S19A` `Focal == 1`):** Failed to confirm the Pacific/Mediterranean negative sign; instead, `S19A` matched Dominica `S01` with a **positive** point estimate (`+0.1860` uneven, `+0.0958` even; `IQR` `+0.2406` uneven), falsifying a universal negative sign.
2. **Per-clan breakdown in `S02`:** Every Pacific vocal clan with `>= 5` dates had a **negative** uneven mean `rho`: `FP` `−0.5056` (`p = .0001`, 20 d), `SH` `−0.3993` (`p = .0018`, 18 d), `REG` `−0.3699` (4 d; even `−0.2528`, `p = .0001`, 42 d), `PALI` `−0.3604` (`p = .0133`, 11 d), `PO` `−0.1868` (`p = .0121`, 14 d), `RI` `−0.1858` (`p = .141`, 15 d), `SI` `−0.1009` (`p = .364`, 9 d).
3. **Alternative spread metric (`IQR(ln ICI)`):** Confirmed every cohort's sign and significance (`S02` uneven `−0.1999`, `p = .0001`; `S782M` uneven `−0.1976`, `p = .0028`; `S01` uneven `+0.2005`, `p = .0015`; `S19A` uneven `+0.2406`, `p = .113`).

## Post hoc mechanism: coda-type-specific gap elasticity

To understand why Pacific/Mediterranean and Caribbean show **opposite** statistically significant signs (`p <= .009` in all three oceans), we inspected per-type cell means and per-gap tempo elasticities `d(ln ICI_k) / d(tempo)` (which equal `1.000` for every gap under exact isometric scaling):

- **Mediterranean `47`** (16 cells, 274 codas; median ICIs `[0.029, 0.035, 0.157]` s): `mean rho = +0.6474`. Its short initial gaps sit near a ~30 ms floor (`elasticities = [0.217, 0.651]`), so the long final gap absorbs almost all tempo variation (`2.140`).
- **Caribbean `1+1+3`** (52 cells, 3,494 codas in `S01`; 14 cells, 797 codas in `S19A`; median ICIs `[0.381, 0.363, 0.179, 0.168]` s): `mean rho = +0.3264` (`S01`) and `+0.2037` (`S19A`). Long initial gaps stretch more (`[1.314, 1.216]`) than short final gaps (`[0.613, 0.858]`).
- **Mediterranean `43`** (21 cells, 760 codas; median ICIs `[0.153, 0.150, 0.305]` s): `mean rho = −0.8377`. Here the **long final gap is stiff** (`0.424`) while the two shorter leading gaps absorb tempo change (`[1.315, 1.265]`), so faster codas become *more* uneven.
- **Caribbean `4D`** (9 cells, 168 codas; median ICIs `[0.250, 0.159, 0.110]` s): `mean rho = −0.4960` (`elasticities = [0.562, 0.910, 1.542]`).
- **Pacific `81`** (21 cells, 479 codas; median ICIs `[0.204 .. 0.226]` s): `mean rho = −0.6112` (`elasticities = [1.306, 1.119, 1.159, 1.020, 0.897, 0.822, 0.688]` — early gaps stretch more than late gaps).

Thus, **neither** exact proportional scaling **nor** a single universal directional rule holds across oceans. Instead, sperm whales scale different gaps of a coda with different elasticities depending on the specific coda type's architecture (and potentially clustering boundaries in automated catalogues).

## Verification and reproducibility

- `score.py --self-test` passed on synthetic isometric (`rho = +0.0324`), biomechanical-floor (`rho = +0.6201`), and additive-jitter (`rho = −0.5693`) series.
- Independent pure-Python stdlib `check.py` (no NumPy/pandas/SciPy) verified all four SHA-256 digests, all eligible coda counts (`19,408` / `8,585` / `4,466` / `1,399`), cell counts, date counts, and equal-date mean `rho` values to `max_abs_diff = 5.551e-17 < 1e-9`.
- **What to preserve:** Do not assume isometric tempo scaling or a universal floor/jitter sign when normalizing codas across types or oceans. Any future test of gap-specific elasticity should be frozen per coda structure (e.g., `3+1` stiff-final-gap vs. `1+1+3` elastic-initial-gap) on single localized callers with independent type labels.
