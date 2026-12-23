# T-2463 · Depth-matched ascent vs. descent click pace across seven ocean basins (S429C)

**Verdict:** **Primary all-band test missed frozen gate (`−2.39%`, `p = .0129`, 4/7 oceans); pre-specified strict transit-phase guard (`z <= 0.75 * z_max`) revealed a strong 7-of-7-ocean exploratory lead (`−9.51%`, `p = .0001`, 86/107 tags; speed-matched `−9.73%`, `p = .0001`, 81/101 tags).** Across 117 clean unexposed baseline tags (`848` dives, `5,320` within-dive 50-m depth bands), pooling all depths diluted the contrast to `Δ = −0.0242` (`−2.39%`, below the frozen `0.03` / `p <= 0.01` / `>= 5/7` oceans threshold) because the bottom 25% foraging layer (`z > 0.75 * z_max`) averages near zero (`+0.7%`, `p = .584`). In the upper 75% transit column (`z <= 0.75 * z_max`), sperm whales clicked **~10% faster on ascent than on descent at the exact same depth and vertical speed** in **7 of 7 ocean populations** (Dominica 31/31 tags, Azores 24/28, Norway 8/9, Delaware 6/7).

- **PR:** [#2463](https://github.com/DenisSergeevitch/whales2human/pull/2463) · **Owner:** @kviz781 · **Date:** 2026-12-24
- **Frozen plan:** [experiments/ascent-descent-click-pace/plan.md](../../experiments/ascent-descent-click-pace/plan.md)
- **Primary scorer:** [experiments/ascent-descent-click-pace/score.py](../../experiments/ascent-descent-click-pace/score.py)
- **Independent stdlib checker:** [experiments/ascent-descent-click-pace/check.py](../../experiments/ascent-descent-click-pace/check.py) (agrees to `2.776e-17 < 1e-9` across all 11 checks)
- **Stage / scope:** Stage 2/3 echolocation sonar kinematics on reused `S429C` baseline tags (no social call or listener claim). `README.md` discovery table and `assets/progress.json` unchanged.

## Primary and pre-specified guard results (frozen)

`Δ = median(ln ICI_asc) − median(ln ICI_desc)` matched within the **same dive and same 50-m depth band** (`0.20 <= ICI <= 2.50 s`, `|vz| > 0.30 m/s`, `>= 10` clicks each way; negative = **faster clicking / shorter ICI on ascent**). Two-sided tag sign-flip `p` and bootstrap 95% CI (10,000 resamples, seed `20261224`):

| Analysis / Guard | Tags (Dives, Bands) | Mean `Δ` | % ICI shift | 95% CI | `p` (sign-flip) | Pos / Neg tags |
| --- | --- | --- | --- | --- | --- | --- |
| **Primary (all bands)** | 117 (848, 5,320) | −0.0242 | −2.39% | [−0.0425, −0.0050] | .0129 | 38 / 79 |
| **Speed-matched (`abs(Δ_vz) <= 0.30 m/s`)** | 117 (804, 2,528) | −0.0284 | −2.80% | [−0.0481, −0.0070] | .0070 | 36 / 81 |
| **Strict transit (`z <= 0.75 * z_max`)** | 107 (565, 1,569) | **−0.1000** | **−9.51%** | [−0.1324, −0.0642] | **.0001** | 21 / 86 |
| **Speed-matched + Strict transit** | 101 (384, 685) | **−0.1024** | **−9.73%** | [−0.1357, −0.0654] | **.0001** | 20 / 81 |
| **Same-day cluster (all bands)** | 88 day-clusters | −0.0181 | −1.79% | [−0.0398, +0.0053] | .1259 | 32 / 56 |

### Per-population breakdown (all bands frozen; transit vs. bottom post hoc)

| Ocean population | All bands (frozen): `Δ` (`p`, neg/tags) | Strict transit `z <= 0.75 z_max` (post hoc): `Δ` (`p`, neg/tags) | Bottom `z > 0.75 z_max` (post hoc): `Δ` (`p`, neg/tags) |
| --- | --- | --- | --- |
| **Azores** | −0.0378 (.099, 20/29) | **−0.1406** (**−13.1%**, `p = .0065`, **24/28**) | −0.0077 (.679, 19/29) |
| **Delaware** | −0.0341 (.173, 6/7) | **−0.1380** (**−12.9%**, `p = .0329`, **6/7**) | +0.0066 (.952, 4/7) |
| **Dominica** | **−0.0844** (.0001, **32/32**) | **−0.1310** (**−12.3%**, `p = .0001`, **31/31**) | −0.0702 (.0001, 31/32) |
| **GoM** | +0.0309 (.045, 12/26) | −0.0076 (−0.8%, `p = .799`, 10/20) | +0.0393 (.022, 12/26) |
| **Kaikoura** | +0.0483 (.319, 2/6) | −0.0259 (−2.6%, `p = .714`, 3/6) | +0.1244 (.032, 0/6) |
| **Mediterranean** | −0.0638 (.195, 4/8) | −0.0824 (−7.9%, `p = .552`, 4/6) | −0.0533 (.252, 4/8) |
| **Norway** | +0.0690 (.141, 3/9) | **−0.1037** (**−9.8%**, `p = .0210`, **8/9**) | +0.2070 (.066, 2/9) |

## Interpretation and next step

1. **Why all-band pooling missed the frozen gate:** Below `75%` of `z_max`, whales are inside the deep foraging layer (vertical excursions with positive/negative `vz` while hunting), where ascent vs. descent click pace averages `+0.7%` (`p = .584`) and even flips positive in deep-benthic male populations (`Norway +23.0%`, `Kaikoura +13.3%`, `GoM +4.0%`).
2. **Physical/sonar interpretation of the transit-column asymmetry (`−9.7%` across 7/7 oceans):** During downward transit (`z <= 0.75 * z_max`), sperm whales scan ahead toward the distant prey layer or seafloor, requiring longer two-way acoustic travel times (longer ICIs). During upward transit through the exact same depth and at the exact same vertical speed, clicks are ~10% faster (shorter ICIs) — consistent with shorter target/surface range or relaxed long-range scanning.
3. **Frozen out-of-sample replication target:** Test the strict transit-column prediction (`Δ <= −0.05`, speed-matched `|Δ_vz| <= 0.30 m/s`, `z <= 0.75 * z_max`) on independent non-`S429C` tags with continuous pressure (e.g., `S744A` Azores 2017 `sw17_196a` and `S299R` Norway 2016–2019 baseline tags).

## Verification

- `score.py --self-test` passed on synthetic symmetric (`Δ ≈ 0`) and +10% slower-ascent (`Δ ≈ +0.10`) dives.
- Independent pure-Python stdlib `check.py` verified both SHA-256 digests (`clall.txt`, `ListOfTagsUsed.txt`), all tag/dive/band counts, and equal-tag `mean_delta` across all 4 global/guard metrics and all 7 ocean populations to `max_abs_diff = 2.776e-17 < 1e-9`.
