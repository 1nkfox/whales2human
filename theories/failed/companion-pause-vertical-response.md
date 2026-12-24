# T-2579 · Companion foraging pauses and paired listener vertical maneuver

**Verdict: `NOT_SUPPORTED`** · Stage 4 (two-whale listener test, `S429C` paired tags) · [Frozen plan](../../experiments/companion-pause-vertical-response/plan.md) (`91e6dba16`, committed and pushed before scoring) · [PR #2579](https://github.com/DenisSergeevitch/whales2human/pull/2579)

## Question

When foraging whale A enters a foraging pause / buzz silence (`>= 5.0 s` gap share in 30-second bin `k`, after removing cross-tag bleed with `experiments/next_click.py`'s exact-run `shared(run=4, tol=0.002, near=2.5)` filter and no `±0.15 s` click thinning), does `pause_A(k)` forecast paired companion B's next 30-second vertical maneuver (`|dz_B(k+1) - dz_B(k)|`, **P1**) or signed vertical velocity (`dz_B(k+1)`, **P2**) beyond B's own prior depth, vertical motion, click pace, and own pauses?

## Result

**No.** Across `7,670` directed 30-second opportunities from `10` verified paired `S429C` deployments on `8` dates (`2,035` with `pause_A(k) > 0`; exact-run filter removed `11,156 / 897,830` clicks = `1.24%`), adding `pause_A(k)` slightly **worsened** leave-one-date-out ridge forecasts of B's next vertical maneuver (**P1**) and gave a null result on signed vertical velocity (**P2**):

| Metric | Opportunities (`n`, dates) | Baseline `MSE0` | Plus `pause_A` `MSE1` | `dMSE` (`MSE0 - MSE1`) | Rel. gain (95% date-boot CI) | Exact sign-flip `p` | Dates improved |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **P1** `\|dz_B(k+1) - dz_B(k)\|` | `7,670` (`8`) | `0.144958` | `0.144997` | `−0.000040` | `−0.03%` (`[−0.07%, +0.00%]`) | `0.9258` | `3 / 8` |
| **P2** `dz_B(k+1)` | `7,670` (`8`) | `0.284381` | `0.284370` | `+0.000011` | `+0.00%` (`[−0.03%, +0.04%]`) | `0.4180` | `4 / 8` |
| Binary guard `has_pause_A` (P1) | `7,670` (`8`) | `0.144958` | `0.145000` | `−0.000042` | `−0.03%` (`[−0.07%, +0.01%]`) | `0.8672` | `3 / 8` |

### Per-date breakdown (P1 maneuver)

| Date | `n` | `MSE0` | `MSE1` | `dMSE` | Rel. gain | `beta_A` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `2014-04-29` | 543 | `0.115280` | `0.115294` | `−0.000014` | `−0.01%` | `+0.00187` |
| `2015-03-02` | 646 | `0.137390` | `0.137439` | `−0.000049` | `−0.04%` | `+0.00246` |
| `2015-03-19` | 1,133 | `0.125877` | `0.125869` | `+0.000008` | `+0.01%` | `+0.00077` |
| `2015-03-31` | 851 | `0.126527` | `0.126523` | `+0.000004` | `+0.00%` | `+0.00144` |
| `2015-04-01` | 707 | `0.101174` | `0.101161` | `+0.000013` | `+0.01%` | `+0.00065` |
| `2018-05-20` | 901 | `0.192738` | `0.192983` | `−0.000245` | `−0.13%` | `+0.00462` |
| `2019-08-29` | 2,384 | `0.209615` | `0.209618` | `−0.000003` | `−0.00%` | `−0.00171` |
| `2021-08-03` | 505 | `0.151061` | `0.151090` | `−0.000029` | `−0.02%` | `+0.00205` |

### Falsification and placebo checks

- **Circular-shift null (`500` within-deployment shifts of A's pause series):** Null median `dMSE = −0.000018`, 95th percentile `+0.000148`, observed `dMSE = −0.000040`, `p_shift = 0.6747`.
- **Concurrent `k+1` matched placebo (`n = 7,533`):** Past `pause_A(k)` gives `−0.03%` (`dMSE = −0.000036`, `p = 0.9414`, `3/8` dates) while concurrent `pause_A(k+1)` gives `+0.11%` (`dMSE = +0.000157`, `p = 0.0703`, `6/8` dates, `mean_beta_A = −0.01160`). Any weak co-variation between companion pauses and vertical maneuvering is simultaneous rather than lagged, and remains below significance.
- **Strictly-future `k+2` matched placebo (`n = 7,427`):** Past `−0.01%` (`dMSE = −0.000021`, `p = 0.8594`) vs future `k+2` `−0.08%` (`dMSE = −0.000121`, `p = 0.9219`).
- **Leave-one-date-out sensitivity:** P1 `dMSE` remains negative under every single omitted date (range `−0.000052` to `−0.000013`, all `p >= 0.734`; excluding the largest date `2019-08-29`: `dMSE = −0.000013`, `−0.01%`, `p = 0.7344`).

## Scope, limits, and next evidence

This retires a 30-second companion foraging-pause forecast of paired vertical maneuvers in `S429C` click tables (consistent with [T-2061](towards-buzz.md), [T-2066](buzz-after-buzz.md), and [T-2082](before-buzz.md)). In `S429C`, `>= 5.0 s` silences conflate buzzes (unlisted in `clall.txt`) with non-buzz pauses, and `clall.txt` does not record whether whale B actually heard A's buzz or pause at A's range. Moving this question forward requires synchronized paired raw-audio tags with verified buzz arrivals on listener B's hydrophone and continuous 3D kinematics (`pitch`, `roll`, `heading`, `depth`) on fresh deployments.

## Verification

- `experiments/companion-pause-vertical-response/score.py --self-test`: passed (`dMSE = +0.01622`, `+41.5%`, `p = 0.00391`, `8/8` folds on a planted pause-to-maneuver signal).
- `experiments/companion-pause-vertical-response/check.py` (independent pure-Python stdlib implementation, zero shared code): `INDEPENDENT_CHECK PASS (n=7670, max_abs_diff=3.504e-16 < 1e-9 across P1 and P2)`.
