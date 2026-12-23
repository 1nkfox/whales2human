# T-2454 · Does a companion's vertical velocity predict a paired whale's next 30-second echolocation click pace?

**Not supported (tight null: any MSE gain above +0.06% ruled out).** Across **6,958 directed 30-second opportunities on 8 paired dates** in [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), adding companion A's pressure-derived vertical velocity (`dz_A(k)` in m/s) to a leave-one-date-out ridge forecast of listener B's next 30-second median log inter-click interval (`med_log_ici(B, k+1)`) produced **−0.01%** relative MSE change (`0.068947 -> 0.068953`, `ΔMSE = −0.000006`, 95% CI **−0.10% to +0.06%**, exact date sign-flip *p* = .582; 4 of 8 dates positive). Both the 500-shift circular null (*p*_shift = .313), the strictly-future placebo (`dz_A(k+2)`: +0.01% vs past −0.03%), and the concurrent bin (`dz_A(k+1)`: +0.00%, *p* = .488) confirm zero effect.

2026-12-24 · failed prediction (exploratory reuse on S429C) · @kviz781 with Antigravity (Gemini) · [#2454](https://github.com/DenisSergeevitch/whales2human/pull/2454) · [frozen plan](../../experiments/companion-vertical-click-pace/plan.md) committed before scoring in [`3f275fac3`](https://github.com/kviz781/whales2human/commit/3f275fac3071c7f08025a1974fa4cb25a2d6d890) · [scorer](../../experiments/companion-vertical-click-pace/score.py) · [independent stdlib checker](../../experiments/companion-vertical-click-pace/check.py) · [replay](../../experiments/README.md#t-2454--companion-vertical-velocity-and-listener-click-pace).

## Primary result and controls

| Test | Opportunities (dates) | Equal-date ΔMSE (rel %) | Exact *p* |
| --- | --- | ---: | ---: |
| **Primary LODO (`dz_A(k) -> pace_B(k+1)`)** | 6,958 (8) | **−0.000006 (−0.01%)** [−0.10%, +0.06%] | .5820 |
| Circular time-shift null (500 shifts, `>= 5` min) | 6,958 (8) | median −0.000013 (p95 +0.000034) | *p*_shift = .3134 |
| Without Norway `2019-08-29` | 4,912 (7) | +0.000002 (+0.00%) | .4922 |
| Matched strictly-future subset: past `dz_A(k)` | 6,575 (8) | −0.000019 (−0.03%) | .8906 |
| Matched strictly-future subset: future `dz_A(k+2)` | 6,575 (8) | +0.000007 (+0.01%) | .4258 |
| Concurrent `dz_A(k+1)` | 6,670 (8) | +0.000001 (+0.00%) | .4883 |

## Date breakdown

| Date | Opportunities | M0 MSE | M1 MSE | ΔMSE (rel %) | β_A |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-29 | 507 | 0.103705 | 0.103616 | +0.000089 (+0.09%) | +0.00366 |
| 2015-03-02 | 585 | 0.098346 | 0.098396 | −0.000050 (−0.05%) | +0.00507 |
| 2015-03-19 | 1,059 | 0.064723 | 0.064679 | +0.000043 (+0.07%) | +0.00391 |
| 2015-03-31 | 798 | 0.039115 | 0.039235 | −0.000120 (−0.31%) | +0.00596 |
| 2015-04-01 | 674 | 0.024755 | 0.024833 | −0.000079 (−0.32%) | +0.00542 |
| 2018-05-20 | 835 | 0.065716 | 0.065631 | +0.000085 (+0.13%) | +0.00261 |
| 2019-08-29 | 2,046 | 0.075731 | 0.075791 | −0.000060 (−0.08%) | +0.00521 |
| 2021-08-03 | 454 | 0.079485 | 0.079439 | +0.000047 (+0.06%) | +0.00425 |

## Independent verification

An independent pure-Python stdlib checker ([`check.py`](../../experiments/companion-vertical-click-pace/check.py), zero shared code, no NumPy/pandas) verified `clall.txt` SHA-256 and reproduced all 6,958 opportunities, `ΔMSE = −0.00000560`, and exact *p* = `0.582031` to `< 1e-9`.

## What to preserve

Unlike [T-2446](https://github.com/DenisSergeevitch/whales2human/pull/2446) (where an acoustic cue produced a +27.4% concurrent placebo), a pressure-derived vertical velocity cue that cannot bleed acoustically across tags gives `+0.00%` concurrently and `−0.01%` prospectively, tightly ruling out any `> 0.06%` MSE improvement in 30 s click pace on these 8 paired dates.

## Sources

- [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales): Marques et al. (2024) supplement `f35af43` / multi-site tag teams (`clall.txt`, SHA-256 `26606776...`). Inter-tag clock offsets from [`experiments/next_click.py`](../../experiments/next_click.py).
