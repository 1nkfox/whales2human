# T-2631 · Cross-ocean leave-one-gap-out coda tempo elasticity (`S02`, `S782M`, `S01`, `S03`, `S19A`)

**Verdict: `ARCHITECTURE_DEPENDENT`** (Stage 2 exploratory coda-structure study; zero listener claim) · [Frozen plan](../../experiments/cross-ocean-gap-elasticity/plan.md) (`40599c90d`, committed and pushed before scoring) · [PR #2631](https://github.com/DenisSergeevitch/whales2human/pull/2631)

## Question

Following [T-2459](../failed/tempo-rhythm-invariance.md), [T-2462](s03-tempo-rhythm-transfer.md), and [T-2578](https://github.com/DenisSergeevitch/whales2human/pull/2578), we remove the mechanical self-inclusion confound of `rho(tempo, SD(ln ICI))` by measuring **leave-one-gap-out tempo elasticity** `beta_j = slope(ln ICI_j ~ mean_{k != j}(ln ICI_k))` inside each `(date, group_key, coda_type)` cell (`n >= 10`, `nClicks >= 5`, `*NOISE*` excluded) across four global catalogues (`S02`, `S782M`, `S01`, `S03`) plus cross-tag deduplicated single-wearer `S19A` (overlapping `S01` 2014–2016). Under independent gap columns, `E[beta_j] = 0`; under uniform proportional scaling, `beta_first = beta_interior = beta_last = 1.0`. Do closing gaps scale less elastically than interior gaps (`diff_last = beta_last - beta_interior < 0`, **P1**) universally, or does boundary elasticity depend on coda architecture (**P2**: `diff_first = beta_first - beta_interior`)?

- **Implementation notes vs. `plan.md`:** `s03_galapagos_2023.csv` (pinned SHA-256 `7836c5e6c051927f2f4ead31414ad3250603664ceaadcb43edde3c5aa34c638d`) has no `CodaType` or `Clan` column, so `S03` cells use `(date, date, f"n{nClicks}")`. Even/uneven classes (`median SD(ln ICI) < 0.25` vs `>= 0.25`, `ddof = 1`) are fixed once from all eligible codas per catalogue and held unchanged under the `min_ICI > 0.050 s` guard.

## Result

**`ARCHITECTURE_DEPENDENT`.** Every catalogue shows strong real cross-gap tempo coordination (`beta_interior = +0.322` to `+0.834` vs `~0.000` under the 500-iteration gap-position shuffle null, `p_shuf = .002` in `S02`, `S782M`, `S01`, `S19A`, and `.014` in `S03`). Across the four ocean catalogues, **2 of 4** (`S02` Pacific and `S01` Caribbean) pass both the primary `|diff_last| >= 0.15, p <= 0.0125` gate and the `min_ICI > 0.050 s` guard (`p <= 0.025`, same sign), with single-wearer `S19A` showing the same stiff-ending pattern (`−0.373`, `p = 0.0146`). `S782M` is strongly negative unfiltered (`−0.463`, `p = 0.0054`; uneven `−0.622`, `p = 0.0010`) but drops to `−0.125` (`p = 0.5938`) on the 6 dates remaining after `min_ICI > 0.050 s`; `S03` (11 dates, `142` codas) is null unfiltered (`−0.032`, `p = 0.9482`) and `−0.578` (`p = 0.0391`) on 8 dates after `min_ICI > 0.050 s`.

| Cohort | Subset | Cells (Dates, Codas) | `beta_first` | `beta_interior` | `beta_last` | **P1 `diff_last`** `[95% CI]` | `p` (`p_shuf`) | **P2 `diff_first`** (`p`) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **S02 Pacific** | **All** | 326 (113, 10,062) | `+0.739` | `+0.770` | `+0.564` | **`−0.206`** `[−0.310, −0.096]` | **.0003** (`.002`) | `−0.032` (`.5554`) |
| **S02 Pacific** | Even | 182 (73, 6,874) | `+0.724` | `+0.844` | `+0.748` | `−0.096` `[−0.228, +0.036]` | `.1616` | `−0.120` (`.0205`) |
| **S02 Pacific** | Uneven | 144 (64, 3,188) | `+0.678` | `+0.664` | `+0.322` | **`−0.342`** `[−0.529, −0.157]` | **.0002** | `+0.014` (`.8772`) |
| **S782M Med.** | **All** | 20 (12, 328) | `+0.673` | `+0.834` | `+0.371` | **`−0.463`** `[−0.687, −0.214]` | **.0054** (`.010`) | `−0.161` (`.1953`) |
| **S782M Med.** | Even | 5 (3, 87) | `+0.507` | `+0.415` | `+0.741` | `+0.326` `[+0.195, +0.431]` | `.2500` | `+0.092` (`1.000`) |
| **S782M Med.** | Uneven | 15 (11, 241) | `+0.684` | `+0.952` | `+0.330` | **`−0.622`** `[−0.756, −0.475]` | **.0010** | `−0.268` (`.0127`) |
| **S01 Caribbean** | **All** | 130 (75, 6,026) | `+0.575` | `+0.450` | `+0.272` | **`−0.178`** `[−0.298, −0.061]` | **.0040** (`.002`) | `+0.125` (`.0578`) |
| **S01 Caribbean** | Even | 72 (53, 2,351) | `+0.176` | `+0.245` | `+0.044` | `−0.201` `[−0.358, −0.045]` | `.0222` | `−0.068` (`.3950`) |
| **S01 Caribbean** | Uneven | 58 (50, 3,675) | **`+1.092`** | `+0.752` | `+0.634` | `−0.117` `[−0.261, +0.016]` | `.1106` | **`+0.340`** (**.0001**) |
| **S03 Galápagos** | **All** | 11 (11, 142) | `−0.431` | `+0.322` | `+0.290` | `−0.032` `[−0.726, +0.785]` | `.9482` (`.860`) | `−0.753` (`.1826`) |
| **S19A wearers** *(overlaps S01)* | **All** | 27 (13, 1,068) | `+0.735` | `+0.626` | `+0.252` | **`−0.373`** `[−0.633, −0.133]` | `.0146` (`.002`) | `+0.110` (`.4788`) |
| **S19A wearers** *(overlaps S01)* | Uneven | 16 (10, 809) | **`+1.092`** | `+0.876` | `+0.504` | `−0.372` `[−0.650, −0.124]` | `.0215` | `+0.216` (`.3652`) |

### Short-gap guard (`min_ICI > 0.050 s`) and `S01` excluding `1+1+3`

| Guard | Cells (Dates) | `diff_last` (`p`) | `diff_first` (`p`) |
| --- | --- | ---: | ---: |
| `S02` all (`min_ICI > 0.050 s`) | 277 (100) | **`−0.266`** (**.0001**) | `−0.004` (`.9431`) |
| `S782M` all (`min_ICI > 0.050 s`) | 9 (6) | `−0.125` (`.5938`) | `−0.020` (`.9062`) |
| `S01` all (`min_ICI > 0.050 s`) | 125 (75) | **`−0.180`** (**.0034**) | `+0.106` (`.1061`) |
| `S03` all (`min_ICI > 0.050 s`) | 8 (8) | `−0.578` (`.0391`) | `−0.279` (`.4844`) |
| `S19A` all (`min_ICI > 0.050 s`) | 26 (13) | `−0.341` (`.0261`) | `+0.123` (`.4187`) |
| `S01` uneven excl. `1+1+3` (unfiltered / `> 0.050 s`) | 7 (7) / 5 (5) | `−0.297` (`.5469`) / `−0.395` (`.5625`) | — |

## What this explains and limits

1. **Resolves the cross-ocean sign flip in `T-2459` / `T-2578`:** While closing gaps are stiffer than interior gaps (`diff_last < 0`) in `S02`, `S01`, `S782M` (unfiltered), and single-wearer `S19A`, Caribbean `S01` uneven codas (dominated by `1+1+3`) have a **hyper-elastic opening gap** (`beta_first = +1.092` vs `beta_interior = +0.752`, `diff_first = +0.340`, `p = 0.0001`; replicated in single-wearer `S19A` uneven at `beta_first = +1.092`). Stretching the opening gap faster than the interior increases `SD(ln ICI)` at slower tempos, producing the opposite positive `rho(tempo, SD(ln ICI))` in `S01`/`S19A` compared to Pacific/Mediterranean codas.
2. **Limits and next evidence:** `S02`, `S782M`, `S01`, and `S03` pool unidentified callers within dates, `S03` has only 11 dates (`142` codas) and no coda-type labels, and `S19A` overlaps `S01`. Testing per-gap elasticity on single localized callers outside Dominica (`>= 10` dates) with independent type labels is the next decisive step.

## Verification

- `experiments/cross-ocean-gap-elasticity/score.py --self-test`: passed (independent gaps `beta_int = +0.141`; planted stiff ending `beta_int = +1.264`, `beta_last = +0.152`, `diff_last = −1.113`, `p = 0.00006`).
- `experiments/cross-ocean-gap-elasticity/check.py` (independent pure-Python stdlib implementation, zero NumPy/pandas/SciPy, zero shared code): `INDEPENDENT_CHECK PASS (5 catalogues, max_abs_diff=9.437e-16 < 1e-9)`.
