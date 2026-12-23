# T-2462 · Pacific negative tempo-rhythm coupling transfers out-of-decade to 2023 Galápagos codas (S03)

**Verdict:** **Transfer supported (`TRANSFER_SUPPORTED`, Stage 2 cross-decade production pattern).** The strong negative correlation between coda tempo `mean(ln ICI)` and scale-free rhythm spread `SD(ln ICI)` observed in `S02` Pacific codas (1978–2014; [T-2459](https://github.com/DenisSergeevitch/whales2human/pull/2459)) transferred cleanly out-of-decade to independently annotated 2023 Galápagos codas (`S03`, zero date overlap): clustering-free `(date, nClicks)` equal-date `mean rho = −0.4088` (`95% CI [−0.5632, −0.2511]`, `p = .0002`, **14/17 dates negative**), replicated by `IQR(ln ICI)` (`−0.3408`, `p = .0029`), frozen scale-invariant `S02`-GAL template assignment (`−0.2564` at `>= 8` codas; `−0.3587`, `p = .0060` at `>= 5` codas across 18 dates), and within-vowel cells (`−0.4175`, `p = .0090`, 10/11 non-zero dates negative).

- **PR:** [#2462](https://github.com/DenisSergeevitch/whales2human/pull/2462) · **Owner:** @kviz781 · **Date:** 2026-12-24
- **Parent track:** [T-2459](https://github.com/DenisSergeevitch/whales2human/pull/2459) and [T-1644](../failed/ratios.md)
- **Frozen plan:** [experiments/s03-tempo-rhythm-transfer/plan.md](../../experiments/s03-tempo-rhythm-transfer/plan.md)
- **Primary scorer:** [experiments/s03-tempo-rhythm-transfer/score.py](../../experiments/s03-tempo-rhythm-transfer/score.py)
- **Independent stdlib checker:** [experiments/s03-tempo-rhythm-transfer/check.py](../../experiments/s03-tempo-rhythm-transfer/check.py) (agrees to `5.551e-17 < 1e-9`)
- **Stage / scope:** Stage 2 cross-decade coda production pattern (zero listener claim). `README.md` discovery table and `assets/progress.json` unchanged.

## Question and frozen prediction

In [T-2459](https://github.com/DenisSergeevitch/whales2human/pull/2459), `S02` Pacific (`−0.2554`, `p = .0001`) and `S782M` Mediterranean (`−0.1674`, `p = .0041`) showed strongly negative within-`(date, coda_type)` `rho(tempo, SD(ln ICI))`, whereas Dominica (`S01` uneven `+0.1653`, `S19A` single wearers `+0.1860`) showed the opposite sign. To test whether the Pacific negative sign is a real biological property of Pacific codas rather than an artifact of `S02`'s automated `coda_type` clustering or legacy recordings, we froze an out-of-decade transfer test onto `S03` (Beguš 2026 Galápagos 2023 codas, `2023-02-15` to `2023-05-04`, 9 years after `S02` ended).

## Primary and pre-specified results (frozen)

Equal-date mean Spearman `rho(tempo, spread)` with 10,000-flip date sign-flip `p` and 10,000-resample date-cluster bootstrap 95% CI (seed `20261224`):

| Test / Guard | Grouping & Metric | Cells (Dates, Codas) | Mean `rho` | 95% CI | `p` (sign-flip) | Pos / Neg dates |
| --- | --- | --- | --- | --- | --- | --- |
| **Primary (`S03`)** | `(date, nClicks) >= 8`, `SD` | 25 (17, 291) | **−0.4088** | [−0.5632, −0.2511] | **.0002** | 3 / 14 |
| **IQR guard (`S03`)** | `(date, nClicks) >= 8`, `IQR` | 25 (17, 291) | **−0.3408** | [−0.5093, −0.1616] | **.0029** | 3 / 14 |
| **Sensitivity (`S03`)** | `(date, nClicks) >= 5`, `SD` | 43 (21, 398) | **−0.3568** | [−0.4791, −0.2309] | **.0002** | 3 / 18 |
| **Sensitivity (`S03`)** | `(date, nClicks) >= 10`, `SD` | 19 (15, 241) | **−0.4004** | [−0.5954, −0.1991] | **.0041** | 4 / 11 |
| **Secondary (`S03`)** | Frozen `S02`-GAL template `>= 8`, `SD` | 12 (11, 115) | −0.2564 | [−0.5574, +0.0728] | .1599 | 5 / 6 |
| **Secondary IQR (`S03`)** | Frozen `S02`-GAL template `>= 8`, `IQR` | 12 (11, 115) | −0.2118 | [−0.4560, +0.0757] | .1678 | 3 / 8 |
| **Secondary sens. (`S03`)** | Frozen `S02`-GAL template `>= 5`, `SD` | 25 (18, 190) | **−0.3587** | [−0.5632, −0.1391] | **.0060** | 4 / 13 |
| **Within-vowel guard (`S03`)** | `(date, nClicks, vowel) >= 5`, `SD` | 16 (12, 96) | **−0.4175** | [−0.6353, −0.1899] | **.0090** | 1 / 10 |
| **Vowel `a` only (`S03`)** | `(date, nClicks) >= 5`, `SD` | 8 (6, 48) | **−0.5806** | [−0.8258, −0.3329] | .0315 | 0 / 6 |
| **Vowel `i` only (`S03`)** | `(date, nClicks) >= 5`, `SD` | 8 (8, 48) | −0.3375 | [−0.6036, −0.0554] | .1000 | 1 / 6 |
| **Reference (`S02` GAL)** | `(date, nClicks) >= 8`, `SD` | 358 (107, 8,348) | **−0.2195** | [−0.2833, −0.1513] | **.0001** | 28 / 79 |
| **Reference (`S02` GAL)** | `(date, coda_type) >= 10`, `SD` | 256 (80, 5,272) | **−0.2353** | [−0.2983, −0.1721] | **.0001** | 11 / 69 |

Every frozen criterion for `TRANSFER_SUPPORTED` was satisfied: Primary `rho = −0.4088 <= −0.10` with `p = .0002 <= 0.025`, Secondary `S02`-template `rho = −0.2564 < 0` (`−0.3587`, `p = .0060` at `>= 5`), and `IQR` agreed in sign and significance (`−0.3408`, `p = .0029`).

## Post hoc adversarial attacks (all survived)

1. **Tiny-ICI echo / double-click artifact (`min_ICI` sweep):** Raising the minimum allowed gap from `0.005 s` to `0.030 s` (485 codas) gave `−0.4390` (`p = .0009`, 16 d; template `>= 5`: `−0.3979`, `p = .0043`); to `0.050 s` (409 codas) gave `−0.3876` (`p = .0035`, 15 d; template `>= 5`: `−0.3716`, `p = .0062`); to `0.080 s` (293 codas) still gave `−0.3143` (`p = .0368`, 12 d).
2. **Click-count breakdown (`>= 5` codas):** Negative across all click counts — 4-click `−0.3407` (`p = .0051`, 18 d), 5-click `−0.4523` (`p = .0008`, 15 d), 6+-click `−0.1889` (`p = .273`, 9 d).
3. **Outlier-immune estimator (`median(ln ICI)` vs `IQR(ln ICI)`):** Replacing both `mean` and `SD` with median and IQR on `(date, nClicks) >= 8` still gave **`−0.2369`** (`p = .0156`, 17 d), ruling out single-gap leverage.
4. **Per-gap elasticity:** In `S03` 4-click codas (median ICIs `[0.159, 0.233, 0.214]` s), the final gap is stiff (`d(ln ICI_3)/d(tempo) = 0.657`) while the first two gaps absorb tempo (`1.179, 1.181`), matching the stiff-final-gap mechanism identified in `T-2459`.

## Limitations and next step

- `S03` lacks individual caller IDs (`Focal`) and continuous timestamps, so within-day cells still pool callers within a Galápagos encounter and cannot test listener reception (Stage 4).
- **What would falsify a single-whale Pacific origin:** Single-caller Pacific tag recordings (`>= 10` dates) showing `rho >= 0` within the same individual whale and coda type (which would attribute the negative `S02`/`S03` correlation to between-whale mixtures of fast uneven and slow regular callers).

## Verification

- `score.py --self-test` verified scale-invariance of `S02`-template assignment and `rho ≈ 0` (`−0.0519`) under synthetic isometric scaling.
- Independent pure-Python stdlib `check.py` verified both SHA-256 digests, eligible counts (`9,979` `S02` GAL, `563` `S03`), cell/date counts, and equal-date mean `rho` across all four primary/secondary/reference checks to `max_abs_diff = 5.551e-17 < 1e-9`.
