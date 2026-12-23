# T-51 · Shared-opportunity component audit

[@SeiOkami · PR #1934](https://github.com/DenisSergeevitch/whales2human/pull/1934) · [Plan](thirdvoice-components-plan.md) frozen before scoring · Exploratory reuse of the seven S01 development dates already scored in [T-51](../theories/failed/thirdvoice.md).

## Question and result

T-51's raw rates were 29/56 close versus 48/132 farther (risk difference +15.42 percentage points). Does that contrast depend on the same physical calls or response opportunities being counted in overlapping cases? Nodes are the 188 unchanged scored T-51 opportunities. Two nodes were joined when they shared a call row among A, B, C or the pre-A 30-second feature history, or when their closed `[B+1 s, B+5 s]` outcome windows overlapped. Transitive components were formed within each exact REC.

The seven planned date prefixes map to 98 actual REC segments: 8, 1, 8, 23, 8, 27 and 23, in date order from 2014-04-16 through 2015-03-31. The graph had 26 components; 19 were mixed (at least one close and one farther node), containing 54 close and 124 farther opportunities. The equal-component mean of close-minus-farther outcome rates was **+10.65 percentage points**, below the pooled +15.42 points. Across the 19 leave-one-mixed-component-out values, the range was **+5.68 to +13.46 points**; every value stayed positive. The prespecified support floor passed, so the result is **directionally retained under this component audit**. Shared calls/history and overlapping outcome windows reduce the estimated contrast under equal component weights but do not reverse its direction in this analysis.

| Component | Close outside / n | Farther outside / n | Difference (pp) |
| ---: | ---: | ---: | ---: |
| 1 | 0/1 | 1/5 | −20.00 |
| 3 | 1/2 | 7/15 | +3.33 |
| 4 | 9/12 | 12/26 | +28.85 |
| 5 | 6/8 | 3/11 | +47.73 |
| 6 | 0/2 | 4/10 | −40.00 |
| 7 | 1/1 | 1/1 | 0.00 |
| 8 | 1/1 | 0/1 | +100.00 |
| 9 | 1/1 | 1/1 | 0.00 |
| 10 | 3/4 | 10/21 | +27.38 |
| 12 | 1/1 | 0/1 | +100.00 |
| 14 | 3/4 | 2/2 | −25.00 |
| 15 | 0/4 | 0/2 | 0.00 |
| 16 | 0/1 | 0/3 | 0.00 |
| 17 | 3/4 | 5/8 | +12.50 |
| 18 | 0/1 | 0/1 | 0.00 |
| 19 | 0/2 | 1/8 | −12.50 |
| 21 | 0/2 | 0/2 | 0.00 |
| 22 | 0/2 | 0/1 | 0.00 |
| 23 | 0/1 | 1/5 | −20.00 |

The component numbers follow deterministic sorting by REC then source line locator; non-mixed components 2, 11, 13, 20, 24, 25 and 26 do not contribute to within-component differences. Each mixed component contributes once, regardless of its number of cases. No p-value is assigned. This is a sensitivity summary over reused annotations, not independent biological evidence.

## Independent check and replay

The primary script reconstructs T-51 eligibility via the frozen `thirdvoice.py` and builds components. A separate standard-library checker independently parses S01, reconstructs T-51 eligibility and call-row sets, and independently partitions components. Both agree on all 188 node counts, 26 components, all 19 component differences, support denominators, equal-component mean and every leave-one-out value.

From the repository root, with the pinned table at `$D/S01/sperm-whale-dialogues.csv`:

```sh
python -I experiments/thirdvoice_component_audit.py "$D/S01/sperm-whale-dialogues.csv"
python -I experiments/thirdvoice_component_check.py "$D/S01/sperm-whale-dialogues.csv"
```

Input SHA-256: `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2` (S01, Sharma et al.; see [source record](../SOURCES.md#s01-dominica-dialogues)). The scripts fail on a mismatch. No source rows, audio or external material are redistributed.

## Limits

The frozen T-51 Brier forecast still loses to its history model (0.164423 vs 0.166424). This audit addresses only the raw rates, and does not rescue the forecast. Component links are a conservative operational dependence grouping, not proof that all calls within or between components are independent. Local REC and role labels do not establish animal identity or hearing. All seven dates and these source annotations have prior uses; the result is a reproducible reanalysis, not a replication. A decisive listener test still needs new, continuously covered encounters with independently localized sources and a preselected listener.
